import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, Date, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db.database import Base
from app.models.enums import CapaStatus, CapaType


class Investigation(Base):
    __tablename__ = "investigations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    complaint_id = Column(UUID(as_uuid=True), ForeignKey("complaints.id"), nullable=False, unique=True)
    assigned_to_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)

    investigation_notes = Column(Text, nullable=True)      # human-entered findings
    ai_root_cause_suggestions = Column(Text, nullable=True)  # AI-generated hypotheses (JSON string)
    confirmed_root_cause = Column(Text, nullable=True)      # QA-confirmed final root cause

    started_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)

    complaint = relationship("Complaint", back_populates="investigation")
    assigned_to = relationship("User", back_populates="investigations_assigned")
    capas = relationship("Capa", back_populates="investigation")


class Capa(Base):
    __tablename__ = "capas"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    investigation_id = Column(UUID(as_uuid=True), ForeignKey("investigations.id"), nullable=False)

    capa_type = Column(Enum(CapaType), nullable=False)
    corrective_action = Column(Text, nullable=True)
    preventive_action = Column(Text, nullable=True)
    ai_suggested_actions = Column(Text, nullable=True)   # AI-drafted suggestions before human edit

    owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    due_date = Column(Date, nullable=True)
    status = Column(Enum(CapaStatus), nullable=False, default=CapaStatus.PROPOSED)

    effectiveness_check_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    closed_at = Column(DateTime, nullable=True)

    investigation = relationship("Investigation", back_populates="capas")