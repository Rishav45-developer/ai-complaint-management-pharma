import enum

class UserRole(str, enum.Enum):
    ADMIN = "admin"
    QA_MANAGER = "qa_manager"
    INVESTIGATOR = "investigator"
    CSR = "csr"

class  ProductType(str, enum.Enum):
    API = "api"
    FDF = "fdf"

class ComplaintChannel(str, enum.Enum):
    EMAIL = "email"
    PHONE = "phone"
    PORTAL = "portal"
    LETTER = "letter"
    SALES_REP = "sales_rep"

class ComplaintCategory(str, enum.Enum):
    PRODUCT_QUALITY = "product_quality"
    PACKAGING = "packaging"
    LABELING = "labeling"
    EFFICACY = "efficacy"
    ADVERSE_EVENT = "adverse_event"           
    DOCUMENTATION = "documentation"           
    DELIVERY = "delivery"
    COUNTERFEIT_SUSPECTED = "counterfeit_suspected"
    OTHER = "other"


class Severity(str, enum.Enum):
    CRITICAL = "critical"   # patient safety risk, potential recall trigger
    MAJOR = "major"
    MINOR = "minor"


class ComplaintStatus(str, enum.Enum):
    NEW = "new"
    TRIAGED = "triaged"                 # AI/QA has classified severity & category
    UNDER_INVESTIGATION = "under_investigation"
    ROOT_CAUSE_IDENTIFIED = "root_cause_identified"
    CAPA_IN_PROGRESS = "capa_in_progress"
    PENDING_CUSTOMER_RESPONSE = "pending_customer_response"
    CLOSED = "closed"
    REJECTED = "rejected"               # invalid / not a genuine complaint


class CapaStatus(str, enum.Enum):
    PROPOSED = "proposed"
    APPROVED = "approved"
    IN_PROGRESS = "in_progress"
    IMPLEMENTED = "implemented"
    EFFECTIVENESS_CHECK_PENDING = "effectiveness_check_pending"
    CLOSED = "closed"


class CapaType(str, enum.Enum):
    CORRECTIVE = "corrective"
    PREVENTIVE = "preventive"
    BOTH = "both"           

class Severity(str, enum.Enum):
    CRITICAL = "critical"   # patient safety risk, potential recall trigger
    MAJOR = "major"
    MINOR = "minor"


class Priority(str, enum.Enum):
    """
    Distinct from Severity: severity = how bad the defect is, priority =
    how urgently it needs to be actioned. A minor labeling defect on a
    huge recall-sensitive batch might still be high priority to close out
    fast, for example.
    """
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"    