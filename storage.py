"""Load and save JSON files."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)

FILES = {
    "users": DATA_DIR / "users.json",
    "projects": DATA_DIR / "projects.json",
    "tasks": DATA_DIR / "tasks.json",
}


def load(name):
    try:
        with open(FILES[name], "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save(name, items):
    with open(FILES[name], "w") as f:
        json.dump(items, f, indent=2)
