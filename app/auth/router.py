from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.schemas import UserRegisterRequest, UserResponse
from app.auth.service import AuthService
from app.users.repository import UserRepository
from app.core.database import get_db


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register(
    registration_payload: UserRegisterRequest,
    db: AsyncSession = Depends(get_db),
) -> UserResponse:
    user_repo = UserRepository(db=db)
    auth_service = AuthService(user_repo=user_repo)
    return await auth_service.register_user(
        payload=registration_payload
    )
