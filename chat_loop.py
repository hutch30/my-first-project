
import sys
from openai import OpenAI
from utils import get_api_key

api_key = get_api_key()
if not api_key:
    raise SystemExit("OPENAI_API_KEY is missing. Set it as an environment variable or in a .env file.")

client = OpenAI(api_key=api_key)

MODEL = "gpt-4o-mini"

print("Mini Chat (type 'exit' to quit)")
while True:
    try:
        user_in = input("> ").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nBye!")
        break

    if user_in.lower() in {"exit", "quit"}:
        print("Bye!")
        break

    if not user_in:
        continue

    try:
        resp = client.responses.create(model=MODEL, input=user_in)
        print(resp.output[0].content[0].text)
    except Exception as e:
        print("Error:", e, file=sys.stderr)
