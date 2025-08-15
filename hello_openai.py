
from openai import OpenAI
from utils import get_api_key

# Sanity check: ensure the key is available
api_key = get_api_key()
if not api_key:
    raise SystemExit("OPENAI_API_KEY is missing. Set it as an environment variable or in a .env file.")

client = OpenAI(api_key=api_key)

MODEL = "gpt-4o-mini"

resp = client.responses.create(
    model=MODEL,
    input="Write me a 2-line poem about coding in PyCharm."
)

# The Responses API returns a list of outputs; grab the first text item.
# Newer SDKs standardize this structure; printing the whole object can help debug.
try:
    print(resp.output[0].content[0].text)
except Exception:
    print("Full response object for debugging:")
    print(resp)
