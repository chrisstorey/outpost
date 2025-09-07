from pydantic import BaseModel
from typing import Optional

class CostOptionBase(BaseModel):
    option: str
    amount: float
    cost_type: str

class CostOptionCreate(CostOptionBase):
    pass

class CostOptionUpdate(BaseModel):
    option: Optional[str] = None
    amount: Optional[float] = None
    cost_type: Optional[str] = None
    service_id: Optional[int] = None

class CostOption(CostOptionBase):
    id: int
    service_id: int

    class Config:
        orm_mode = True
