from typing import List, Optional

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


# Load environment variables
load_dotenv()


# --------------------------------------------------
# Structured Symptom Assessment
# --------------------------------------------------

class SymptomAssessment(BaseModel):

    symptoms: List[str] = Field(
        default_factory=list,
        description="Symptoms explicitly described by the user."
    )

    duration: Optional[str] = Field(
        default=None,
        description="How long the symptoms have been present."
    )

    severity: Optional[str] = Field(
        default=None,
        description="Severity stated or reasonably characterized from the user's description."
    )

    progression: Optional[str] = Field(
        default=None,
        description="Whether symptoms are improving, stable, worsening, sudden, or unknown."
    )

    associated_symptoms: List[str] = Field(
        default_factory=list,
        description="Other symptoms mentioned by the user."
    )

    urgency_stage: str = Field(
        description=(
            "Current urgency stage: "
            "MILD_MONITOR, NEEDS_EVALUATION, URGENT, or EMERGENCY."
        )
    )

    possible_explanations: List[str] = Field(
        default_factory=list,
        description="Reasonable possible explanations, not definitive diagnoses."
    )

    missing_information: List[str] = Field(
        default_factory=list,
        description="Important information needed for better assessment."
    )

    response: str = Field(
        description="A clear user-facing symptom assessment."
    )


# --------------------------------------------------
# LLM
# --------------------------------------------------

symptom_llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

structured_symptom_agent = symptom_llm.with_structured_output(
    SymptomAssessment
)


# --------------------------------------------------
# Prompt
# --------------------------------------------------

symptom_prompt = PromptTemplate.from_template(
    """
You are MediBot AI's symptom assessment agent.

Your job is to understand the user's health situation and provide
a careful preliminary urgency assessment.

You are NOT allowed to provide a definitive diagnosis.

The user may have completely normal/common symptoms.
Do not assume that symptoms indicate a disease.

Assess the overall situation using:

1. Symptoms
2. Duration
3. Severity
4. Progression
5. Associated symptoms
6. Possible explanations
7. Missing information
8. Current urgency

Urgency stages:

MILD_MONITOR:
Symptoms appear mild based on the information provided and
there are no obvious red flags.

NEEDS_EVALUATION:
Symptoms are persistent, worsening, recurrent, involve multiple
features, or cannot reasonably be assessed without professional
evaluation.

URGENT:
The situation may require prompt medical assessment.

EMERGENCY:
Potentially life-threatening features are present.
The safety layer normally handles these before reaching this agent.

Important rules:

- Never say the user definitely has a disease.
- Explain why a possibility is relevant.
- Do not invent symptoms.
- Do not invent test results.
- Clearly separate known information from possibilities.
- If important information is missing, mention it.
- Tell the user what changes would make the situation more concerning.
- Give a clear current urgency stage.
- Use calm, understandable language.
- Keep the answer logically connected rather than listing unrelated diseases.

Conversation history:
{conversation_history}

Current user message:
{query}
"""
)


def run_symptom_agent(
    query: str,
    conversation_history: List[dict]
) -> dict:

    result = structured_symptom_agent.invoke(
        symptom_prompt.format(
            query=query,
            conversation_history=conversation_history
        )
    )

    return result.model_dump()