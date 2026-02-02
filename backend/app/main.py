from dotenv import load_dotenv, find_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from app.llm.client import generate_text

load_dotenv(find_dotenv())
app = FastAPI(title="Codebase Copilor API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


class ChatRequest(BaseModel):
    prompt: str


@app.post("/chat")
def chat(req: ChatRequest):
    text = generate_text(req.prompt)
    return {"response": text}
