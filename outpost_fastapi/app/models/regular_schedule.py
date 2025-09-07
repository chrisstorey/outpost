from sqlalchemy import Column, Integer, Time, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class RegularSchedule(Base):
    __tablename__ = "regular_schedules"

    id = Column(Integer, primary_key=True, index=True)
    weekday = Column(Integer)
    opens_at = Column(Time)
    closes_at = Column(Time)
    service_id = Column(Integer, ForeignKey("services.id"))

    service = relationship("Service", back_populates="regular_schedules")
