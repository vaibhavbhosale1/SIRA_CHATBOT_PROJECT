def get_rectriever(vectordb):
    return vectordb.as_retriever(search_kwargs ={'k':3})