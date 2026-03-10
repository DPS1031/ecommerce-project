from pydantic import (
    BaseModel,
    Field,
    EmailStr
)
from datetime import datetime, timezone
from typing import Optional
from app.schemas.user import UserResponse


def now_utc() -> datetime:
    return datetime.now(timezone.utc)

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    message: str
    user: UserResponse

class Token(BaseModel):
    access_token: str = Field(min_length=1)
    token_type: str = Field(min_length=1, default="bearer")


class TokenData(BaseModel):
    sub: Optional[EmailStr]
