from decouple import config
from functools import lru_cache
from langchain_groq import ChatGroq


@lru_cache
def get_llm():
    return ChatGroq(
        temperature=0,
        api_key=config("GROQ_API_KEY"),
        model=config("GROQ_MODEL", default="llama-3.3-70b-versatile"),
    )
