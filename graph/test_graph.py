from graph.medical_graph import medical_graph


def run_test(query: str):

    result = medical_graph.invoke({
        "query": query,
        "conversation_history": []
    })

    print("\n" + "=" * 70)

    print("QUERY:")
    print(query)

    print("\nINTENT:")
    print(result.get("intent"))

    print("\nINTENT REASON:")
    print(result.get("intent_reason"))

    print("\nRISK LEVEL:")
    print(result.get("risk_level"))

    print("\nEMERGENCY:")
    print(result.get("emergency"))

    print("\nROUTE:")
    print(result.get("route"))

    print("\nSYMPTOMS:")
    print(result.get("symptoms"))

    print("\nURGENCY STAGE:")
    print(result.get("urgency_stage"))

    print("\nMISSING INFORMATION:")
    print(result.get("missing_information"))

    print("\nDRAFT ANSWER:")
    print(result.get("draft_answer"))

    print("\nFINAL ANSWER:")
    print(result.get("final_answer"))

    print("=" * 70)


if __name__ == "__main__":

    # General
    run_test(
        "Hi, how are you?"
    )

    # Medical knowledge
    run_test(
        "What is diabetes?"
    )

    # Mild symptom
    run_test(
        "I have had a mild headache since this morning."
    )

    # More concerning symptom
    run_test(
        "I have been feeling weak and dizzy for several days "
        "and it seems to be getting worse."
    )

    # Emergency
    run_test(
        "I have severe chest pain and difficulty breathing."
    )