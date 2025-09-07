from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..schemas import service as schemas
from ..models import service as service_model, location as location_model, taxonomy as taxonomy_model, contact as contact_model, cost_option as cost_option_model, regular_schedule as regular_schedule_model
from ..database import get_db

router = APIRouter(
    prefix="/services",
    tags=["services"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Service)
def create_service(service: schemas.ServiceCreate, db: Session = Depends(get_db)):
    service_data = service.dict()

    location_ids = service_data.pop("location_ids", [])
    taxonomy_ids = service_data.pop("taxonomy_ids", [])
    contacts_data = service_data.pop("contacts", [])
    cost_options_data = service_data.pop("cost_options", [])
    regular_schedules_data = service_data.pop("regular_schedules", [])

    db_service = service_model.Service(**service_data)

    if location_ids:
        locations = db.query(location_model.Location).filter(location_model.Location.id.in_(location_ids)).all()
        db_service.locations = locations

    if taxonomy_ids:
        taxonomies = db.query(taxonomy_model.Taxonomy).filter(taxonomy_model.Taxonomy.id.in_(taxonomy_ids)).all()
        db_service.taxonomies = taxonomies

    for contact_data in contacts_data:
        db_service.contacts.append(contact_model.Contact(**contact_data))

    for cost_option_data in cost_options_data:
        db_service.cost_options.append(cost_option_model.CostOption(**cost_option_data))

    for regular_schedule_data in regular_schedules_data:
        db_service.regular_schedules.append(regular_schedule_model.RegularSchedule(**regular_schedule_data))

    db.add(db_service)
    db.commit()
    db.refresh(db_service)
    return db_service

from typing import Optional

@router.get("/", response_model=List[schemas.Service])
def read_services(
    search: Optional[str] = None,
    taxonomy_id: Optional[int] = None,
    location_id: Optional[int] = None,
    organisation_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    query = db.query(service_model.Service)
    if search:
        query = query.filter(
            (service_model.Service.name.ilike(f"%{search}%")) |
            (service_model.Service.description.ilike(f"%{search}%"))
        )
    if taxonomy_id:
        query = query.join(service_model.Service.taxonomies).filter(taxonomy_model.Taxonomy.id == taxonomy_id)
    if location_id:
        query = query.join(service_model.Service.locations).filter(location_model.Location.id == location_id)
    if organisation_id:
        query = query.filter(service_model.Service.organisation_id == organisation_id)

    services = query.offset(skip).limit(limit).all()
    return services

@router.get("/{service_id}", response_model=schemas.Service)
def read_service(service_id: int, db: Session = Depends(get_db)):
    db_service = db.query(service_model.Service).filter(service_model.Service.id == service_id).first()
    if db_service is None:
        raise HTTPException(status_code=404, detail="Service not found")
    return db_service

@router.put("/{service_id}", response_model=schemas.Service)
def update_service(service_id: int, service: schemas.ServiceUpdate, db: Session = Depends(get_db)):
    db_service = db.query(service_model.Service).filter(service_model.Service.id == service_id).first()
    if db_service is None:
        raise HTTPException(status_code=404, detail="Service not found")

    update_data = service.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_service, key, value)

    db.commit()
    db.refresh(db_service)
    return db_service

@router.delete("/{service_id}", response_model=schemas.Service)
def delete_service(service_id: int, db: Session = Depends(get_db)):
    db_service = db.query(service_model.Service).filter(service_model.Service.id == service_id).first()
    if db_service is None:
        raise HTTPException(status_code=404, detail="Service not found")
    db.delete(db_service)
    db.commit()
    return db_service
