"""Install a selection of BeyondPrompt skills without executing or overwriting them."""
import argparse
from pathlib import Path
import shutil
import sys

from catalog import CATALOG, CORE, files_for

CLIENTS = {"codex": ".agents", "claude": ".claude", "gemini": ".gemini", "copilot": ".github"}


def install_many(root, client, names, dry=False):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a project directory")
    base = root / CLIENTS[client] / "skills"
    if base.parent.is_symlink() or base.is_symlink():
        raise ValueError(f"Refusing a symbolic link in {base}")
    plan = {}
    for name in dict.fromkeys(names):
        files = files_for(name)
        dest = base / name
        if dest.is_symlink() or dest.exists():
            raise FileExistsError(f"Already exists. Review before updating: {dest}")
        plan[dest] = files
    if not plan:
        raise ValueError("Choose at least one skill")
    if dry:
        return list(plan)
    created = []
    try:
        for dest, files in plan.items():
            dest.mkdir(parents=True, exist_ok=False)
            created.append(dest)
            for rel, source in files.items():
                target = dest / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
                if source.read_bytes() != target.read_bytes():
                    raise OSError(f"Verification failed for {target}")
    except BaseException:
        for dest in reversed(created):
            shutil.rmtree(dest)
        raise
    return list(plan)


def install(root, client, dry=False):
    """Keep the original single-skill API."""
    return install_many(root, client, [CORE], dry)[0]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--client", choices=CLIENTS, default="codex")
    loc = p.add_mutually_exclusive_group(required=True)
    loc.add_argument("--project", type=Path)
    loc.add_argument("--user", action="store_true", help="Personal scope for Codex, Claude or Gemini")
    loc.add_argument("--list", action="store_true", help="Show the skill catalog and exit")
    sel = p.add_mutually_exclusive_group()
    sel.add_argument("--skill", choices=CATALOG, action="append", help="Repeat for more skills")
    sel.add_argument("--all", action="store_true", help="Install the entire catalog")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()
    if args.list:
        for name, meta in CATALOG.items():
            print(f"{name:20} {meta['zh']} / {meta['en']}")
        return
    if args.user and args.client == "copilot":
        p.error("Use --project for Copilot")
    names = list(CATALOG) if args.all else args.skill or [CORE]
    try:
        paths = install_many(Path.home() if args.user else args.project, args.client, names, args.dry_run)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
    for path in paths:
        print("Would install:" if args.dry_run else "Installed and verified:", path)


if __name__ == "__main__":
    main()
