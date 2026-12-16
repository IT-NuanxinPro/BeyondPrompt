"""Install one local skill without executing it, replacing files or changing agent settings."""
import argparse
import hashlib
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parents[1] / "skills" / "spec-helper"
CLIENTS = {"codex": ".agents", "claude": ".claude", "gemini": ".gemini", "copilot": ".github"}

def install(root, client, dry=False):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a project directory")
    if any(q.is_symlink() for q in SOURCE.rglob("*")) or SOURCE.is_symlink():
        raise ValueError("Source contains a symbolic link")
    if "name: spec-helper\n" not in (SOURCE / "SKILL.md").read_text(encoding="utf-8"):
        raise ValueError("Invalid SKILL.md")
    dest = root / CLIENTS[client] / "skills" / "spec-helper"
    for part in (dest.parent.parent, dest.parent, dest):
        if part.is_symlink():
            raise ValueError(f"Refusing a symbolic link at {part}")
    if dest.exists():
        raise FileExistsError(f"Already exists. Review before updating: {dest}")
    if dry:
        return dest
    dest.mkdir(parents=True, exist_ok=False)
    try:
        for file in SOURCE.rglob("*"):
            if not file.is_file() or "__pycache__" in file.parts or file.suffix == ".pyc":
                continue
            target = dest / file.relative_to(SOURCE)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(file, target)
            if hashlib.sha256(file.read_bytes()).digest() != hashlib.sha256(target.read_bytes()).digest():
                raise OSError(f"Verification failed for {target}")
    except BaseException:
        shutil.rmtree(dest)
        raise
    return dest

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--client", choices=CLIENTS, default="codex")
    loc = p.add_mutually_exclusive_group(required=True)
    loc.add_argument("--project", type=Path)
    loc.add_argument("--user", action="store_true", help="Personal scope for Codex, Claude or Gemini")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    if args.user and args.client == "copilot":
        p.error("Use --project for Copilot")
    try:
        path = install(Path.home() if args.user else args.project, args.client, args.dry_run)
        print("Would install:" if args.dry_run else "Installed and verified:", path)
    except (OSError,ValueError) as exc:
        sys.exit(str(exc))
