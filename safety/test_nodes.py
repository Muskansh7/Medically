from safety.nodes import safety_check_node


def test_safety_check():
    state = {
        "query": "I have severe chest pain and difficulty breathing"
    }

    result = safety_check_node(state)

    print("Safety result:")
    print(result)


if __name__ == "__main__":
    test_safety_check()