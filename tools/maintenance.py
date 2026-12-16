"""Identify known releases and switch one skill at a time, outside the discovery path."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

from catalog import CATALOG, CORE, ROOT, files_for

# Unmodified published directories, keyed by the digest of their sorted file names and bytes.
PREVIOUS = {CORE: {
    "1ca18282f64774106666fbc8fc5b1227892aa6af9944db39a53ced8915dfdfdb": "5.0/5.1",
    "291f4756fd437d83836034dd949d93098b63c94f0e6f88944d00deaf6109e0f4": "6.0.0",
}}
RETIRED = ("deep-interview", "prompt-enhancer", "proof-check")


def digest(files):
    h = hashlib.sha256()
    for rel, path in sorted(files.items()):
        h.update(rel.encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()


def fingerprint(folder):
    files = {}
    def visit(path):
        if path.is_symlink():
            raise ValueError(f"Refusing symlink: {path}")
        if path.is_file():
            files[path.relative_to(folder).as_posix()] = path
        elif path.is_dir():
            for child in path.iterdir():
                visit(child)
        else:
            raise ValueError(f"Unexpected file: {path}")
    visit(folder)
    return digest(files)


def diagnose(base):
    for name in CATALOG:
        dest = base / name
        if dest.is_symlink() or (dest.exists() and not dest.is_dir()):
            status = "unsafe destination"
        elif not dest.exists():
            status = "missing"
        else:
            value = fingerprint(dest)
            status = ("current" if value == digest(files_for(name))
                      else PREVIOUS.get(name, {}).get(value, "custom or unknown"))
        print(name, status, dest)
    for name in RETIRED:
        if name not in CATALOG and ((base/name).exists() or (base/name).is_symlink()):
            print(name, "legacy name, review manually", base/name)


def switch(base, name, rollback, dry, copy_files):
    sources = files_for(name)
    current = digest(sources)
    dest = base / name
    version = (ROOT / "VERSION").read_text(encoding="ascii").strip()
    if not (version.count(".") == 2 and all(x.isdigit() for x in version.split("."))):
        raise ValueError("Invalid release version")
    store = base.parent / "beyondprompt-backups"
    backup = store / f"{name}-before-{version}"
    if store.is_symlink() or backup.is_symlink():
        raise ValueError("Refusing symlink in backup path")
    if not dest.is_dir():
        raise ValueError(f"Install first: {dest}")
    actual = fingerprint(dest)
    known = PREVIOUS.get(name, {})
    if rollback:
        if actual != current or not backup.is_dir() or fingerprint(backup) not in known:
            raise ValueError("Rollback needs an unchanged current install and a known backup")
        print("Restore", backup, "->", dest)
    else:
        if actual == current:
            print("Already current:", dest)
            return
        if actual not in known or backup.exists():
            raise ValueError("Unrecognized files or existing backup. Review manually before upgrading.")
        print("Upgrade", dest, "from", known[actual], "to", version, "| backup:", backup)
    if dry:
        return
    store.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=store) as tmp:
        staged = Path(tmp) / name
        if not rollback:
            staged.mkdir()
            copy_files(staged, sources)
            if fingerprint(staged) != current:
                raise ValueError("Staged files changed")
        displaced, replacement = (staged, backup) if rollback else (backup, staged)
        if fingerprint(dest) != actual or displaced.exists() or displaced.is_symlink():
            raise ValueError("Destination changed during operation")
        dest.rename(displaced)
        try:
            replacement.rename(dest)
        except BaseException:
            displaced.rename(dest)
            raise
    print("Restored:" if rollback else "Upgraded:", dest)
