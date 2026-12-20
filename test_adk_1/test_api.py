import os
import sys
import requests

from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    sys.exit(
        "GROQ_API_KEY is not set. "
        "Export it first:  export GROQ_API_KEY=your_key"
    )

url = "https://api.groq.com/openai/v1/models"

try:
    response = requests.get(
        url,
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=15,
    )
    response.raise_for_status()
except requests.HTTPError as e:
    sys.exit(f"HTTP error {e.response.status_code}: {e.response.text}")
except requests.RequestException as e:
    sys.exit(f"Request failed: {e}")

try:
    payload = response.json()
    models = payload.get("data")
    if not isinstance(models, list):
        sys.exit(f"Unexpected response shape: {payload}")
except ValueError as e:
    sys.exit(f"Response was not JSON: {e}; body={response.text[:300]}")

gpt_oss = [m["id"] for m in models if "gpt-oss" in m.get("id", "")]

if not gpt_oss:
    print("No gpt-oss models found. All available model IDs:")
    for m in sorted(m.get("id", "?") for m in models):
        print(" -", m)
    sys.exit(1)

print("Matching gpt-oss models:")
for model_id in gpt_oss:
    print(" -", model_id)


from litellm import completion

response = completion(
    model="groq/openai/gpt-oss-120b",
    api_key=os.environ["GROQ_API_KEY"],
    api_base="https://api.groq.com/openai/v1",
    messages=[{"role": "user", "content": "Reply with Hello"}],
)

print(response.choices[0].message.content)