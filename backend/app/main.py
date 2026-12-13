from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.core.config import settings
from backend.app.db import Base, engine, get_db
from backend.app.models import Post, User, Wallet
from backend.app.schemas import PostCreate, PostOut, WalletOut

@asynccontextmanager
async def lifespan(app: FastAPI):
    if settings.environment == "development":
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()

app = FastAPI(title=settings.app_name, version="0.1.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origin_list,
                   allow_credentials=True, allow_methods=["GET", "POST"], allow_headers=["*"])

@app.get("/health")
async def health():
    return {"status": "ok", "service": "nexa-api"}

@app.get(f"{settings.api_v1_prefix}/feed", response_model=list[PostOut])
async def get_feed(category: str | None = None, limit: int = 20, db: AsyncSession = Depends(get_db)):
    limit = max(1, min(limit, 50))
    query = select(Post).where(Post.visibility == "public").order_by(Post.created_at.desc()).limit(limit)
    if category and category.lower() != "all":
        query = query.where(Post.category == category)
    return (await db.scalars(query)).all()

@app.post(f"{settings.api_v1_prefix}/posts", response_model=PostOut, status_code=201)
async def create_post(payload: PostCreate, author_id: str, db: AsyncSession = Depends(get_db)):
    author = await db.get(User, author_id)
    if not author:
        raise HTTPException(status_code=404, detail="author not found")
    post = Post(author_id=author_id, body=payload.body, category=payload.category)
    db.add(post)
    await db.commit()
    await db.refresh(post)
    return post

@app.get(f"{settings.api_v1_prefix}/wallet/{{owner_id}}", response_model=WalletOut)
async def get_wallet(owner_id: str, db: AsyncSession = Depends(get_db)):
    wallet = await db.scalar(select(Wallet).where(Wallet.owner_id == owner_id))
    if not wallet:
        raise HTTPException(status_code=404, detail="wallet not found")
    return WalletOut(available=wallet.available, pending=wallet.pending, currency=wallet.currency)
