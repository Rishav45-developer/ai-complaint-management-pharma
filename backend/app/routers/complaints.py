import json
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.numbering import generate_complaint_number
from app.models.complaint import Complaint
from app.models.audit import AuditLog
from app.models.enums import ComplaintStatus
from app.schemas.complaint import ComplaintCreate, ComplaintOut, ComplaintStatusUpdate

router = APIRouter(prefix="/complaints", tags=["complaints"])


@router.post("", response_model=ComplaintOut)
def create_complaint(payload: ComplaintCreate, db: Session = Depends(get_db)):
    """
    Final submit of the "Log Customer Complaint" form. By this point the
    frontend has usually already called /ai-copilot/analyze and pre-filled
    category/severity — the human can still override them before this call.
    """
    complaint = Complaint(
        complaint_number=generate_complaint_number(db),
        **payload.model_dump(),
    )
    complaint.status = ComplaintStatus.TRIAGED if payload.category else ComplaintStatus.NEW
    db.add(complaint)
    db.commit()
    db.refresh(complaint)

    db.add(AuditLog(
        complaint_id=complaint.id,
        action="complaint_created",
        details=json.dumps({"status": complaint.status.value}),
    ))
    db.commit()

    return complaint


@router.get("", response_model=list[ComplaintOut])
def list_complaints(
    status: ComplaintStatus | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Complaint).order_by(Complaint.received_date.desc())
    if status:
        query = query.filter(Complaint.status == status)
    return query.all()


@router.get("/{complaint_id}", response_model=ComplaintOut)
def get_complaint(complaint_id: str, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint


@router.patch("/{complaint_id}/status", response_model=ComplaintOut)
def update_status(complaint_id: str, payload: ComplaintStatusUpdate, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")

    old_status = complaint.status
    complaint.status = payload.status
    db.add(AuditLog(
        complaint_id=complaint.id,
        action="status_change",
        details=json.dumps({"from": old_status.value, "to": payload.status.value}),
    ))
    db.commit()
    db.refresh(complaint)
    return complaint