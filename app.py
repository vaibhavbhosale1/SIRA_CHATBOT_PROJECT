from langgraph.graph import StateGraph
from typing import TypedDict, List

from config import get_generator_llm

llm = get_generator_llm()

from agents.generator import generator_agent
from agents.critic import critic_agent
from agents.refiner import refiner_agent


from rag.loader import load_docs
from rag.splitter import split_docs
from rag.vectorstore import create_vectorstore
from rag.retriever import get_rectriever

def update_memory(state):
    history = state.get("history", [])

    new_entry = f"Q: {state['query']}\nA: {state['answer']}"

    history.append(new_entry)

    return {
        "history": history
    }

class GraphState(TypedDict):
    query: str
    context: str
    answer: str
    critique: dict
    score: int
    iterations: int
    history: List[str]   

def decide(state):
    if state["score"] < 8:
        return "refine"
    return "end"

def build_graph():
    graph = StateGraph(GraphState)

    graph.add_node('generate', generator_agent)
    graph.add_node('critic', critic_agent)
    graph.add_node('refine',refiner_agent)
    graph.add_node("memory", update_memory)

    graph.set_entry_point('generate')

    graph.add_edge('generate','critic')
    graph.add_conditional_edges(
        'critic',
        decide,
        {
            'refine':'refine',
            'end':'__end__'
        }
    )
    
    graph.add_edge("refine", "memory")
    graph.add_edge("memory", "__end__")
    return graph.compile()

if __name__== '__main__':

    #load rag
    docs = load_docs('mypdf.pdf')
    split_docs = split_docs(docs)
    vectordb = create_vectorstore(split_docs)
    rectriver = get_rectriever(vectordb)

    # llm
    llm = get_generator_llm()
    
    app = build_graph()

    query = input('Enter your question:')

    result = app.invoke({
        'query':query,
        'llm':llm,
        'retriever':rectriver,
        "history": [],
        "iterations": 0 
    })


print("\n" + "="*50)
print("FINAL ANSWER:\n")
print(result["answer"])

print("\n" + "="*50)
print("REASONING TRACE:\n")

for i, step in enumerate(result.get("trace", []), 1):
    print(f"\nStep {i}:")
    print("Score:", step["score"])
    print("Issues:", step["issues"])
    print("-"*30)   