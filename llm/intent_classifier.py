import requests
from config import OLLAMA_URL, MODEL_NAME

def get_intent(text):
    prompt = f"""
Classify the user intent strictly into ONE of these labels:
create_file, write_code, summarize, chat

Text: "{text}"

Return ONLY the label.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()["response"].strip().lower()

    return result