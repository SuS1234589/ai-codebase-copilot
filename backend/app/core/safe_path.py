from pathlib import Path

class PathTraversalError(Exception):
    pass

def safe_join(base_dir: Path, user_path: str) -> Path:
    """
    Resolve user_path inside base_dir and ensure it stays inside base_dir.
    """
    base_dir = base_dir.resolve()
    candidate = (base_dir / user_path).resolve()

    # Python 3.9+ has Path.is_relative_to; if you're on 3.14 you're good
    if not candidate.is_relative_to(base_dir):
        raise PathTraversalError(f"Path escapes workspace: {user_path}")

    return candidate

