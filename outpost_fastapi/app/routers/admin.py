from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..schemas import user as user_schema, service as service_schema
from ..models import user as user_model, service as service_model, location as location_model, taxonomy as taxonomy_model, contact as contact_model, cost_option as cost_option_model, regular_schedule as regular_schedule_model, ofsted_item as ofsted_model
from ..database import get_db
from ..services.security import get_current_admin_user
from ..services import ofsted_importer

router = APIRouter(
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(get_current_admin_user)],
    responses={404: {"description": "Not found"}},
)

@router.post("/ofsted/sync")
async def sync_ofsted_data(db: Session = Depends(get_db)):
    ofsted_data = await ofsted_importer.fetch_ofsted_data()
    for item_data in ofsted_data:
        registration_number = item_data.get("registration_number")
        if not registration_number:
            continue

        db_item = db.query(ofsted_model.OfstedItem).filter(
            ofsted_model.OfstedItem.registration_number == registration_number
        ).first()

        if db_item:
            # Update existing item
            db_item.provider_name = item_data.get("provider_name")
            db_item.setting_name = item_data.get("setting_name")
        else:
            # Create new item
            db_item = ofsted_model.OfstedItem(
                registration_number=registration_number,
                provider_name=item_data.get("provider_name"),
                setting_name=item_data.get("setting_name"),
            )
            db.add(db_item)

    db.commit()
    return {"message": "Ofsted data synchronization complete."}

@router.get("/users", response_model=List[user_schema.UserRead])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = db.query(user_model.User).offset(skip).limit(limit).all()
    return users

@router.get("/services", response_model=List[service_schema.Service])
def read_services(
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    query = db.query(service_model.Service)
    if status:
        query = query.filter(service_model.Service.status == status)
    services = query.offset(skip).limit(limit).all()
    return services

@router.put("/services/{service_id}", response_model=service_schema.Service)
def update_service(
    service_id: int,
    service: service_schema.ServiceUpdate,
    db: Session = Depends(get_db)
):
    db_service = db.query(service_model.Service).filter(service_model.Service.id == service_id).first()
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

    db.commit()
    db.refresh(db_service)
    return db_service
