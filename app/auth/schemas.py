
from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    ConfigDict,
    model_validator,
)
from datetime import datetime
from enum import Enum
from uuid import UUID
from app.users.enums import SubscriptionLevel, UserRole


# -------------------------
# Registration Schema
# -------------------------

class UserRegisterRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=128
    )
    confirm_password: str = Field(
        min_length=8,
        max_length=128
    )

    @model_validator(mode="after")
    def validate_passwords(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")

        return self


# -------------------------
# Login Schema
# -------------------------

class UserLogin(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=128,
    )


class UserResponse(BaseModel):
    id: UUID
    email: EmailStr
    role: UserRole = UserRole.USER
    subscription_level: SubscriptionLevel = SubscriptionLevel.FREE
    is_active: bool = True
    is_verified: bool = False
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
