from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..schemas import regular_schedule as schemas
from ..models import regular_schedule as models
from ..database import get_db

router = APIRouter(
    prefix="/regular_schedules",
    tags=["regular_schedules"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.RegularSchedule)
def create_regular_schedule(regular_schedule: schemas.RegularScheduleCreate, db: Session = Depends(get_db)):
    db_regular_schedule = models.RegularSchedule(**regular_schedule.dict())
    db.add(db_regular_schedule)
    db.commit()
    db.refresh(db_regular_schedule)
    return db_regular_schedule

@router.get("/", response_model=List[schemas.RegularSchedule])
def read_regular_schedules(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    regular_schedules = db.query(models.RegularSchedule).offset(skip).limit(limit).all()
    return regular_schedules

@router.get("/{regular_schedule_id}", response_model=schemas.RegularSchedule)
def read_regular_schedule(regular_schedule_id: int, db: Session = Depends(get_db)):
    db_regular_schedule = db.query(models.RegularSchedule).filter(models.RegularSchedule.id == regular_schedule_id).first()
    if db_regular_schedule is None:
        raise HTTPException(status_code=404, detail="RegularSchedule not found")
    return db_regular_schedule

@router.put("/{regular_schedule_id}", response_model=schemas.RegularSchedule)
def update_regular_schedule(regular_schedule_id: int, regular_schedule: schemas.RegularScheduleUpdate, db: Session = Depends(get_db)):
    db_regular_schedule = db.query(models.RegularSchedule).filter(models.RegularSchedule.id == regular_schedule_id).first()
    if db_regular_schedule is None:
        raise HTTPException(status_code=404, detail="RegularSchedule not found")

    update_data = regular_schedule.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_regular_schedule, key, value)

    db.commit()
    db.refresh(db_regular_schedule)
    return db_regular_schedule

@router.delete("/{regular_schedule_id}", response_model=schemas.RegularSchedule)
def delete_regular_schedule(regular_schedule_id: int, db: Session = Depends(get_db)):
    db_regular_schedule = db.query(models.RegularSchedule).filter(models.RegularSchedule.id == regular_schedule_id).first()
    if db_regular_schedule is None:
        raise HTTPException(status_code=404, detail="RegularSchedule not found")
    db.delete(db_regular_schedule)
    db.commit()
    return db_regular_schedule
