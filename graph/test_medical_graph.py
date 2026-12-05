from graph.medical_graph import medical_graph


def test_query(query, image_path=None):

    state = {
        "query": query,
        "image_path": image_path
    }

    result = medical_graph.invoke(state)

    print("\nQuery:", query)
    print("Risk:", result.get("risk_level"))
    print("Emergency:", result.get("emergency"))
    print("Route:", result.get("route"))
    print("Answer:", result.get("draft_answer"))
    print("-" * 60)


if __name__ == "__main__":

    # RAG
    test_query(
        "What is diabetes?"
    )

    # Vision
    test_query(
        "Analyze this X-ray"
    )

    # General
    test_query(
        "Hello, how are you?"
    )

    # Emergency
    test_query(
        "I have severe chest pain and difficulty breathing"
    )