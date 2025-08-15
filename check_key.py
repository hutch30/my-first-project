
import os
from dotenv import load_dotenv

# Load .env if present
load_dotenv()

key = os.getenv("OPENAI_API_KEY")

if key:
    print("✅ OPENAI_API_KEY is set in PyCharm.")
else:
    print("❌ OPENAI_API_KEY is NOT visible to PyCharm.")
    print("Tips:")
    print(" - If you used Windows setx, restart PyCharm (and open a NEW PowerShell).")
    print(" - Or create a .env file (from .env.example) and reload the run.")
