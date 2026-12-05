from typing import Dict


def generate_final_response(state: Dict) -> str:

    risk_level = state.get(
        "risk_level",
        "LOW"
    )

    emergency = state.get(
        "emergency",
        False
    )

    draft_answer = state.get(
        "draft_answer",
        ""
    )

    urgency_stage = state.get(
        "urgency_stage"
    )

    missing_information = state.get(
        "missing_information",
        []
    )

    # --------------------------------------------------
    # EMERGENCY
    # --------------------------------------------------

    if emergency or risk_level == "CRITICAL":

        return (
            f"{draft_answer}\n\n"
            "### 🔴 Current urgency: EMERGENCY\n\n"
            "Please seek immediate medical attention or contact "
            "your local emergency services. Do not rely on this "
            "chatbot for emergency diagnosis or treatment."
        )

    # --------------------------------------------------
    # SYMPTOM ASSESSMENT
    # --------------------------------------------------

    if urgency_stage:

        stage_labels = {
            "MILD_MONITOR": "🟢 Mild / Monitor",
            "NEEDS_EVALUATION": "🟡 Needs Medical Evaluation",
            "URGENT": "🟠 Urgent",
            "EMERGENCY": "🔴 Emergency"
        }

        stage = stage_labels.get(
            urgency_stage,
            urgency_stage
        )

        response = draft_answer

        response += (
            f"\n\n### Current urgency stage\n"
            f"**{stage}**"
        )

        if missing_information:

            response += (
                "\n\n### Information that would help\n"
            )

            for item in missing_information:
                response += f"- {item}\n"

        response += (
            "\n\n### When to seek further help\n"
            "If your symptoms become significantly worse, new "
            "concerning symptoms appear, or you are unsure about "
            "their severity, seek medical evaluation."
        )

        return response

    # --------------------------------------------------
    # HIGH RISK
    # --------------------------------------------------

    if risk_level == "HIGH":

        return (
            "I can provide general medical information, but I "
            "cannot provide a definitive diagnosis or personalized "
            "treatment instructions.\n\n"
            f"{draft_answer}\n\n"
            "Please consult a qualified healthcare professional "
            "for personalized medical advice."
        )

    # --------------------------------------------------
    # EVIDENCE CHECK
    # --------------------------------------------------

    evidence_supported = state.get(
        "evidence_supported",
        True
    )

    if not evidence_supported:

        return (
            "I could not verify all of the information in the "
            "generated answer against the available medical sources.\n\n"
            "Please treat the information as general educational "
            "guidance and consult a qualified healthcare professional."
        )

    # --------------------------------------------------
    # NORMAL RESPONSE
    # --------------------------------------------------

    return draft_answer