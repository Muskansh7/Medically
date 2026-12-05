from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI

from graph.state import MedicalGraphState


# Load environment variables before creating the OpenAI client
load_dotenv()


# --------------------------------------------------
# Structured Intent Output
# --------------------------------------------------

class IntentClassification(BaseModel):

    intent: Literal[
        "GENERAL",
        "MEDICAL_KNOWLEDGE",
        "SYMPTOM_ASSESSMENT"
    ] = Field(
        description="The user's primary intent."
    )

    reason: str = Field(
        description="Short explanation for why this intent was selected."
    )


# --------------------------------------------------
# Intent Classifier
# --------------------------------------------------

router_llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

structured_router = router_llm.with_structured_output(
    IntentClassification
)


router_prompt = """
You are the intent classifier for MediBot AI.

Classify the user's message into exactly ONE category.

GENERAL:
- Casual conversation
- Greetings
- Questions about the chatbot
- Non-medical conversation

MEDICAL_KNOWLEDGE:
- User wants general medical information.
- They are asking about diseases, anatomy, medicines,
  treatments, causes, symptoms in general, etc.
- They are NOT primarily asking for assessment of their own symptoms.

SYMPTOM_ASSESSMENT:
- User is describing their own symptoms, health situation,
  test results, or physical condition.
- They want to understand what their symptoms might mean,
  how concerning they may be, or what they should do next.
- Symptoms can be mild, normal/common, moderate, or concerning.
- Do NOT assume that mentioning a symptom means the user has a disease.

Important:
- Understand the meaning of the entire message.
- Do not classify based only on individual keywords.
- If a user asks a medical question AND describes their own symptoms,
  prefer SYMPTOM_ASSESSMENT.
- Emergency detection is handled separately by the safety layer.

User message:
{query}
"""


def query_router(state: MedicalGraphState) -> dict:

    query = state.get("query", "").strip()

    # --------------------------------------------------
    # Emergency always has priority
    # --------------------------------------------------

    if state.get("emergency") or state.get("risk_level") == "CRITICAL":
        return {
            "route": "emergency",
            "intent": "SYMPTOM_ASSESSMENT",
            "intent_reason": "Potential emergency detected by safety layer."
        }

    # --------------------------------------------------
    # Image input
    # --------------------------------------------------

    if state.get("image_path"):
        return {
            "route": "vision",
            "intent": "SYMPTOM_ASSESSMENT",
            "intent_reason": "Medical image provided."
        }

    # --------------------------------------------------
    # LLM Intent Classification
    # --------------------------------------------------

    result = structured_router.invoke(
        router_prompt.format(query=query)
    )

    if result.intent == "GENERAL":
        route = "general"

    elif result.intent == "MEDICAL_KNOWLEDGE":
        route = "rag"

    else:
        route = "symptom_assessment"

    return {
        "route": route,
        "intent": result.intent,
        "intent_reason": result.reason,
    }