from datetime import datetime
from pydantic import BaseModel, Field

class PostCreate(BaseModel):
    body: str = Field(min_length=1, max_length=5000)
    category: str = Field(default="General", max_length=80)

class PostOut(BaseModel):
    id: str
    author_id: str
    body: str
    category: str
    created_at: datetime
    model_config = {"from_attributes": True}

class WalletOut(BaseModel):
    available: int
    pending: int
    currency: str
