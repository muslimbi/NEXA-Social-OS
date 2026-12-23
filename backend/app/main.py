from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.core.config import settings
from backend.app.db import Base, engine, get_db
from backend.app.models import Comment, Follow, Post, Reaction, User, Wallet
from backend.app.schemas import CommentCreate, CommentOut, LoginIn, PostCreate, PostOut, ProfileUpdate, ReactionIn, RegisterIn, TokenOut, UserOut, WalletOut

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
bearer = HTTPBearer(auto_error=False)

@asynccontextmanager
async def lifespan(app: FastAPI):
    if settings.environment == "development":
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()

app = FastAPI(title=settings.app_name, version="0.2.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origin_list,
                   allow_credentials=True, allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
                   allow_headers=["*"])

def issue_token(user_id: str) -> str:
    now = datetime.now(timezone.utc)
    payload = {"sub": user_id, "iat": now, "exp": now + timedelta(minutes=settings.access_token_minutes)}
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)

async def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
                           db: AsyncSession = Depends(get_db)) -> User:
    if credentials is None:
        raise HTTPException(status_code=401, detail="Authentication required",
                            headers={"WWW-Authenticate": "Bearer"})
    try:
        payload = jwt.decode(credentials.credentials, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        user_id = payload.get("sub")
    except JWTError:
        user_id = None
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid or expired token",
                            headers={"WWW-Authenticate": "Bearer"})
    user = await db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="User no longer exists")
    return user

@app.get("/health")
async def health():
    return {"status": "ok", "service": "nexa-api", "version": "0.2.0"}

@app.post(f"{settings.api_v1_prefix}/auth/register", response_model=UserOut, status_code=201)
async def register(payload: RegisterIn, db: AsyncSession = Depends(get_db)):
    username, email = payload.username.lower(), str(payload.email).lower()
    exists = await db.scalar(select(User).where((User.username == username) | (User.email == email)))
    if exists:
        raise HTTPException(status_code=409, detail="Username or email already registered")
    user = User(username=username, email=email, password_hash=pwd_context.hash(payload.password),
                display_name=payload.display_name)
    db.add(user)
    await db.flush()
    db.add(Wallet(owner_id=user.id, currency="NXT", available=0, pending=0))
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="Username or email already registered")
    await db.refresh(user)
    return user

