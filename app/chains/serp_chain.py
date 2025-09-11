from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_community.utilities import SerpAPIWrapper
from app.config import OPENAI_API_KEY, SERPAPI_API_KEY

def get_serp_chain():
    """Factory for Langchain"""

     # 1. Define LLM
    llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, model="gpt-3.5-turbo")

    # 2. SerpAPI wrapper
    search = SerpAPIWrapper(serpapi_api_key=SERPAPI_API_KEY)
    
    # 3. Define PromptTemplate
    prompt = PromptTemplate(
        input_variables=["query"],
        template="Answer the question using Google search: {query}"
    )

    # 4. Build chain
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain, search
