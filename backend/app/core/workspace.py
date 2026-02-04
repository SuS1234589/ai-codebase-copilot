from __future__ import annotations
from pathlib import Path
import uuid

from app.core.config import WORKSPACES_DIR

def create_workspace(session_id: str | None = None) -> tuple[str, Path]:
    """
    Create (or reuse) a per-session workspace directory under WORKSPACES_DIR.
    Returns (session_id, workspace_path).
    """
    sid = session_id or uuid.uuid4().hex
    ws = WORKSPACES_DIR / sid
    ws.mkdir(parents=True, exist_ok=True)
    return sid, ws

