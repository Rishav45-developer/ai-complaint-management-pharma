import uuid
from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import (
    ComplaintChannel,
    ComplaintCategory,
    Severity,
    Priority,
    ComplaintStatus,
)


# ---------- Create (what the "Log Customer Complaint" form submits) ----------

class ComplaintCreate(BaseModel):
    customer_name: str
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    channel: ComplaintChannel
    product_id: uuid.UUID
    batch_id: Optional[uuid.UUID] = None
    description: str = Field(..., min_length=5)
    complaint_date: Optional[datetime] = None
    quantity_affected: Optional[float] = None
    quantity_unit: Optional[str] = "units"

    # These are optional on create because the AI Copilot can suggest them
    # first (via /ai-copilot/analyze) and the human confirms/edits before
    # final submission — but a user can also set them manually.
    category: Optional[ComplaintCategory] = None
    severity: Optional[Severity] = None
    priority: Optional[Priority] = None


class ComplaintOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    complaint_number: str
    customer_name: str
    customer_email: Optional[str]
    customer_phone: Optional[str]
    channel: ComplaintChannel
    product_id: uuid.UUID
    batch_id: Optional[uuid.UUID]
    description: str
    complaint_date: Optional[datetime]
    quantity_affected: Optional[float]
    quantity_unit: Optional[str]
    category: Optional[ComplaintCategory]
    severity: Optional[Severity]
    priority: Optional[Priority]
    ai_confidence: Optional[float]
    ai_summary: Optional[str]
    is_adverse_event_flagged: str
    status: ComplaintStatus
    received_date: datetime
    created_at: datetime


class ComplaintStatusUpdate(BaseModel):
    status: ComplaintStatus


# ---------- AI Copilot ----------

class AiCopilotAnalyzeRequest(BaseModel):
  
    raw_text: str = Field(..., min_length=5)
    product_id: Optional[uuid.UUID] = None
    batch_id: Optional[uuid.UUID] = None


class DuplicateMatch(BaseModel):
    complaint_id: uuid.UUID
    complaint_number: str
    similarity_score: float
    reason: str


class AiCopilotAnalyzeResponse(BaseModel):
   
    # --- Section 1: Origin & Customer Details ---
    extracted_complaint_source: Optional[str] = None   # e.g. "email", "phone" — free text guess, map to ComplaintChannel in frontend
    extracted_customer_name: Optional[str] = None

    # --- Section 2: Product & Batch Identification ---
    extracted_product_name: Optional[str] = None
    extracted_product_strength: Optional[str] = None
    extracted_batch_number: Optional[str] = None
    extracted_manufacturing_date: Optional[str] = None   # kept as free-text/ISO string; AI extraction isn't always a clean date
    extracted_expiry_date: Optional[str] = None
    extracted_quantity_affected: Optional[float] = None
    extracted_quantity_unit: Optional[str] = None

    # --- Section 3: Complaint Details ---
    suggested_category: ComplaintCategory
    extracted_complaint_date: Optional[str] = None
    summary: str   # goes into "Detailed Complaint Description"

    # --- Section 4: Initial Assessment & Priority ---
    suggested_severity: Severity
    suggested_priority: Priority
    confidence: float

    # --- Bonus features ---
    is_adverse_event_flagged: bool
    completeness_score: float          # 0-1, how complete/usable the complaint text is
    missing_information: list[str]      # e.g. ["batch number", "date of use"]
    duplicate_matches: list[DuplicateMatch] = []
    reasoning: str                      # short human-readable explanation of the AI's call