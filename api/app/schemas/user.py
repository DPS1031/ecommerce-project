from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    EmailStr,
    field_validator,
    ValidationInfo,
)
from datetime import datetime, timezone
from typing import Optional, Literal


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


class UserBase(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    email: EmailStr = Field(min_length=1, max_length=255)


class UserCreate(UserBase):
    password: str = Field(min_length=1, max_length=255)
    confirm_password: str = Field(min_length=1, max_length=255)

    @field_validator("password")
    @classmethod
    def password_strength_check(cls, v: str) -> str:

        if len(v) < 8:
            raise ValueError("Password too short, must be 8 characters or more")

        has_upper = False
        has_lower = False
        has_digit = False
        has_special = False

        for char in v:
            if char.isupper():
                has_upper = True
            elif char.islower():
                has_lower = True
            elif char.isdigit():
                has_digit = True
            elif not char.isalnum():
                has_special = True

            if has_upper and has_lower and has_digit and has_special:
                break

        if not (has_upper and has_lower and has_digit and has_special):
            raise ValueError(
                "The password must contain: uppercase, lowercase, number and special character (!@#$%)"
            )

        return v

    @field_validator("confirm_password")
    @classmethod
    def password_match(cls, v: str, info: ValidationInfo) -> str:
        if "password" in info.data and v != info.data["password"]:
            raise ValueError("passwords do not match")
        return v


class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int = Field()
    role: Literal["admin", "superadmin"]
    is_active: bool = Field()
    created_at: datetime = Field()
    updated_at: datetime = Field()


class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    email: Optional[str] = Field(None, max_length=255)
