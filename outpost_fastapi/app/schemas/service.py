from pydantic import BaseModel
from typing import Optional, List
from .location import Location
from .taxonomy import Taxonomy
from .contact import Contact, ContactCreate, ContactUpdate
from .cost_option import CostOption, CostOptionCreate, CostOptionUpdate
from .regular_schedule import RegularSchedule, RegularScheduleCreate, RegularScheduleUpdate

class ServiceBase(BaseModel):
    name: str
    description: Optional[str] = None
    organisation_id: int

class ServiceCreate(ServiceBase):
    location_ids: List[int] = []
    taxonomy_ids: List[int] = []
    contacts: List[ContactCreate] = []
    cost_options: List[CostOptionCreate] = []
    regular_schedules: List[RegularScheduleCreate] = []

class ServiceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    organisation_id: Optional[int] = None
    status: Optional[str] = None
    location_ids: List[int] = []
    taxonomy_ids: List[int] = []
    contacts: List[ContactUpdate] = []
    cost_options: List[CostOptionUpdate] = []
    regular_schedules: List[RegularScheduleUpdate] = []

class Service(ServiceBase):
    id: int
    status: str
    locations: List[Location] = []
    taxonomies: List[Taxonomy] = []
    contacts: List[Contact] = []
    cost_options: List[CostOption] = []
    regular_schedules: List[RegularSchedule] = []

    class Config:
        orm_mode = True

class CommunityServiceCreate(BaseModel):
    name: str
    description: Optional[str] = None
    location_ids: List[int] = []
    taxonomy_ids: List[int] = []
    contacts: List[ContactCreate] = []
    cost_options: List[CostOptionCreate] = []
    regular_schedules: List[RegularScheduleCreate] = []

class CommunityServiceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    location_ids: List[int] = []
    taxonomy_ids: List[int] = []
    contacts: List[ContactUpdate] = []
    cost_options: List[CostOptionUpdate] = []
    regular_schedules: List[RegularScheduleUpdate] = []
