import time
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.product import Product, Batch
from app.models.complaint import Complaint
from app.models.audit import AgentRun
from app.agents.graph import run_risk_assessment
from app.core.config import get_settings
from app.schemas.complaint import (
    AiCopilotAnalyzeRequest,
    AiCopilotAnalyzeResponse,
    DuplicateMatch,
)

router = APIRouter(prefix="/ai-copilot", tags=["ai-copilot"])
settings = get_settings()


def _build_product_context(db: Session, product_id, batch_id) -> str:
    parts = []
    if product_id:
        product = db.query(Product).filter(Product.id == product_id).first()
        if product:
            parts.append(f"Product: {product.name} ({product.product_type.value}, {product.dosage_form or 'n/a'})")
    if batch_id:
        batch = db.query(Batch).filter(Batch.id == batch_id).first()
        if batch:
            parts.append(f"Batch: {batch.batch_number}, expiry {batch.expiry_date}")
    return " | ".join(parts)


def _build_recent_complaints_context(db: Session, product_id, limit: int = 15) -> str:
    """Short digest of recent complaints for the same product, used for duplicate detection."""
    query = db.query(Complaint).order_by(Complaint.received_date.desc()).limit(limit)
    if product_id:
        query = query.filter(Complaint.product_id == product_id)
    recent = query.all()

    lines = []
    for c in recent:
        desc = (c.ai_summary or c.description or "")[:200]
        lines.append(f"- id={c.id} number={c.complaint_number}: {desc}")
    return "\n".join(lines)


@router.post("/analyze", response_model=AiCopilotAnalyzeResponse)
def analyze_complaint(payload: AiCopilotAnalyzeRequest, db: Session = Depends(get_db)):
  
    product_context = _build_product_context(db, payload.product_id, payload.batch_id)
    recent_context = _build_recent_complaints_context(db, payload.product_id)

    started = time.time()
    result = run_risk_assessment(
        raw_text=payload.raw_text,
        product_context=product_context,
        recent_complaints_context=recent_context,
    )
    elapsed_ms = int((time.time() - started) * 1000)

    # Log the agent run for auditability (not tied to a saved Complaint yet,
    # since analysis can happen before the form is submitted).
    db.add(AgentRun(
        complaint_id=None,
        node_name="ai_intake_pipeline",
        model_used=f"{settings.GROQ_TRIAGE_MODEL}+{settings.GROQ_REASONING_MODEL}",
        input_summary=payload.raw_text[:500],
        output=str(result)[:2000],
    ))
    db.commit()

    duplicate_matches = [
        DuplicateMatch(
            complaint_id=m["complaint_id"],
            complaint_number=m.get("complaint_number", ""),
            similarity_score=float(m.get("similarity_score", 0)),
            reason=m.get("reason", ""),
        )
        for m in result.get("duplicate_matches", [])
        if m.get("complaint_id")
    ]

    return AiCopilotAnalyzeResponse(
        extracted_complaint_source=result.get("complaint_source"),
        extracted_customer_name=result.get("customer_name"),
        extracted_product_name=result.get("product_name"),
        extracted_product_strength=result.get("product_strength"),
        extracted_batch_number=result.get("batch_number"),
        extracted_manufacturing_date=result.get("manufacturing_date"),
        extracted_expiry_date=result.get("expiry_date"),
        extracted_quantity_affected=result.get("quantity_affected"),
        extracted_quantity_unit=result.get("quantity_unit"),
        suggested_category=result["category"],
        extracted_complaint_date=result.get("complaint_date"),
        summary=result["summary"],
        suggested_severity=result["severity"],
        suggested_priority=result["priority"],
        confidence=result["confidence"],
        is_adverse_event_flagged=result["is_adverse_event"],
        completeness_score=result["completeness_score"],
        missing_information=result.get("missing_information", []),
        duplicate_matches=duplicate_matches,
        reasoning=result.get("reasoning", ""),
    )