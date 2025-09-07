from sqlalchemy import Column, Integer, String
from ..database import Base

class OfstedItem(Base):
    __tablename__ = "ofsted_items"

    id = Column(Integer, primary_key=True, index=True)
    registration_number = Column(String, unique=True, index=True)
    provider_name = Column(String)
    setting_name = Column(String)
