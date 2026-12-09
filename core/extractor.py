#Actionableitems, Question , decision

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
import os

def get_llm():
    return ChatOllama(model="qwen3:4b-instruct-2507-q4_K_M", temperature=0.2)

def chain_buid(system_promt : str):
    llm = get_llm()

    return (
        RunnablePassthrough() | RunnableLambda(lambda x : {"text"}) | ChatPromptTemplate.from_messages([
            ("system", system_promt),
            ("human", "{text}"),
        ]) | llm | StrOutputParser()
    )

def extract_action_item(trancript: str) -> str:
    pass

