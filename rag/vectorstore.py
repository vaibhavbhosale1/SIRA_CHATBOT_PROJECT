from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import FakeEmbeddings

def create_vectorstore(docs):
    embeddings = FakeEmbeddings(size=384)
    vectordb = FAISS.from_documents(docs, embeddings)
    return vectordb