from fastapi import APIRouter
from fastapi_users import FastAPIUsers
from ..models.user import User
from ..schemas.user import UserCreate, UserRead, UserUpdate
from ..services.user_manager import get_user_manager
from ..services.auth import auth_backend

fastapi_users = FastAPIUsers[User, int, UserRead, UserCreate, UserUpdate](
    get_user_manager,
    [auth_backend],
)

router = APIRouter()

router.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth/jwt",
    tags=["auth"],
)

router.include_router(
    fastapi_users.get_register_router(),
    prefix="/auth",
    tags=["auth"],
)

router.include_router(
    fastapi_users.get_reset_password_router(),
    prefix="/auth",
    tags=["auth"],
)

router.include_router(
    fastapi_users.get_verify_router(),
    prefix="/auth",
    tags=["auth"],
)

router.include_router(
    fastapi_users.get_users_router(),
    prefix="/users",
    tags=["users"],
)
