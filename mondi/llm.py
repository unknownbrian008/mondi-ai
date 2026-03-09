# Mondi LLM Engine

import requests
from .config import API_URL, MODEL

def ask_llm(prompt):

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    r = requests.post(API_URL, json=payload)

    return r.json()["response"]
