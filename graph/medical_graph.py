from langgraph.graph import StateGraph, START, END

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

from graph.state import MedicalGraphState
from safety.nodes import safety_check_node
from graph.router import query_router
from rag.agent import run_rag_agent
from vision.agent import run_vision_agent
from agents.symptom_agent import run_symptom_agent
from agents.evidence_checker import check_evidence
from safety.response import generate_final_response



# --------------------------------------------------
# General Agent
# --------------------------------------------------

# --------------------------------------------------
# General Agent
# --------------------------------------------------

general_llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2
)


general_prompt = PromptTemplate.from_template(
    """
You are MediBot AI.

Answer the user's general conversational question naturally.

Rules:
- Answer the actual question.
- Be concise and logical.
- Do not invent facts.
- If the user asks for medical assessment, do not diagnose them.
- Medical questions requiring evidence should be handled by the medical
  knowledge or symptom assessment systems.

User:
{query}

Answer:
"""
)


general_chain = general_prompt | general_llm


general_chain = general_prompt | general_llm

# --------------------------------------------------
# Agent placeholder nodes
# --------------------------------------------------
def symptom_assessment_node(state: MedicalGraphState) -> dict:
    """
    Analyze the user's symptoms and determine the current urgency stage.
    """

    query = state.get("query", "")

    conversation_history = state.get(
        "conversation_history",
        []
    )

    result = run_symptom_agent(
        query,
        conversation_history
    )

    return {
        "draft_answer": result["response"],

        "symptoms": result["symptoms"],

        "duration": result["duration"],

        "severity": result["severity"],

        "progression": result["progression"],

        "associated_symptoms": result["associated_symptoms"],

        "urgency_stage": result["urgency_stage"],

        "possible_explanations": result["possible_explanations"],

        "missing_information": result["missing_information"],
    }


def rag_node(state: MedicalGraphState) -> dict:
    """
    Runs the actual RAG agent using FAISS + OpenAI.
    """

    query = state.get("query", "")

    result = run_rag_agent(query)

    return {
        "draft_answer": result["answer"],
        "retrieved_documents": result["source_documents"],
        "sources": [
            dict(doc.metadata)
            for doc in result["source_documents"]
        ],
    }

def final_response_node(state: MedicalGraphState) -> dict:
    """
    Generate the final safe response shown to the user.
    """

    final_answer = generate_final_response(state)

    return {
        "final_answer": final_answer
    }


def evidence_check_node(state: MedicalGraphState) -> dict:
    """
    Verify the RAG answer against retrieved evidence.
    """

    answer = state.get("draft_answer", "")
    documents = state.get("retrieved_documents", [])

    result = check_evidence(
        answer,
        documents
    )

    return {
        "evidence_supported": result["supported"],
        "unsupported_claims": result["unsupported_claims"],
    }


def vision_node(state: MedicalGraphState) -> dict:
    """
    Runs the Vision agent using Gemini Vision.
    """

    image_path = state.get("image_path")

    if not image_path:
        return {
            "draft_answer": "No image was provided for analysis."
        }

    answer = run_vision_agent(image_path)

    return {
        "draft_answer": answer
    }


def general_node(state: MedicalGraphState) -> dict:

    query = state.get("query", "")

    response = general_chain.invoke({
        "query": query
    })

    return {
        "draft_answer": response.content
    }

def emergency_node(state: MedicalGraphState) -> dict:
    """
    Handle potentially life-threatening medical situations.

    The response is based only on the symptoms actually
    detected by the safety layer.
    """

    return {
        "draft_answer": (
            "The symptoms you described may indicate a medical emergency. "
            "Because potentially serious symptoms were detected, this "
            "situation should not be evaluated by a chatbot alone."
        )
    }

# --------------------------------------------------
# Conditional routing
# --------------------------------------------------

def route_query(state: MedicalGraphState) -> str:

    route = state.get("route", "general")

    if route == "rag":
        return "rag"

    if route == "vision":
        return "vision"

    if route == "symptom_assessment":
        return "symptom_assessment"

    if route == "emergency":
        return "emergency"

    return "general"


# --------------------------------------------------
# Build LangGraph
# --------------------------------------------------

builder = StateGraph(MedicalGraphState)


# Add nodes
builder.add_node("safety_check", safety_check_node)
builder.add_node("query_router", query_router)

builder.add_node("rag", rag_node)
builder.add_node("vision", vision_node)
builder.add_node("symptom_assessment", symptom_assessment_node)
builder.add_node("general", general_node)
builder.add_node("emergency", emergency_node)
builder.add_node("evidence_check", evidence_check_node)
builder.add_node("final_response", final_response_node)


# --------------------------------------------------
# Graph flow
# --------------------------------------------------

builder.add_edge(START, "safety_check")

builder.add_edge("safety_check", "query_router")


# Conditional routing
builder.add_conditional_edges(
    "query_router",
    route_query,
    {
        "rag": "rag",
        "vision": "vision",
        "symptom_assessment": "symptom_assessment",
        "general": "general",
        "emergency": "emergency",
    },
)

builder.add_edge(
    "symptom_assessment",
    "final_response"
)

# Every agent eventually ends the graph
builder.add_edge("rag", "evidence_check")

builder.add_edge("evidence_check", "final_response")

builder.add_edge("vision", "final_response")
builder.add_edge("general", "final_response")
builder.add_edge("emergency", "final_response")

builder.add_edge("final_response", END)


# Compile
medical_graph = builder.compile()