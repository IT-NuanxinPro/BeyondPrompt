"""One inventory for installers, release archives and client checks."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
CORE = "spec-helper"
BASE_FILES = ("LICENSE", "SKILL.md", "agents/openai.yaml")
CATALOG = json.loads((SKILLS / "catalog.json").read_text(encoding="utf-8"))
if CORE not in CATALOG or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key)
                              or len(key) > 64 for key in CATALOG):
    raise ValueError("Invalid skill catalog")

def files_for(name):
    """Validate the entire allowlist before reading or copying any of its files."""
    if name not in CATALOG:
        raise ValueError(f"Unknown skill: {name}")
    folder = SKILLS / name
    if SKILLS.is_symlink() or folder.is_symlink():
        raise ValueError(f"Refusing symlink: {folder}")
    names = (*BASE_FILES, *CATALOG[name].get("extra", []))
    files = {}
    for rel in names:
        parts = rel.split("/")
        if not all(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", part) for part in parts):
            raise ValueError(f"Invalid catalog path: {rel}")
        if rel in files:
            raise ValueError(f"Duplicate catalog entry: {rel}")
        path = folder
        for part in parts:
            path = path / part
            if path.is_symlink():
                raise ValueError(f"Refusing symlink: {path}")
        if not path.is_file():
            raise ValueError(f"Missing skill file: {path}")
        files[rel] = path
    front = files["SKILL.md"].read_text(encoding="utf-8").split("---\n", 2)
    if (len(front) != 3 or front[0] or f"name: {name}" not in front[1].splitlines()
            or not re.search(r"(?m)^description: +\S", front[1]) or not front[2].strip()):
        raise ValueError(f"Invalid SKILL.md for {name}")
    return files
