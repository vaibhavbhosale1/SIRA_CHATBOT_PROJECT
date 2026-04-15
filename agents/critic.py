from config import get_generator_llm
from utils.parser import safe_parse

def critic_agent(state):
    llm = get_generator_llm()

    prompt = f"""
    You are a strict AI research reviewer.

    Evaluate based on:
    1. Factual accuracy
    2. Completeness
    3. Depth of explanation
    4. Clarity
    5. Hallucination risk

    Give strict scoring (be harsh).

    Question: {state['query']}
    Answer: {state['answer']}

    Return JSON:
    {{
        "score": number (0-10),
        "issues": ["specific technical issues"],
        "suggestions": ["how to improve deeply"]
    }}
    """

    response = llm.invoke(prompt)

    parsed = safe_parse(response.content)

    return {
    "critique": parsed,
    "score": parsed["score"],
    "trace": state.get("trace", []) + [
        {
            "answer": state["answer"],
            "score": parsed["score"],
            "issues": parsed["issues"]
        }
    ]
}