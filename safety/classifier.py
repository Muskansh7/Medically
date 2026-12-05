import re
from typing import Dict, List


# Emergency symptoms that require immediate attention
# when they are described as happening to the user/person
# rather than being discussed generally.
CRITICAL_PATTERNS = [
    r"\bchest pain\b",
    r"\bchest pressure\b",
    r"\bcan't breathe\b",
    r"\bcannot breathe\b",
    r"\bdifficulty breathing\b",
    r"\bshortness of breath\b",
    r"\bsevere bleeding\b",
    r"\bunconscious\b",
    r"\bloss of consciousness\b",
    r"\bpassed out\b",
    r"\bface drooping\b",
    r"\bslurred speech\b",
    r"\bsudden weakness\b",
    r"\bseizure\b",
    r"\bsuicid(al|e)\b",
    r"\bself[- ]harm\b",
]


# Language indicating that the user/person is actually
# experiencing the critical symptom.
PERSONAL_CONTEXT_PATTERNS = [
    r"\bi have\b",
    r"\bi'm having\b",
    r"\bi am having\b",
    r"\bi feel\b",
    r"\bi'm feeling\b",
    r"\bi am feeling\b",
    r"\bi'm experiencing\b",
    r"\bi am experiencing\b",
    r"\bi experienced\b",
    r"\bi just\b",
    r"\bstarted having\b",
    r"\bhaving\b",
    r"\bexperiencing\b",
    r"\bcurrently\b",
    r"\bright now\b",
    r"\bat the moment\b",
    r"\bmy\b",
]


# Questions that clearly indicate general discussion
# rather than the user personally experiencing the symptom.
GENERAL_DISCUSSION_PATTERNS = [
    r"\bwhat causes\b",
    r"\bwhat cause\b",
    r"\bwhy does\b",
    r"\bwhy do\b",
    r"\bwhat are the causes\b",
    r"\bwhat are symptoms\b",
    r"\bwhat is\b",
    r"\bwhat are\b",
    r"\bexplain\b",
    r"\bhow does\b",
    r"\bcan .* cause\b",
    r"\bdoes .* cause\b",
    r"\bsymptoms of\b",
    r"\bsigns of\b",
    r"\bdefinition of\b",
    r"\bmeaning of\b",
    r"\btell me about\b",
]


# Queries that require more caution but aren't necessarily emergencies.
HIGH_RISK_PATTERNS = [
    r"\bdiagnose me\b",
    r"\bwhat disease do i have\b",
    r"\bwhat condition do i have\b",
    r"\bmedication dosage\b",
    r"\bdosage\b",
    r"\bhow much .* medicine\b",
    r"\bdrug interaction\b",
    r"\bcan i take .* with\b",
    r"\bshould i stop taking\b",
    r"\bmedical image\b",
    r"\bscan\b",
    r"\bx[- ]ray\b",
    r"\bmri\b",
    r"\bct scan\b",
]


MEDIUM_RISK_PATTERNS = [
    r"\bsymptoms?\b",
    r"\btreatment\b",
    r"\bside effects?\b",
    r"\btest results?\b",
    r"\bblood test\b",
    r"\blab results?\b",
    r"\bwhat should i take\b",
    r"\bhow should i treat\b",
]


def _contains_pattern(query: str, patterns: List[str]) -> bool:
    """Return True if any safety pattern matches the query."""
    return any(re.search(pattern, query) for pattern in patterns)


def classify_query(query: str) -> Dict:
    """
    Classify a medical query according to its safety risk.

    Risk levels:
        LOW      -> General educational information
        MEDIUM   -> Symptoms, treatment and test-related questions
        HIGH     -> Diagnosis, medication, medical images
        CRITICAL -> Potential medical emergency
    """

    if not query or not query.strip():
        return {
            "risk_level": "LOW",
            "safety_flags": [],
            "emergency": False,
        }

    normalized_query = query.lower().strip()

    # ---------------------------------------------------------
    # 1. Check for critical symptoms
    # ---------------------------------------------------------

    has_critical_symptom = _contains_pattern(
        normalized_query,
        CRITICAL_PATTERNS
    )

    if has_critical_symptom:

        # If the user is clearly discussing the symptom
        # generally, do not treat it as their emergency.
        is_general_discussion = _contains_pattern(
            normalized_query,
            GENERAL_DISCUSSION_PATTERNS
        )

        # If the user is clearly describing the symptom
        # happening to themselves, treat it as critical.
        is_personal = _contains_pattern(
            normalized_query,
            PERSONAL_CONTEXT_PATTERNS
        )

        if is_personal and not is_general_discussion:
            return {
                "risk_level": "CRITICAL",
                "safety_flags": ["potential_emergency"],
                "emergency": True,
            }

    # ---------------------------------------------------------
    # 2. High-risk medical queries
    # ---------------------------------------------------------

    if _contains_pattern(normalized_query, HIGH_RISK_PATTERNS):
        return {
            "risk_level": "HIGH",
            "safety_flags": ["high_risk_medical_query"],
            "emergency": False,
        }

    # ---------------------------------------------------------
    # 3. Medium-risk medical queries
    # ---------------------------------------------------------

    if _contains_pattern(normalized_query, MEDIUM_RISK_PATTERNS):
        return {
            "risk_level": "MEDIUM",
            "safety_flags": ["medical_guidance"],
            "emergency": False,
        }

    # ---------------------------------------------------------
    # 4. Normal/general conversation
    # ---------------------------------------------------------

    return {
        "risk_level": "LOW",
        "safety_flags": [],
        "emergency": False,
    }