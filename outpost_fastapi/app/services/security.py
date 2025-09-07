from fastapi import Depends, HTTPException, status
from ..models.user import User
from ..routers.users import fastapi_users

def get_current_active_user(user: User = Depends(fastapi_users.current_user(active=True))):
    return user

def get_current_admin_user(current_user: User = Depends(get_current_active_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="The user doesn't have enough privileges"
        )
    return current_user
