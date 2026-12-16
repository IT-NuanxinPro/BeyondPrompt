"""Install or maintain BeyondPrompt skills. Normal installs never overwrite files."""
import argparse
from pathlib import Path
import shutil
import sys

from catalog import CATALOG, CORE, files_for

CLIENTS = {"codex": ".agents", "claude": ".claude", "gemini": ".gemini", "copilot": ".github"}


def destination(root, client):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a project directory")
    base = root / "skills" if client == "codex-home" else root / CLIENTS[client] / "skills"
    if base.parent.is_symlink() or base.is_symlink():
        raise ValueError(f"Refusing a symbolic link in {base}")
    return base


def copy_files(dest, files):
    for rel, source in files.items():
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        if source.read_bytes() != target.read_bytes():
            raise OSError(f"Verification failed for {target}")


def install_many(root, client, names, dry=False):
    base = destination(root, client)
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
            copy_files(dest, files)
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
    loc.add_argument("--codex-home", type=Path, help="Explicit Codex home containing skills/, e.g. ~/.codex")
    loc.add_argument("--list", action="store_true", help="Show the skill catalog and exit")
    sel = p.add_mutually_exclusive_group()
    sel.add_argument("--skill", choices=CATALOG, action="append", help="Repeat for more skills")
    sel.add_argument("--all", action="store_true", help="Install the entire catalog")
    action = p.add_mutually_exclusive_group()
    action.add_argument("--doctor", action="store_true", help="Inspect the selected installation scope")
    action.add_argument("--upgrade", action="store_true", help="Back up and upgrade a known release")
    action.add_argument("--rollback", action="store_true", help="Restore the backup for this version")
    p.add_argument("--dry-run", action="store_true", help="Preview without changing the target")
    args = p.parse_args()
    if args.list and (args.doctor or args.upgrade or args.rollback or args.all or args.skill):
        p.error("--list takes no action or skill selector")
    if args.doctor and (args.all or args.skill):
        p.error("--doctor checks the entire selected scope")
    if (args.upgrade or args.rollback) and (args.all or len(args.skill or []) > 1):
        p.error("Upgrade or roll back one skill at a time")
    if args.list:
        for name, meta in CATALOG.items():
            print(f"{name:20} {meta['zh']} / {meta['en']}")
        return
    if args.codex_home:
        if args.client != "codex":
            p.error("--codex-home only applies to Codex")
        args.client = "codex-home"
    if args.user and args.client == "copilot":
        p.error("Use --project for Copilot")
    names = list(CATALOG) if args.all else args.skill or [CORE]
    try:
        root = Path.home() if args.user else (args.codex_home or args.project)
        if args.doctor or args.upgrade or args.rollback:
            from maintenance import diagnose, switch
            base = destination(root, args.client)
            if args.doctor:
                return diagnose(base)
            return switch(base, names[0], args.rollback, args.dry_run, copy_files)
        paths = install_many(root, args.client, names, args.dry_run)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
    for path in paths:
        print("Would install:" if args.dry_run else "Installed and verified:", path)


if __name__ == "__main__":
    main()
