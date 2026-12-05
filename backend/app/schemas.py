
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    query: str = Field(
        min_length=1,
        max_length=5000
    )

    conversation_history: list[dict[str, str]] = Field(
        default_factory=list
    )

    image_path: Optional[str] = None


class ChatResponse(BaseModel):
    answer: str
    sources: list = Field(default_factory=list)
    urgency_stage: Optional[str] = None
    risk_level: Optional[str] = None
