from app.chains.sequential_chain import get_sequential_chain

def search_results(query: str):
    chain = get_sequential_chain()
    return chain.invoke({"query": query})
