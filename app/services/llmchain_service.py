from app.chains.llm_chain import get_llm_chain

def search_results(query: str):
    chain = get_llm_chain()
    return chain.run({"query": query})
