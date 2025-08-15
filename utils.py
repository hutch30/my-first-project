
import os
from dotenv import load_dotenv

# Load .env if present (safe to call multiple times)
load_dotenv()

def get_api_key():
    return os.getenv("OPENAI_API_KEY")
