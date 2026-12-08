import os
from dotenv import load_dotenv
 
load_dotenv()
 
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "openai/gpt-oss-20b")
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
