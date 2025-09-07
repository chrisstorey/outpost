from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base
from .location import service_at_location_table
from .taxonomy import service_taxonomy_table

class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    organisation_id = Column(Integer, ForeignKey("organisations.id"))
    status = Column(String, default="pending")

    organisation = relationship("Organisation", back_populates="services")
    locations = relationship(
        "Location",
        secondary=service_at_location_table,
        back_populates="services"
    )
    taxonomies = relationship(
        "Taxonomy",
        secondary=service_taxonomy_table,
        back_populates="services"
    )
    contacts = relationship("Contact", back_populates="service")
    cost_options = relationship("CostOption", back_populates="service")
    regular_schedules = relationship("RegularSchedule", back_populates="service")
