from fastapi_users import schemas
from typing import Optional

class UserRead(schemas.BaseUser[int]):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    organisation_id: Optional[int] = None
    role: str

class UserCreate(schemas.BaseUserCreate):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    organisation_id: Optional[int] = None
    role: str = "user"

class UserUpdate(schemas.BaseUserUpdate):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    organisation_id: Optional[int] = None
    role: Optional[str] = None
