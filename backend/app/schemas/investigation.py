import uuid
from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict

from app.models.enums import CapaStatus, CapaType


class InvestigationCreate(BaseModel):
    complaint_id: uuid.UUID
    assigned_to_id: Optional[uuid.UUID] = None


class InvestigationUpdate(BaseModel):
    investigation_notes: Optional[str] = None
    confirmed_root_cause: Optional[str] = None


class InvestigationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    complaint_id: uuid.UUID
    assigned_to_id: Optional[uuid.UUID]
    investigation_notes: Optional[str]
    ai_root_cause_suggestions: Optional[str]
    confirmed_root_cause: Optional[str]
    started_at: datetime
    completed_at: Optional[datetime]


class CapaCreate(BaseModel):
    investigation_id: uuid.UUID
    capa_type: CapaType
    corrective_action: Optional[str] = None
    preventive_action: Optional[str] = None
    owner_id: Optional[uuid.UUID] = None
    due_date: Optional[date] = None


class CapaUpdate(BaseModel):
    corrective_action: Optional[str] = None
    preventive_action: Optional[str] = None
    status: Optional[CapaStatus] = None
    effectiveness_check_notes: Optional[str] = None


class CapaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: uuid.UUID
    investigation_id: uuid.UUID
    capa_type: CapaType
    corrective_action: Optional[str]
    preventive_action: Optional[str]
    ai_suggested_actions: Optional[str]
    status: CapaStatus
    due_date: Optional[date]
    created_at: datetime