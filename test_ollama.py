
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:7b",
    "messages": [
        {
            "role": "user",
            "content": "Explain what a pandas DataFrame is in two sentences."
        }
    ],
    "stream": False,
}

response = requests.post(
    OLLAMA_URL,
    json=payload,
    timeout=120,
)

response.raise_for_status()

result = response.json()

print("\nModel response:")
print(result["message"]["content"])
