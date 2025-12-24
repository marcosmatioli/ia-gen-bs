from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests
import json

app = FastAPI(
    title="Chat IA Bradesco Seguros",
    description="LLM local com FastAPI + Ollama",
    version="1.0.0",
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
        "stream": True
    }

    with requests.post(OLLAMA_URL, json=payload, stream=True) as response:
        for line in response.iter_lines():
            if line:
                data = json.loads(line.decode("utf-8"))
                if "response" in data:
                    yield data["response"]


@app.post("/chat")
def chat_endpoint(chat: ChatRequest):
    return StreamingResponse(
        stream_ollama_response(chat.message),
        media_type="text/event-stream"
    )


# Frontend
app.mount("/static", StaticFiles(directory="../frontend"), name="static")


@app.get("/")
def index():
    return FileResponse("../frontend/index.html")