from pydantic import BaseModel
from typing import List, Optional
from .user import UserRead
from . import service

class OrganisationBase(BaseModel):
    name: str

class OrganisationCreate(OrganisationBase):
    pass

class OrganisationUpdate(OrganisationBase):
    pass

class Organisation(OrganisationBase):
    id: int
    users: List[UserRead] = []
    services: List['service.Service'] = []

    class Config:
        orm_mode = True

Organisation.update_forward_refs()
