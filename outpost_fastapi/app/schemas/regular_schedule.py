from pydantic import BaseModel
from typing import Optional
from datetime import time

class RegularScheduleBase(BaseModel):
    weekday: int
    opens_at: time
    closes_at: time

class RegularScheduleCreate(RegularScheduleBase):
    pass

class RegularScheduleUpdate(BaseModel):
    weekday: Optional[int] = None
    opens_at: Optional[time] = None
    closes_at: Optional[time] = None
    service_id: Optional[int] = None

class RegularSchedule(RegularScheduleBase):
    id: int
    service_id: int

    class Config:
        orm_mode = True
