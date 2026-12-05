from rag.agent import run_rag_agent


result = run_rag_agent(
    "What is diabetes?"
)

print("\nANSWER:")
print(result["answer"])

print("\nSOURCES:")
for doc in result["source_documents"]:
    print(doc.metadata)