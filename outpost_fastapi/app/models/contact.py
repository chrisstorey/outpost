from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    title = Column(String)
    email = Column(String)
    phone = Column(String)
    service_id = Column(Integer, ForeignKey("services.id"))

    service = relationship("Service", back_populates="contacts")
