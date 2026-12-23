from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field

class RegisterIn(BaseModel):
    username: str = Field(min_length=3, max_length=40, pattern=r"^[a-zA-Z0-9_]+$")
    email: EmailStr
    password: str = Field(min_length=10, max_length=128)
    display_name: str = Field(min_length=1, max_length=100)

class LoginIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: str
    username: str
    email: str | None
    display_name: str
    bio: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class ProfileUpdate(BaseModel):
    display_name: str = Field(min_length=1, max_length=100)
    bio: str = Field(default="", max_length=280)

class PostCreate(BaseModel):
    body: str = Field(min_length=1, max_length=5000)
    category: str = Field(default="General", min_length=1, max_length=80)

class PostOut(BaseModel):
    id: str
    author_id: str
    body: str
    category: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class CommentCreate(BaseModel):
    body: str = Field(min_length=1, max_length=2000)

class CommentOut(BaseModel):
    id: str
    post_id: str
    author_id: str
    body: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class ReactionIn(BaseModel):
    kind: str = Field(default="like", pattern=r"^(like|love|support|insightful)$")

class WalletOut(BaseModel):
    available: int
    pending: int
    currency: str
