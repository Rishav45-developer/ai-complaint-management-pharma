from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.complaint import Complaint


def generate_complaint_number(db: Session) -> str:
    
    year = datetime.utcnow().year
    prefix = f"CMP-{year}-"

    count_this_year = (
        db.query(func.count(Complaint.id))
        .filter(Complaint.complaint_number.like(f"{prefix}%"))
        .scalar()
    ) or 0

    next_seq = count_this_year + 1
    return f"{prefix}{next_seq:06d}"