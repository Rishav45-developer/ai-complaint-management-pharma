
from langgraph.graph import StateGraph, START, END

from app.agents.state import RiskAssessmentState
from app.agents.nodes import (
    extract_node,
    completeness_node,
    duplicate_check_node,
)


def build_risk_assessment_graph():
    graph = StateGraph(RiskAssessmentState)

    graph.add_node("extract", extract_node)
    graph.add_node("completeness", completeness_node)
    graph.add_node("duplicate_check", duplicate_check_node)

    graph.add_edge(START, "extract")
    graph.add_edge("extract", "completeness")
    graph.add_edge("completeness", "duplicate_check")
    graph.add_edge("duplicate_check", END)

    return graph.compile()


# Compiled once at import time and reused across requests.
risk_assessment_graph = build_risk_assessment_graph()


def run_risk_assessment(
    raw_text: str,
    product_context: str = "",
    recent_complaints_context: str = "",
) -> RiskAssessmentState:
    """Convenience entrypoint used by the /ai-copilot/analyze router."""
    initial_state: RiskAssessmentState = {
        "raw_text": raw_text,
        "product_context": product_context,
        "recent_complaints_context": recent_complaints_context,
    }
    return risk_assessment_graph.invoke(initial_state)