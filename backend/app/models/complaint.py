import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, Enum, ForeignKey, Float
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.db.database import Base
from app.models.enums import (
    ComplaintChannel,
    ComplaintCategory,
    Severity,
    Priority,
    ComplaintStatus,
)


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    complaint_number = Column(String(30), unique=True, nullable=False, index=True)  # e.g. CMP-2026-000123

    # Customer / source info
    customer_name = Column(String(200), nullable=False)
    customer_email = Column(String(150), nullable=True)
    customer_phone = Column(String(50), nullable=True)
    channel = Column(Enum(ComplaintChannel), nullable=False)

    # What the complaint is about
    product_id = Column(UUID(as_uuid=True), ForeignKey("products.id"), nullable=False)
    batch_id = Column(UUID(as_uuid=True), ForeignKey("batches.id"), nullable=True)
    description = Column(Text, nullable=False)   # raw complaint text as received
    complaint_date = Column(DateTime, nullable=True)   # when the ISSUE occurred, per the customer (vs received_date below = when WE logged it)
    quantity_affected = Column(Float, nullable=True)
    quantity_unit = Column(String(20), nullable=True, default="units")  # e.g. "units", "kg"

    # Classification (populated by AI agent, editable by QA)
    category = Column(Enum(ComplaintCategory), nullable=True)
    severity = Column(Enum(Severity), nullable=True)
    priority = Column(Enum(Priority), nullable=True)
    ai_confidence = Column(Float, nullable=True)          # 0-1, model's confidence in classification
    ai_summary = Column(Text, nullable=True)               # AI-generated concise summary
    is_adverse_event_flagged = Column(String(10), default="no")  # "yes"/"no" - routes to pharmacovigilance

    status = Column(Enum(ComplaintStatus), nullable=False, default=ComplaintStatus.NEW)

    logged_by_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    received_date = Column(DateTime, default=datetime.utcnow)
    triaged_date = Column(DateTime, nullable=True)
    closed_date = Column(DateTime, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    product = relationship("Product", back_populates="complaints")
    batch = relationship("Batch", back_populates="complaints")
    logged_by = relationship(
        "User", back_populates="complaints_logged", foreign_keys=[logged_by_id]
    )
    investigation = relationship(
        "Investigation", back_populates="complaint", uselist=False
    )
    audit_logs = relationship("AuditLog", back_populates="complaint")
    agent_runs = relationship("AgentRun", back_populates="complaint")