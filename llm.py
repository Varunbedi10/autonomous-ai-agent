# llm.py

import requests


class LLM:
    def __init__(self, model_name: str = "llama3"):
        self.model = model_name
        self.url = "http://localhost:11434/api/generate"

    def generate(self, prompt: str, temperature: float = 0.0, max_tokens: int = 128) -> str:
        payload = {
            "model": self.model,
            "prompt": prompt,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            },
            "stream": False
        }

        response = requests.post(self.url, json=payload)
        response.raise_for_status()

        return response.json()["response"].strip()
