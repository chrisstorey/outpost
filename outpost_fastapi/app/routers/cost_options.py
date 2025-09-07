from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..schemas import cost_option as schemas
from ..models import cost_option as models
from ..database import get_db

router = APIRouter(
    prefix="/cost_options",
    tags=["cost_options"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.CostOption)
def create_cost_option(cost_option: schemas.CostOptionCreate, db: Session = Depends(get_db)):
    db_cost_option = models.CostOption(**cost_option.dict())
    db.add(db_cost_option)
    db.commit()
    db.refresh(db_cost_option)
    return db_cost_option

@router.get("/", response_model=List[schemas.CostOption])
def read_cost_options(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    cost_options = db.query(models.CostOption).offset(skip).limit(limit).all()
    return cost_options

@router.get("/{cost_option_id}", response_model=schemas.CostOption)
def read_cost_option(cost_option_id: int, db: Session = Depends(get_db)):
    db_cost_option = db.query(models.CostOption).filter(models.CostOption.id == cost_option_id).first()
    if db_cost_option is None:
        raise HTTPException(status_code=404, detail="CostOption not found")
    return db_cost_option

@router.put("/{cost_option_id}", response_model=schemas.CostOption)
def update_cost_option(cost_option_id: int, cost_option: schemas.CostOptionUpdate, db: Session = Depends(get_db)):
    db_cost_option = db.query(models.CostOption).filter(models.CostOption.id == cost_option_id).first()
    if db_cost_option is None:
        raise HTTPException(status_code=404, detail="CostOption not found")

    update_data = cost_option.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_cost_option, key, value)

    db.commit()
    db.refresh(db_cost_option)
    return db_cost_option

@router.delete("/{cost_option_id}", response_model=schemas.CostOption)
def delete_cost_option(cost_option_id: int, db: Session = Depends(get_db)):
    db_cost_option = db.query(models.CostOption).filter(models.CostOption.id == cost_option_id).first()
    if db_cost_option is None:
        raise HTTPException(status_code=404, detail="CostOption not found")
    db.delete(db_cost_option)
    db.commit()
    return db_cost_option
