from src.agents.llm import CareerLLM


def test_llm():

    llm = CareerLLM()

    response = llm.generate(
        """
        Give three important skills
        for a fresher Machine Learning
        Engineer.
        """
    )

    assert response

    print("\nLLM RESPONSE:")
    print(response)