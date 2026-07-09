import os

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

# to load the environment variables into our project.
load_dotenv()

information = """
    Explain me what is Langchain and LangGraph, how do they diffre and what are there usecases.
"""

AI_prompt = """
    Given that you are expert in Ai and MachineLearning, 
    I am currently learning about AI/ML,
    I want you to explain me {information}
    and help me build an Best Knowledge Base for it.
"""

prompt = PromptTemplate(
    input_variables=["information"],
    template = AI_prompt
)

llm = ChatOllama(model="")

chain = prompt | llm
response = chain.invoke({"information": information})


print(response.content)

