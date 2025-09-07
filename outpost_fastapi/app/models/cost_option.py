from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class CostOption(Base):
    __tablename__ = "cost_options"

    id = Column(Integer, primary_key=True, index=True)
    option = Column(String)
    amount = Column(Float)
    cost_type = Column(String)
    service_id = Column(Integer, ForeignKey("services.id"))

    service = relationship("Service", back_populates="cost_options")
