from dotenv import load_dotenv, find_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from app.llm.client import generate_text
from pathlib import Path
from app.core.workspace import create_workspace
from app.tools.read_file import read_file


ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT/".env")

from app.core.workspace import create_workspace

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

class WorkspaceRequest(BaseModel):
    session_id : str|None = None

@app.post("/workspace")
def workspace(req: WorkspaceRequest):
    sid, ws = create_workspace(req.session_id)
    return {"session_id": sid, "workspace_path": str(ws)}

class ReadToolReq(BaseModel):
    session_id: str
    file_path: str

@app.post("/tools/read")
def toosl_read(req: ReadToolReq):
    _, ws = create_workspace(req.session_id)
    return read_file(str(ws), req.file_path)
