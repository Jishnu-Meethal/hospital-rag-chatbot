from langchain_groq import ChatGroq
import os

def load_llm():
    return ChatGroq(
        groq_api_key="YOUR_GROQ_API_KEY",
        model_name="llama3-8b-8192"
    )
