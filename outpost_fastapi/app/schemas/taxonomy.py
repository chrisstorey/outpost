from pydantic import BaseModel
from typing import Optional, List

class TaxonomyBase(BaseModel):
    name: str
    parent_id: Optional[int] = None

class TaxonomyCreate(TaxonomyBase):
    pass

class TaxonomyUpdate(TaxonomyBase):
    pass

class Taxonomy(TaxonomyBase):
    id: int
    children: List['Taxonomy'] = []

    class Config:
        orm_mode = True

Taxonomy.update_forward_refs()
