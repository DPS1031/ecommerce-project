from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    AnyHttpUrl,
)
from datetime import datetime, timezone
from typing import Optional
from decimal import Decimal
from app.schemas.user import UserResponse


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


class ProductBase(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    description: str = Field(min_length=1)
    price: Decimal = Field(max_digits=10, decimal_places=2)
    category: Optional[str] = Field(None, min_length=1, max_length=255)
    image_url: Optional[str] = Field()
    stock: int = Field(ge=0)


class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field()
    is_active: bool = Field()
    created_at: datetime = Field()
    updated_at: datetime = Field()
    owner: Optional[UserResponse] = None

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, min_length=1)
    price: Optional[Decimal] = Field(None, max_digits=10, decimal_places=2)
    image_url: Optional[AnyHttpUrl] = Field(None)
    stock: Optional[int] = Field(None, ge=0)
    is_active: Optional[bool] = Field(None)
    category: Optional[str] = Field(None, min_length=1, max_length=255)
