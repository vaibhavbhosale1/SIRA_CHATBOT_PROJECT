from config import get_generator_llm
from rag.vectorstore import create_vectorstore
from rag.loader import load_docs
from rag.splitter import split_docs

# ⚠️ load once globally (IMPORTANT)
docs = load_docs("mypdf.pdf")   # change path
chunks = split_docs(docs)
vectordb = create_vectorstore(chunks)
retriever = vectordb.as_retriever(search_kwargs={"k": 3})


def generator_agent(state):
    llm = get_generator_llm()

    query = state["query"]

    docs = retriever.invoke(query)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer the question using context:

    Context:
    {context}

    Question:
    {query}
    """

    response = llm.invoke(prompt)

    return {
        "context": context,
        "answer": response.content
    }