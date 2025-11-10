from fastapi import APIRouter, Depends, status
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.main import get_session
from .schemas import UserCreateModel, UserModel
from .service import UserService
from fastapi.exceptions import HTTPException

auth_router = APIRouter(tags=["用户管理"])
user_service = UserService()


@auth_router.post(
    "/signup", response_model=UserModel, status_code=status.HTTP_201_CREATED
)
async def create_user_Account(
    user_data: UserCreateModel,
    session: AsyncSession = Depends(get_session),
):
    user_exists = await user_service.user_exists(user_data.email, session)

    if user_exists:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User exists")
    new_user = await user_service.create_user(user_data, session)

    return new_user