@app.post(f"{settings.api_v1_prefix}/auth/login", response_model=TokenOut)
async def login(payload: LoginIn, db: AsyncSession = Depends(get_db)):
    user = await db.scalar(select(User).where(User.email == str(payload.email).lower()))
    if not user or not user.password_hash or not pwd_context.verify(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    return TokenOut(access_token=issue_token(user.id))

@app.get(f"{settings.api_v1_prefix}/users/me", response_model=UserOut)
async def me(user: User = Depends(get_current_user)):
    return user

@app.patch(f"{settings.api_v1_prefix}/users/me", response_model=UserOut)
async def update_me(payload: ProfileUpdate, user: User = Depends(get_current_user),
                    db: AsyncSession = Depends(get_db)):
    user.display_name, user.bio = payload.display_name, payload.bio
    await db.commit()
    await db.refresh(user)
    return user

@app.post(f"{settings.api_v1_prefix}/users/{{user_id}}/follow")
async def follow_user(user_id: str, user: User = Depends(get_current_user),
                      db: AsyncSession = Depends(get_db)):
    if user_id == user.id:
        raise HTTPException(status_code=400, detail="You cannot follow yourself")
    if not await db.get(User, user_id):
        raise HTTPException(status_code=404, detail="User not found")
    existing = await db.scalar(select(Follow).where(Follow.follower_id == user.id,
                                                      Follow.followed_id == user_id))
    if not existing:
        db.add(Follow(follower_id=user.id, followed_id=user_id))
        try:
            await db.commit()
        except IntegrityError:
            await db.rollback()
    return {"following": True}

@app.delete(f"{settings.api_v1_prefix}/users/{{user_id}}/follow")
async def unfollow_user(user_id: str, user: User = Depends(get_current_user),
                        db: AsyncSession = Depends(get_db)):
    row = await db.scalar(select(Follow).where(Follow.follower_id == user.id,
                                                Follow.followed_id == user_id))
    if row:
        await db.delete(row)
        await db.commit()
    return {"following": False}

@app.get(f"{settings.api_v1_prefix}/feed", response_model=list[PostOut])
async def get_feed(category: str | None = None, limit: int = 20, db: AsyncSession = Depends(get_db)):
    limit = max(1, min(limit, 50))
    query = select(Post).where(Post.visibility == "public")
    if category and category.lower() != "all":
        query = query.where(func.lower(Post.category) == category.lower())
    return (await db.scalars(query.order_by(Post.created_at.desc()).limit(limit))).all()

@app.get(f"{settings.api_v1_prefix}/feed/following", response_model=list[PostOut])
async def following_feed(category: str | None = None, limit: int = 20,
                         user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    limit = max(1, min(limit, 50))
    followed = select(Follow.followed_id).where(Follow.follower_id == user.id)
    query = select(Post).where(Post.visibility == "public", Post.author_id.in_(followed))
    if category and category.lower() != "all":
        query = query.where(func.lower(Post.category) == category.lower())
    return (await db.scalars(query.order_by(Post.created_at.desc()).limit(limit))).all()

@app.post(f"{settings.api_v1_prefix}/posts", response_model=PostOut, status_code=201)
async def create_post(payload: PostCreate, user: User = Depends(get_current_user),
                      db: AsyncSession = Depends(get_db)):
    post = Post(author_id=user.id, body=payload.body, category=payload.category.strip())
    db.add(post)
    await db.commit()
    await db.refresh(post)
    return post

@app.post(f"{settings.api_v1_prefix}/posts/{{post_id}}/comments", response_model=CommentOut, status_code=201)
async def create_comment(post_id: str, payload: CommentCreate, user: User = Depends(get_current_user),
                         db: AsyncSession = Depends(get_db)):
    post = await db.get(Post, post_id)
    if not post or post.visibility != "public":
        raise HTTPException(status_code=404, detail="Post not found")
    comment = Comment(post_id=post_id, author_id=user.id, body=payload.body)
    db.add(comment)
    await db.commit()
    await db.refresh(comment)
    return comment

@app.get(f"{settings.api_v1_prefix}/posts/{{post_id}}/comments", response_model=list[CommentOut])
async def list_comments(post_id: str, limit: int = 50, db: AsyncSession = Depends(get_db)):
    post = await db.get(Post, post_id)
    if not post or post.visibility != "public":
        raise HTTPException(status_code=404, detail="Post not found")
    limit = max(1, min(limit, 100))
    return (await db.scalars(select(Comment).where(Comment.post_id == post_id)
                             .order_by(Comment.created_at.asc()).limit(limit))).all()

@app.put(f"{settings.api_v1_prefix}/posts/{{post_id}}/reaction")
async def set_reaction(post_id: str, payload: ReactionIn, user: User = Depends(get_current_user),
                       db: AsyncSession = Depends(get_db)):
    post = await db.get(Post, post_id)
    if not post or post.visibility != "public":
        raise HTTPException(status_code=404, detail="Post not found")
    reaction = await db.scalar(select(Reaction).where(Reaction.post_id == post_id,
                                                       Reaction.user_id == user.id))
    if reaction:
        reaction.kind = payload.kind
    else:
        db.add(Reaction(post_id=post_id, user_id=user.id, kind=payload.kind))
    await db.commit()
    return {"reacted": True, "kind": payload.kind}

@app.delete(f"{settings.api_v1_prefix}/posts/{{post_id}}/reaction")
async def remove_reaction(post_id: str, user: User = Depends(get_current_user),
                          db: AsyncSession = Depends(get_db)):
    reaction = await db.scalar(select(Reaction).where(Reaction.post_id == post_id,
                                                       Reaction.user_id == user.id))
    if reaction:
        await db.delete(reaction)
        await db.commit()
    return {"reacted": False}

@app.get(f"{settings.api_v1_prefix}/wallet/me", response_model=WalletOut)
async def get_wallet(user: User = Depends(get_current_user), db: AsyncSession = Depends(get_db)):
    wallet = await db.scalar(select(Wallet).where(Wallet.owner_id == user.id))
    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")
    return WalletOut(available=wallet.available, pending=wallet.pending, currency=wallet.currency)
