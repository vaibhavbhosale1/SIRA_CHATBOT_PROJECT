from config import get_generator_llm

def refiner_agent(state):
    llm = get_generator_llm()

    critique = state["critique"]

    prompt = f"""
    Improve the answer based on the feedback.

    Original Question:
    {state['query']}

    Current Answer:
    {state['answer']}

    Issues:
    {critique['issues']}

    Suggestions:
    {critique['suggestions']}

    Provide a significantly improved and more complete answer.
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }