
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate

load_dotenv()

ROOT = Path(__file__).resolve().parents[1]
VECTORSTORE_PATH = ROOT / "vectorstore" / "db_faiss_openai"

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vectorstore = FAISS.load_local(
    str(VECTORSTORE_PATH),
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

prompt = PromptTemplate.from_template(
    """
You are MediBot, a medical information assistant.

Answer the user's question using ONLY the provided context.

Rules:
- Do not invent medical facts.
- If the context does not contain enough information, say so.
- Do not provide a definitive personal diagnosis.
- Do not prescribe medication or provide personalized dosage instructions.
- For potentially serious symptoms, encourage the user to seek professional medical care.
- Keep the answer clear and understandable.

Context:
{context}

Question:
{question}

Answer:
"""
)

document_chain = prompt | llm


def run_rag_agent(query: str) -> dict:
    if not query or not query.strip():
        return {
            "answer": "Please enter a medical question.",
            "source_documents": [],
        }

    documents = retriever.invoke(query)

    if not documents:
        return {
            "answer": "I could not find relevant information in the available medical documents.",
            "source_documents": [],
        }

    context = "\n\n".join(
        document.page_content for document in documents
    )

    response = document_chain.invoke({
        "context": context,
        "question": query,
    })

    return {
        "answer": response.content,
        "source_documents": documents,
    }
