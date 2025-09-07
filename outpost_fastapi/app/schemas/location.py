from pydantic import BaseModel
from typing import Optional

class LocationBase(BaseModel):
    name: Optional[str] = None
    address_1: str
    city: str
    postal_code: str

class LocationCreate(LocationBase):
    pass

class LocationUpdate(LocationBase):
    pass

class Location(LocationBase):
    id: int

    class Config:
        orm_mode = True
