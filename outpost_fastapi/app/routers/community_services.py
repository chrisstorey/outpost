from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..schemas import service as service_schema
from ..models import service as service_model, user as user_model, location as location_model, taxonomy as taxonomy_model, contact as contact_model, cost_option as cost_option_model, regular_schedule as regular_schedule_model
from ..database import get_db
from ..routers.users import fastapi_users

router = APIRouter(
    prefix="/community/services",
    tags=["community-services"],
    dependencies=[Depends(fastapi_users.current_user(active=True))],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=service_schema.Service)
def create_service(
    service: service_schema.CommunityServiceCreate,
    db: Session = Depends(get_db),
    current_user: user_model.User = Depends(fastapi_users.current_user(active=True))
):
    if not current_user.organisation_id:
        raise HTTPException(status_code=400, detail="User is not associated with any organisation")

    service_data = service.dict()
    location_ids = service_data.pop("location_ids", [])
    taxonomy_ids = service_data.pop("taxonomy_ids", [])
    contacts_data = service_data.pop("contacts", [])
    cost_options_data = service_data.pop("cost_options", [])
    regular_schedules_data = service_data.pop("regular_schedules", [])

    db_service = service_model.Service(
        **service_data,
        organisation_id=current_user.organisation_id,
        status="pending"
    )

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

@router.get("/", response_model=List[service_schema.Service])
def read_services(
    db: Session = Depends(get_db),
    current_user: user_model.User = Depends(fastapi_users.current_user(active=True))
):
    if not current_user.organisation_id:
        raise HTTPException(status_code=400, detail="User is not associated with any organisation")

    services = db.query(service_model.Service).filter(service_model.Service.organisation_id == current_user.organisation_id).all()
    return services

@router.get("/{service_id}", response_model=service_schema.Service)
def read_service(
    service_id: int,
    db: Session = Depends(get_db),
    current_user: user_model.User = Depends(fastapi_users.current_user(active=True))
):
    if not current_user.organisation_id:
        raise HTTPException(status_code=400, detail="User is not associated with any organisation")

    db_service = db.query(service_model.Service).filter(
        service_model.Service.id == service_id,
        service_model.Service.organisation_id == current_user.organisation_id
    ).first()

    if db_service is None:
        raise HTTPException(status_code=404, detail="Service not found")

    return db_service

@router.put("/{service_id}", response_model=service_schema.Service)
def update_service(
    service_id: int,
    service: service_schema.CommunityServiceUpdate,
    db: Session = Depends(get_db),
    current_user: user_model.User = Depends(fastapi_users.current_user(active=True))
):
    if not current_user.organisation_id:
        raise HTTPException(status_code=400, detail="User is not associated with any organisation")

    db_service = db.query(service_model.Service).filter(
        service_model.Service.id == service_id,
        service_model.Service.organisation_id == current_user.organisation_id
    ).first()

    if db_service is None:
        raise HTTPException(status_code=404, detail="Service not found")

    update_data = service.dict(exclude_unset=True)

    if "location_ids" in update_data:
        location_ids = update_data.pop("location_ids")
        locations = db.query(location_model.Location).filter(location_model.Location.id.in_(location_ids)).all()
        db_service.locations = locations

    if "taxonomy_ids" in update_data:
        taxonomy_ids = update_data.pop("taxonomy_ids")
        taxonomies = db.query(taxonomy_model.Taxonomy).filter(taxonomy_model.Taxonomy.id.in_(taxonomy_ids)).all()
        db_service.taxonomies = taxonomies

    if "contacts" in update_data:
        db_service.contacts = []
        for contact_data in update_data.pop("contacts"):
            db_service.contacts.append(contact_model.Contact(**contact_data))

    if "cost_options" in update_data:
        db_service.cost_options = []
        for cost_option_data in update_data.pop("cost_options"):
            db_service.cost_options.append(cost_option_model.CostOption(**cost_option_data))

    if "regular_schedules" in update_data:
        db_service.regular_schedules = []
        for regular_schedule_data in update_data.pop("regular_schedules"):
            db_service.regular_schedules.append(regular_schedule_model.RegularSchedule(**regular_schedule_data))

    for key, value in update_data.items():
        setattr(db_service, key, value)

    db_service.status = "pending"

    db.commit()
    db.refresh(db_service)
    return db_service
