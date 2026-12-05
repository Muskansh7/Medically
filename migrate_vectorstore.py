
from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parent
OLD_PATH = ROOT / "vectorstore" / "db_faiss"
NEW_PATH = ROOT / "vectorstore" / "db_faiss_openai"

if not OLD_PATH.exists():
    raise FileNotFoundError(f"Existing vector store not found: {OLD_PATH}")

if NEW_PATH.exists():
    raise FileExistsError(
        f"{NEW_PATH} already exists. Back it up or rename it before migrating."
    )

print("Loading existing MiniLM vector store...")

old_embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

old_store = FAISS.load_local(
    str(OLD_PATH),
    old_embeddings,
    allow_dangerous_deserialization=True
)

documents = list(old_store.docstore._dict.values())

if not documents:
    raise ValueError("No documents found in the existing vector store.")

print(f"Found {len(documents)} documents.")
print("Generating OpenAI embeddings...")

new_embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

new_store = FAISS.from_documents(
    documents,
    new_embeddings
)

NEW_PATH.mkdir(parents=True, exist_ok=True)
new_store.save_local(str(NEW_PATH))

print(f"Migration complete. New vector store saved at: {NEW_PATH}")
print(f"Total documents migrated: {len(documents)}")
