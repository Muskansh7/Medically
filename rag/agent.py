from pathlib import Path

from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


load_dotenv()


VECTORSTORE_PATH = Path("vectorstore/db_faiss")
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
OPENAI_MODEL = "gpt-4o-mini"


# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)


# Load existing FAISS vector store
vectorstore = FAISS.load_local(
    str(VECTORSTORE_PATH),
    embeddings,
    allow_dangerous_deserialization=True
)


# Create retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)


# LLM
llm = ChatOpenAI(
    model=OPENAI_MODEL,
    temperature=0
)


# RAG prompt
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
    """
    Retrieve relevant medical documents and generate
    an answer grounded in those documents.
    """

    if not query or not query.strip():
        return {
            "answer": "Please enter a medical question.",
            "source_documents": [],
        }

    # Retrieve relevant documents
    documents = retriever.invoke(query)

    # Combine retrieved documents into context
    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    # Generate answer
    response = document_chain.invoke({
        "context": context,
        "question": query,
    })

    return {
        "answer": response.content,
        "source_documents": documents,
    }