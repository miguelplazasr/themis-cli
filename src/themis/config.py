import json
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "themis"
CONFIG_FILE = CONFIG_DIR / "config.json"

DEFAULT_WORKSPACE = Path.home() / "themis-workspace"


def load_config() -> dict:
    if not CONFIG_FILE.exists():
        return {}
    return json.loads(CONFIG_FILE.read_text())


def save_config(data: dict):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_FILE.write_text(json.dumps(data, indent=2))


def get_workspace() -> Path:
    config = load_config()
    return Path(config.get("workspace", DEFAULT_WORKSPACE))


BASE_DIR = get_workspace()
INBOX_DIR = BASE_DIR / "inbox"
PROJECTS_DIR = BASE_DIR / "projects"

STACKS = ["python", "angular", "nextjs", "node"]