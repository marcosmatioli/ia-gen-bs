from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests
import json

from rag.query_expansion import expand_query_with_llm
from rag.retriever import retrieve_context
from rag.classifier import classify_question
from rag.prompt_builder import build_rag_prompt, build_general_prompt

app = FastAPI(
    title="Chat IA Bradesco Seguros",
    description="LLM local com FastAPI + Ollama + RAG",
    version="1.2.0",
)

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "bradesco-seguros"


class ChatRequest(BaseModel):
    message: str


def stream_ollama_response(prompt: str):
    yield "[digitando]\n"

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": True,
        "options": {
            "temperature": 0.2,
            "stop": ["\n\nPERGUNTA:", "\n\nCONTEXTO:"]
        }
    }

    with requests.post(
        OLLAMA_URL,
        json=payload,
        stream=True,
        timeout=300
    ) as response:
        for line in response.iter_lines():
            if line:
                try:
                    data = json.loads(line.decode("utf-8"))
                    if "response" in data:
                        yield data["response"]
                except:
                    continue


@app.post("/chat")
def chat_endpoint(chat: ChatRequest):
    # 1. Expande a pergunta
    expanded_question = expand_query_with_llm(chat.message)

    # 2. Classifica o tipo de pergunta
    question_type = classify_question(expanded_question)

    # 3. Decide o fluxo baseado no tipo
    if question_type == "specific":
        context = retrieve_context(expanded_question)

        if context.strip():
            prompt = build_rag_prompt(expanded_question, context)
        else:
            prompt = build_general_prompt(expanded_question)
    else:
        prompt = build_general_prompt(expanded_question)

    # 4. Stream da resposta
    return StreamingResponse(
        stream_ollama_response(prompt),
        media_type="text/event-stream"
    )


# Frontend
app.mount("/static", StaticFiles(directory="../frontend"), name="static")

@app.get("/")
def index():
    return FileResponse("../frontend/index.html")

@app.get("/favicon.ico")
def favicon():
    return FileResponse("../img/favicon.ico")
