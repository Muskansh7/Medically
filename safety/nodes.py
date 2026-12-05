from graph.state import MedicalGraphState
from safety.classifier import classify_query


def safety_check_node(state: MedicalGraphState) -> dict:
    """
    LangGraph node that performs the initial medical safety check.

    Reads:
        state["query"]

    Writes:
        risk_level
        safety_flags
        emergency
    """

    query = state.get("query", "")

    safety_result = classify_query(query)

    return {
        "risk_level": safety_result["risk_level"],
        "safety_flags": safety_result["safety_flags"],
        "emergency": safety_result["emergency"],
    }