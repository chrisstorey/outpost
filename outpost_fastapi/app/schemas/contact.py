from pydantic import BaseModel
from typing import Optional

class ContactBase(BaseModel):
    name: str
    title: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

class ContactCreate(ContactBase):
    pass

class ContactUpdate(BaseModel):
    name: Optional[str] = None
    title: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    service_id: Optional[int] = None

class Contact(ContactBase):
    id: int
    service_id: int

    class Config:
        orm_mode = True
