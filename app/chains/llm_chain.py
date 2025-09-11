from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from app.config import OPENAI_API_KEY

def get_llm_chain():
    """Factory for Langchain"""

     # 1. Define LLM
    llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, model="gpt-3.5-turbo")
    
    # 2. Define PromptTemplate
    prompt = PromptTemplate(
        input_variables=["query"],
        template="Give me a short summary about {query} in 3 sentences."
    )

    # 3. Build chain
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain
