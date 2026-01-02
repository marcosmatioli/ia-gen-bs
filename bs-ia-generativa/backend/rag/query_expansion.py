import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "bradesco-seguros"


def expand_query_with_llm(question: str) -> str:
    prompt = f"""
Reescreva a pergunta abaixo de forma clara e objetiva,
mantendo o significado original, para busca em documentos.
Retorne APENAS a pergunta reescrita, sem explicações.

Pergunta: {question}
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.0
        }
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=60
    )

    data = response.json()
    return data.get("response", question).strip()