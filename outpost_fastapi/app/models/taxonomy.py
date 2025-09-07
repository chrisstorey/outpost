from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

service_taxonomy_table = Table(
    "service_taxonomy",
    Base.metadata,
    Column("service_id", Integer, ForeignKey("services.id"), primary_key=True),
    Column("taxonomy_id", Integer, ForeignKey("taxonomies.id"), primary_key=True),
)

class Taxonomy(Base):
    __tablename__ = "taxonomies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    parent_id = Column(Integer, ForeignKey("taxonomies.id"))

    parent = relationship("Taxonomy", remote_side=[id], back_populates="children")
    children = relationship("Taxonomy", back_populates="parent")
    services = relationship(
        "Service",
        secondary=service_taxonomy_table,
        back_populates="taxonomies"
    )
