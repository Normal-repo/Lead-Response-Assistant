from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

def get_model():
    llm = ChatGroq(
    model="llama-3.3-70b-versatile",  
    temperature=0
   )
    
    return llm