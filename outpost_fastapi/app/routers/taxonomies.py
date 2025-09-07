from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..schemas import taxonomy as schemas
from ..models import taxonomy as models
from ..database import get_db

router = APIRouter(
    prefix="/taxonomies",
    tags=["taxonomies"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Taxonomy)
def create_taxonomy(taxonomy: schemas.TaxonomyCreate, db: Session = Depends(get_db)):
    db_taxonomy = models.Taxonomy(**taxonomy.dict())
    db.add(db_taxonomy)
    db.commit()
    db.refresh(db_taxonomy)
    return db_taxonomy

from typing import Optional

@router.get("/", response_model=List[schemas.Taxonomy])
def read_taxonomies(search: Optional[str] = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    query = db.query(models.Taxonomy)
    if search:
        query = query.filter(models.Taxonomy.name.ilike(f"%{search}%"))
    taxonomies = query.offset(skip).limit(limit).all()
    return taxonomies

@router.get("/{taxonomy_id}", response_model=schemas.Taxonomy)
def read_taxonomy(taxonomy_id: int, db: Session = Depends(get_db)):
    db_taxonomy = db.query(models.Taxonomy).filter(models.Taxonomy.id == taxonomy_id).first()
    if db_taxonomy is None:
        raise HTTPException(status_code=404, detail="Taxonomy not found")
    return db_taxonomy

@router.put("/{taxonomy_id}", response_model=schemas.Taxonomy)
def update_taxonomy(taxonomy_id: int, taxonomy: schemas.TaxonomyUpdate, db: Session = Depends(get_db)):
    db_taxonomy = db.query(models.Taxonomy).filter(models.Taxonomy.id == taxonomy_id).first()
    if db_taxonomy is None:
        raise HTTPException(status_code=404, detail="Taxonomy not found")

    update_data = taxonomy.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_taxonomy, key, value)

    db.commit()
    db.refresh(db_taxonomy)
    return db_taxonomy

@router.delete("/{taxonomy_id}", response_model=schemas.Taxonomy)
def delete_taxonomy(taxonomy_id: int, db: Session = Depends(get_db)):
    db_taxonomy = db.query(models.Taxonomy).filter(models.Taxonomy.id == taxonomy_id).first()
    if db_taxonomy is None:
        raise HTTPException(status_code=404, detail="Taxonomy not found")
    db.delete(db_taxonomy)
    db.commit()
    return db_taxonomy
