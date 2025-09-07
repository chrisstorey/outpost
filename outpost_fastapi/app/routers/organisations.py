from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..schemas import organisation as schemas
from ..models import organisation as models
from ..database import get_db

router = APIRouter(
    prefix="/organisations",
    tags=["organisations"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Organisation)
def create_organisation(organisation: schemas.OrganisationCreate, db: Session = Depends(get_db)):
    db_organisation = models.Organisation(name=organisation.name)
    db.add(db_organisation)
    db.commit()
    db.refresh(db_organisation)
    return db_organisation

from typing import Optional

@router.get("/", response_model=List[schemas.Organisation])
def read_organisations(search: Optional[str] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(models.Organisation)
    if search:
        query = query.filter(models.Organisation.name.ilike(f"%{search}%"))
    organisations = query.offset(skip).limit(limit).all()
    return organisations

@router.get("/{organisation_id}", response_model=schemas.Organisation)
def read_organisation(organisation_id: int, db: Session = Depends(get_db)):
    db_organisation = db.query(models.Organisation).filter(models.Organisation.id == organisation_id).first()
    if db_organisation is None:
        raise HTTPException(status_code=404, detail="Organisation not found")
    return db_organisation

@router.put("/{organisation_id}", response_model=schemas.Organisation)
def update_organisation(organisation_id: int, organisation: schemas.OrganisationUpdate, db: Session = Depends(get_db)):
    db_organisation = db.query(models.Organisation).filter(models.Organisation.id == organisation_id).first()
    if db_organisation is None:
        raise HTTPException(status_code=404, detail="Organisation not found")
    db_organisation.name = organisation.name
    db.commit()
    db.refresh(db_organisation)
    return db_organisation

@router.delete("/{organisation_id}", response_model=schemas.Organisation)
def delete_organisation(organisation_id: int, db: Session = Depends(get_db)):
    db_organisation = db.query(models.Organisation).filter(models.Organisation.id == organisation_id).first()
    if db_organisation is None:
        raise HTTPException(status_code=404, detail="Organisation not found")
    db.delete(db_organisation)
    db.commit()
    return db_organisation
