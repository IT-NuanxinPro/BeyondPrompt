"""Exercise the single skill across clients and check the exact files that ship."""
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from catalog import CORE, SKILLS, skill_files
from install import CLIENTS, install
from package import build

checks = 0


def check(condition, name):
    global checks
    assert condition, name
    print("OK", name)
    checks += 1


def cli(*args, ok=True):
    r = subprocess.run([sys.executable, str(ROOT / "tools/install.py"), *args],
                       capture_output=True, text=True)
    assert (r.returncode == 0) == ok, (args, r.stderr)
    return r.stdout


def contents(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes()
            for p in folder.rglob("*") if p.is_file()}


def run(base):
    check(list(SKILLS.rglob("SKILL.md")) == [SKILLS / CORE / "SKILL.md"], "single source entry")
    check("--project" in cli("--help"), "installer help shows project installation")
    check([line.split()[0] for line in cli("--list").splitlines()] == [CORE], "list")
    version = (ROOT / "VERSION").read_text().strip()
    release = base / "dist"
    first = build(release)
    check(first == build(release), "reproducible checksums")
    archive = release / f"BeyondPrompt-v{version}.zip"
    check(set(release.iterdir()) == {archive, release / "SHA256SUMS"}, "one release archive")
    check((release / "SHA256SUMS").read_text().split() ==
          [hashlib.sha256(archive.read_bytes()).hexdigest(), archive.name], "checksum matches bytes")
    files = {rel: p.read_bytes() for rel, p in skill_files().items()}
    check("$" + CORE in files["agents/openai.yaml"].decode(), "default prompt")
    check(files["LICENSE"] == (ROOT / "LICENSE").read_bytes(), "license")
    check(all("$" + CORE in (ROOT / page).read_text(encoding="utf-8")
              for page in ["README.md", "README.en.md"]), "bilingual index")
    bundle = {f"{CORE}/{rel}": data for rel, data in files.items()}
    with ZipFile(archive) as z:
        entry = f"{CORE}/SKILL.md"
        check([p for p in z.namelist() if Path(p).name == "SKILL.md"] == [entry], "one ZIP entry point")
        check({p: z.read(p) for p in z.namelist()} == bundle, "ZIP exact contents")
        links = re.findall(r"\]\((references/[^)#]+)", z.read(entry).decode())
        refs = {p for p in z.namelist() if p.startswith(f"{CORE}/references/")}
        check(refs and refs == {f"{CORE}/{link}" for link in links}, "all ZIP references reachable")
    for client, folder in CLIENTS.items():
        project = base / client
        project.mkdir()
        installed = install(project, client)
        check(installed == project / folder / "skills" / CORE and contents(installed) == files,
              f"{client} standalone {CORE}")
    project = base / "cli"
    project.mkdir()
    dest = project / ".agents/skills"
    opts = ["--project", str(project)]
    cli(*opts, "--all", "--dry-run")
    check(not dest.exists(), "preview is read-only")
    for name in ["deep-interview", "prompt-enhancer", "proof-check", "../example"]:
        cli(*opts, "--skill", name, ok=False)
    cli(*opts, "--all", "--skill", CORE, ok=False)
    check(not dest.exists(), "unknown name and conflicting flags refused")
    cli(*opts)
    check(contents(dest) == bundle, "default install matches ZIP")
    cli(*opts, "--skill", CORE, ok=False)
    check(contents(dest) == bundle, "existing install protected")
    project = base / "fresh"
    project.mkdir()
    with patch("install.shutil.copyfile", side_effect=OSError("simulated error")):
        try:
            install(project, "codex")
        except OSError:
            pass
    check(not any((project / ".agents/skills").iterdir()), "failed copy leaves no skill")
    cli("--project", str(project), "--skill", CORE)
    check(contents(project / ".agents/skills") == bundle, "legacy --skill on clean project")
    other = base/"other"
    other.mkdir()
    (other/".agents").symlink_to(project/".agents", target_is_directory=True)
    cli("--project", str(other), "--all", ok=False)
    check(contents(project / ".agents/skills") == bundle, "symlink destination refused")
    check((ROOT / f"release/v{version}.md").is_file(), "release notes exist")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        run(Path(tmp).resolve())
    print("passed",checks)
