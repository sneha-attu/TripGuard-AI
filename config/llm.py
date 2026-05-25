from crewai import LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model=os.getenv("MODEL"),
    api_key=os.getenv("GROQ_API_KEY")
)