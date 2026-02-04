from pathlib import Path

# project_root/backend/app/core/config.py -> parents[3] = project_root
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# All sandboxes live here
WORKSPACES_DIR = PROJECT_ROOT / "backend" / "workspaces"
WORKSPACES_DIR.mkdir(parents=True, exist_ok=True)

