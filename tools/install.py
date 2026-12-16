"""Install BeyondPrompt's spec-helper without executing it or replacing existing files."""
import argparse
from pathlib import Path
import shutil
import sys

from catalog import CATALOG, CORE, skill_files

CLIENTS = {"codex": ".agents", "claude": ".claude", "gemini": ".gemini", "copilot": ".github"}


def install(root, client, dry=False):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a project directory")
    base = root / CLIENTS[client] / "skills"
    if base.parent.is_symlink() or base.is_symlink():
        raise ValueError(f"Refusing a symbolic link in {base}")
    dest = base / CORE
    if dest.is_symlink() or dest.exists():
        raise FileExistsError(f"Already exists. Review before updating: {dest}")
    files = skill_files()
    if dry:
        return dest
    dest.mkdir(parents=True, exist_ok=False)
    try:
        for rel, source in files.items():
            target = dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)
            if source.read_bytes() != target.read_bytes():
                raise OSError(f"Verification failed for {target}")
    except BaseException:
        shutil.rmtree(dest)
        raise
    return dest


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--client", choices=CLIENTS, default="codex")
    loc = p.add_mutually_exclusive_group(required=True)
    loc.add_argument("--project", type=Path, help="Install in an existing project directory")
    loc.add_argument("--user", action="store_true", help="Personal scope for Codex, Claude or Gemini")
    loc.add_argument("--list", action="store_true", help="Show the skill catalog and exit")
    sel = p.add_mutually_exclusive_group()
    # Accept existing v5 installation commands that select the core.
    sel.add_argument("--skill", choices=[CORE], help="Select spec-helper (default)")
    sel.add_argument("--all", action="store_true", help="Legacy alias for the default install")
    p.add_argument("--dry-run", action="store_true", help="Show the destination without writing files")
    args = p.parse_args()
    if args.list:
        meta = CATALOG[CORE]
        print(f"{CORE:20} {meta['zh']} / {meta['en']}")
        return
    if args.user and args.client == "copilot":
        p.error("Use --project for Copilot")
    try:
        path = install(Path.home() if args.user else args.project, args.client, args.dry_run)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
    print("Would install:" if args.dry_run else "Installed and verified:", path)


if __name__ == "__main__":
    main()
