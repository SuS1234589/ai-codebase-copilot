from app.core.safe_path import PathTraversalError, safe_join
from pathlib import Path

MAX_CHAR = 10_000


def read_file(working_directory, file_path: str):
    try:
        base = Path(working_directory)
        target_file = safe_join(base, file_path)
    except PathTraversalError as e:
        return {"ok": False, "error": str(e)}

    if not target_file.exists():
        return {
            "ok": False,
            "error": "does not exist",
            "file_path": file_path,
        }

    if target_file.is_dir():
        return {
            "ok": False,
            "error": "is a directory",
            "file_path": file_path,
        }

    if not target_file.is_file():
        return {
            "ok": False,
            "error": "not a regular file",
            "file_path": file_path,
        }

    contents = target_file.read_text(encoding="utf-8", errors="replace")
    truncated = False
    if len(contents) > MAX_CHAR:
        truncated = True
        contents = contents[:MAX_CHAR] + f"\n[...truncated...]"

    return {
        "ok": True,
        "file_path": file_path,
        "content": contents,
        "truncated": truncated,
        "num_chars": len(contents),
    }
