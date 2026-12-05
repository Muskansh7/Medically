from types import SimpleNamespace
import graph.router as router_module
from graph.router import query_router



def test_medical_knowledge_route(monkeypatch):
    def mock_invoke(prompt):
        return SimpleNamespace(
            intent="MEDICAL_KNOWLEDGE",
            reason="General medical information"
        )

    monkeypatch.setattr(
        router_module,
        "structured_router",
        SimpleNamespace(invoke=mock_invoke),
        raising=False
    )

    result = query_router({"query": "What is diabetes?"})

    assert result["route"] == "rag"
    assert result["intent"] == "MEDICAL_KNOWLEDGE"


def test_symptom_assessment_route(monkeypatch):
    def mock_invoke(prompt):
        return SimpleNamespace(
            intent="SYMPTOM_ASSESSMENT",
            reason="Personal symptoms"
        )

    monkeypatch.setattr(
    router_module,
    "structured_router",
    SimpleNamespace(invoke=mock_invoke)
)

    result = query_router({"query": "I have a fever"})

    assert result["route"] == "symptom_assessment"


def test_general_route(monkeypatch):
    def mock_invoke(prompt):
        return SimpleNamespace(
            intent="GENERAL",
            reason="Casual conversation"
        )

    monkeypatch.setattr(
    router_module,
    "structured_router",
    SimpleNamespace(invoke=mock_invoke)
)

    result = query_router({"query": "Hello, how are you?"})

    assert result["route"] == "general"


def test_emergency_route():
    result = query_router({
        "query": "Emergency",
        "emergency": True,
        "risk_level": "CRITICAL"
    })

    assert result["route"] == "emergency"


def test_vision_route():
    result = query_router({
        "query": "Analyze this X-ray",
        "image_path": "test.jpg"
    })

    assert result["route"] == "vision"
