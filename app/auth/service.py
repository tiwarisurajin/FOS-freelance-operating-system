from app.users.repository import UserRepository
from app.users.models import User
from app.core.database import AsyncSession
from .schemas import (
    UserRegisterRequest,
    UserResponse,
)
from .security import Security
from app.auth.exceptions import (
    EmailAlreadyExists
)


class AuthService():
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def register_user(
            self,
            payload: UserRegisterRequest,
    ) -> UserResponse:

        existing_email = self.user_repo.get_by_email(
            email=payload.email
        )

        if not existing_email:
            raise EmailAlreadyExists("Email already exists")

        password_hash = Security.hash_password(payload.password)

        create_user = await self.user_repo.create_user(
            email=payload.email,
            password_hash=password_hash
        )

        return UserResponse.model_validate(create_user)
