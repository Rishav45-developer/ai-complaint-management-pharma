
from langchain_core.messages import SystemMessage, HumanMessage

from app.agents.llm import get_triage_llm, get_reasoning_llm, extract_json
from app.agents.state import RiskAssessmentState
from app.models.enums import ComplaintCategory, Severity, Priority

CATEGORY_VALUES = [c.value for c in ComplaintCategory]
SEVERITY_VALUES = [s.value for s in Severity]
PRIORITY_VALUES = [p.value for p in Priority]


def extract_node(state: RiskAssessmentState) -> dict:
   
    llm = get_triage_llm()
    system = SystemMessage(content=f"""You are a pharmaceutical quality assurance assistant that
reads a raw customer complaint (from an email, letter, or portal submission) for an API/FDF
manufacturer, and extracts structured data to auto-fill a complaint intake form.

Extract what you can find. If a field genuinely isn't mentioned in the text, use null for it
— do not invent information that isn't there.

category must be exactly one of: {CATEGORY_VALUES}
severity must be exactly one of: {SEVERITY_VALUES}
  - critical: patient safety risk, possible recall trigger, serious adverse reaction
  - major: significant quality defect but no immediate safety risk
  - minor: cosmetic, labeling, or low-impact issue
priority must be exactly one of: {PRIORITY_VALUES}
  - urgent/high: needs same-day attention (safety risk, angry/escalated customer, large batch)
  - medium/low: normal queue

Respond with ONLY a JSON object, no other text, in this exact shape:
{{
  "complaint_source": "<e.g. email, phone, portal, letter, sales_rep, or null if unclear>",
  "customer_name": "<name or company, or null>",
  "product_name": "<product mentioned, or null>",
  "product_strength": "<e.g. 500mg, or null>",
  "batch_number": "<lot/batch number, or null>",
  "manufacturing_date": "<date if mentioned, or null>",
  "expiry_date": "<date if mentioned, or null>",
  "quantity_affected": <number, or null>,
  "quantity_unit": "<e.g. units, tablets, kg, or null>",
  "category": "<one of the category values>",
  "complaint_date": "<date the issue occurred/was noticed, per the customer, or null>",
  "summary": "<1-2 sentence neutral summary of the complaint, suitable for a QA dashboard>",
  "severity": "<one of the severity values>",
  "priority": "<one of the priority values>",
  "confidence": <float 0-1, your confidence in this overall extraction>,
  "is_adverse_event": <true or false>,
  "reasoning": "<1-2 sentence explanation of the severity/priority call, for a QA reviewer>"
}}""")

    human = HumanMessage(content=f"""Product context (if already selected by the user): {state.get('product_context', 'N/A')}

Complaint text:
\"\"\"{state['raw_text']}\"\"\"""")

    response = llm.invoke([system, human])
    data = extract_json(response.content)

    return {
        "complaint_source": data.get("complaint_source"),
        "customer_name": data.get("customer_name"),
        "product_name": data.get("product_name"),
        "product_strength": data.get("product_strength"),
        "batch_number": data.get("batch_number"),
        "manufacturing_date": data.get("manufacturing_date"),
        "expiry_date": data.get("expiry_date"),
        "quantity_affected": data.get("quantity_affected"),
        "quantity_unit": data.get("quantity_unit"),
        "category": data.get("category", ComplaintCategory.OTHER.value),
        "complaint_date": data.get("complaint_date"),
        "summary": data.get("summary", ""),
        "severity": data.get("severity", Severity.MINOR.value),
        "priority": data.get("priority", Priority.MEDIUM.value),
        "confidence": float(data.get("confidence", 0.5)),
        "is_adverse_event": bool(data.get("is_adverse_event", False)),
        "reasoning": data.get("reasoning", ""),
    }


def completeness_node(state: RiskAssessmentState) -> dict:
    """
    Checks whether the complaint text has enough information to actually
    investigate (batch number, date, description of the defect, quantity
    affected, etc.) and flags what's missing — the "Complaint Completeness
    Checker" bonus feature.
    """
    llm = get_triage_llm()
    system = SystemMessage(content="""You review pharmaceutical customer complaints for
completeness before they go to an investigator. A well-formed complaint should ideally
include: what the defect/issue is, the product and batch/lot number, when it was
noticed, how many units are affected, and contact info to follow up.

Respond with ONLY a JSON object:
{
  "completeness_score": <float 0-1, 1 = fully complete>,
  "missing_information": ["<short label>", ...]
}""")

    human = HumanMessage(content=f"""Complaint text:
\"\"\"{state['raw_text']}\"\"\"""")

    response = llm.invoke([system, human])
    data = extract_json(response.content)

    return {
        "completeness_score": float(data.get("completeness_score", 0.5)),
        "missing_information": data.get("missing_information", []),
    }


def duplicate_check_node(state: RiskAssessmentState) -> dict:
    """
    Compares this complaint against a short digest of recent complaints
    (passed in by the router, pulled from the DB) to flag likely duplicates
    — e.g. multiple customers reporting the same batch defect, which QMS
    treats as a signal worth escalating together.
    """
    recent = state.get("recent_complaints_context", "")
    if not recent.strip():
        return {"duplicate_matches": []}

    llm = get_reasoning_llm()
    system = SystemMessage(content="""You detect likely duplicate/related pharmaceutical
complaints. You'll be given a NEW complaint and a list of RECENT complaints (each with an
id, complaint_number, and short description). Flag any recent complaint that plausibly
describes the same underlying issue (same batch, same defect type, same product).

Respond with ONLY a JSON object:
{
  "matches": [
    {"complaint_id": "<id>", "complaint_number": "<number>", "similarity_score": <0-1>, "reason": "<short reason>"}
  ]
}
If there are no plausible matches, return {"matches": []}.""")

    human = HumanMessage(content=f"""NEW complaint:
\"\"\"{state['raw_text']}\"\"\"

RECENT complaints:
{recent}""")

    response = llm.invoke([system, human])
    data = extract_json(response.content)

    return {"duplicate_matches": data.get("matches", [])}