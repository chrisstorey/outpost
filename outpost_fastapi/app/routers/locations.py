from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..schemas import location as schemas
from ..models import location as models
from ..database import get_db
from ..services.geocoder import geocode_address

router = APIRouter(
    prefix="/locations",
    tags=["locations"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Location)
async def create_location(location: schemas.LocationCreate, db: Session = Depends(get_db)):
    db_location = models.Location(**location.dict())

    address = f"{location.address_1}, {location.city}, {location.postal_code}"
    coordinates = await geocode_address(address)
    if coordinates:
        db_location.latitude, db_location.longitude = coordinates

    db.add(db_location)
    db.commit()
    db.refresh(db_location)
    return db_location

from typing import Optional

@router.get("/", response_model=List[schemas.Location])
def read_locations(search: Optional[str] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(models.Location)
    if search:
        query = query.filter(
            (models.Location.name.ilike(f"%{search}%")) |
            (models.Location.address_1.ilike(f"%{search}%")) |
            (models.Location.city.ilike(f"%{search}%")) |
            (models.Location.postal_code.ilike(f"%{search}%"))
        )
    locations = query.offset(skip).limit(limit).all()
    return locations

@router.get("/{location_id}", response_model=schemas.Location)
def read_location(location_id: int, db: Session = Depends(get_db)):
    db_location = db.query(models.Location).filter(models.Location.id == location_id).first()
    if db_location is None:
        raise HTTPException(status_code=404, detail="Location not found")
    return db_location

@router.put("/{location_id}", response_model=schemas.Location)
async def update_location(location_id: int, location: schemas.LocationUpdate, db: Session = Depends(get_db)):
    db_location = db.query(models.Location).filter(models.Location.id == location_id).first()
    if db_location is None:
        raise HTTPException(status_code=404, detail="Location not found")

    update_data = location.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_location, key, value)

    address = f"{db_location.address_1}, {db_location.city}, {db_location.postal_code}"
    coordinates = await geocode_address(address)
    if coordinates:
        db_location.latitude, db_location.longitude = coordinates

    db.commit()
    db.refresh(db_location)
    return db_location

@router.delete("/{location_id}", response_model=schemas.Location)
def delete_location(location_id: int, db: Session = Depends(get_db)):
    db_location = db.query(models.Location).filter(models.Location.id == location_id).first()
    if db_location is None:
        raise HTTPException(status_code=404, detail="Location not found")
    db.delete(db_location)
    db.commit()
    return db_location
