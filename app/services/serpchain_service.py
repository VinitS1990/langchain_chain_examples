from app.chains.serp_chain import get_serp_chain

def search_results(query: str):
    chain, search = get_serp_chain()

    # 1. Get SerpAPI search result
    search_result = search.run(query)
    print(f"Serp search results are:{search_result}")
    # 2. Run LLM chain on search result
    answer = chain.run({"query": search_result})
    return answer
