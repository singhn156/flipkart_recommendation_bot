import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    astra_db_api_endpoint = os.getenv("astra_db_api_endpoint")  
    astra_db_application_token = os.getenv("astra_db_application_token")    
    astra_db_keyspace = os.getenv("astra_db_keyspace")    
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    embeding_model_name = "BAAI/bge-base-en-v1.5"
    rag_model = "llama-3.1-8b-instant"
    huggingface_api_key = os.getenv("huggingface_api_key")