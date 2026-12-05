from typing import TypedDict, List, Dict, Any, Optional


class MedicalGraphState(TypedDict, total=False):

    # --------------------------------------------------
    # User input
    # --------------------------------------------------

    query: str
    image_path: Optional[str]

    # Previous conversation
    conversation_history: List[Dict[str, str]]

    # --------------------------------------------------
    # Safety
    # --------------------------------------------------

    risk_level: str
    safety_flags: List[str]
    emergency: bool

    # --------------------------------------------------
    # Intent
    # --------------------------------------------------

    intent: str
    intent_reason: str

    # --------------------------------------------------
    # Symptom assessment
    # --------------------------------------------------

    symptoms: List[str]
    duration: Optional[str]
    severity: Optional[str]
    progression: Optional[str]
    associated_symptoms: List[str]

    urgency_stage: Optional[str]

    missing_information: List[str]

    possible_explanations: List[str]

    # --------------------------------------------------
    # Routing
    # --------------------------------------------------

    route: str

    # --------------------------------------------------
    # RAG / Evidence
    # --------------------------------------------------

    retrieved_documents: List[Any]
    sources: List[Dict[str, Any]]

    # --------------------------------------------------
    # Model responses
    # --------------------------------------------------

    draft_answer: str
    final_answer: str

    # --------------------------------------------------
    # Verification
    # --------------------------------------------------

    evidence_supported: bool
    unsupported_claims: List[str]

    # --------------------------------------------------
    # Errors
    # --------------------------------------------------

    error: Optional[str]