from typing import List, Dict, Any

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


prompt = PromptTemplate.from_template(
    """
You are an evidence verification system for a medical RAG chatbot.

Your job is to check whether the draft answer is supported by the
retrieved medical documents.

Retrieved documents:
{context}

Draft answer:
{answer}

Rules:

1. Check the factual claims in the draft answer against the retrieved documents.
2. Do not assume information that is not present in the documents.
3. If the answer is fully supported, return SUPPORTED.
4. If some claims are not supported, return UNSUPPORTED.
5. Do not rewrite the answer.
6. Keep your response concise.

Return exactly one of:

SUPPORTED

or

UNSUPPORTED
"""
)


def check_evidence(
    answer: str,
    documents: List[Any]
) -> Dict[str, Any]:
    """
    Check whether an answer is supported by retrieved documents.
    """

    if not answer or not documents:
        return {
            "supported": False,
            "unsupported_claims": [
                "No sufficient evidence was available."
            ]
        }

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    response = (prompt | llm).invoke({
        "context": context,
        "answer": answer,
    })

    result = response.content.strip().upper()

    if "SUPPORTED" in result and "UNSUPPORTED" not in result:
        return {
            "supported": True,
            "unsupported_claims": []
        }

    return {
        "supported": False,
        "unsupported_claims": [
            "The draft answer contains claims that could not be fully verified against the retrieved evidence."
        ]
    }