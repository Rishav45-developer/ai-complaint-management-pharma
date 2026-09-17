
from typing import TypedDict


class RiskAssessmentState(TypedDict, total=False):
    # ---- input ----
    raw_text: str
    product_context: str          # human-readable product/batch info, injected as context
    recent_complaints_context: str  # short digest of recent complaints, for duplicate detection

    # ---- filled in by extract_node: Section 1 (Origin & Customer) ----
    complaint_source: str
    customer_name: str

    # ---- filled in by extract_node: Section 2 (Product & Batch) ----
    product_name: str
    product_strength: str
    batch_number: str
    manufacturing_date: str
    expiry_date: str
    quantity_affected: float
    quantity_unit: str

    # ---- filled in by extract_node: Section 3 (Complaint Details) ----
    category: str
    complaint_date: str
    summary: str

    # ---- filled in by extract_node: Section 4 (Assessment & Priority) ----
    severity: str
    priority: str
    confidence: float
    is_adverse_event: bool
    reasoning: str

    # ---- filled in by completeness_node ----
    completeness_score: float
    missing_information: list

    # ---- filled in by duplicate_check_node ----
    duplicate_matches: list