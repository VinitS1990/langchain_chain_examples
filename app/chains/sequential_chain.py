from langchain.chains import LLMChain, SequentialChain
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from app.config import OPENAI_API_KEY

def get_sequential_chain():
    """Factory for Sequentialchain"""

     # 1. Define LLM
    llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, model="gpt-3.5-turbo")
    
    # 2. Define PromptTemplate for step 1
    prompt = PromptTemplate(
        input_variables=["query"],
        template="Suggest me blog title for topic: {query}"
    )

    # 3. Build chain for step 1
    search_title_chain = LLMChain(llm=llm, prompt=prompt, output_key="blog_title")

    # 4. Define PromptTemplate for step 2
    prompt = PromptTemplate(
        input_variables=["blog_title"],
        template="Write 10 simple sentences as blog summary for topic:{blog_title}"
    )

    # 5. Build chain for step 2
    search_summary_chain = LLMChain(llm=llm, prompt=prompt, output_key="blog_summary")

    # 6. final sequential chain
    chain = SequentialChain(
        chains=[search_title_chain, search_summary_chain],
        input_variables=["query"],
        output_variables=["blog_title","blog_summary"],
        verbose=True
    )

    return chain
