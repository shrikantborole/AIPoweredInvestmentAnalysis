import os
from dotenv import load_dotenv

# Load variables from a local .env file if present
load_dotenv()

class Config:
    # ---------------- Generation (Groq) ----------------
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL: str = os.getenv("GROQ_MODEL", "rag-pipeline-index")
    MAX_TOKEN: str = "800"
