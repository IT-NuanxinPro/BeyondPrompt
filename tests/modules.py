"""Exercise independent installs and the exact files that ship."""
import hashlib
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from catalog import CATALOG, CORE, SKILLS, files_for
from install import CLIENTS, install_many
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
    check(set(CATALOG) == {p.name for p in SKILLS.iterdir() if p.is_dir()
                            and (p / "SKILL.md").exists()}, "catalog covers every skill")
    check([line.split()[0] for line in cli("--list").splitlines()] == list(CATALOG), "list")
    version = (ROOT / "VERSION").read_text().strip()
    release = base / "dist"
    first = build(release)
    check(first == build(release), "reproducible checksums")
    sums = {line.split()[1]: line.split()[0] for line in first.splitlines()}
    check(len(sums) == len(CATALOG) + 1, "independent archives and bundle")
    bundle = {}
    for name in CATALOG:
        source = files_for(name)
        files = {rel: p.read_bytes() for rel, p in source.items()}
        config = files["agents/openai.yaml"].decode()
        check("$" + name in config, f"{name} prompt")
        check(files["LICENSE"] == (ROOT / "LICENSE").read_bytes(), f"{name} license")
        check(all(("$" + name) in (ROOT / page).read_text(encoding="utf-8")
                  for page in ["README.md", "README.en.md"]), f"{name} bilingual index")
        archive = release / f"{name}-v{version}.zip"
        expected = {name + "/" + rel: data for rel, data in files.items()}
        with ZipFile(archive) as z:
            check({p:z.read(p) for p in z.namelist()} == expected, f"{name} ZIP exact contents")
        bundle.update(expected)
        for client, folder in CLIENTS.items():
            project = base / (name+"-"+client)
            project.mkdir()
            installed, = install_many(project, client, [name])
            check(installed == project / folder / "skills" / name and contents(installed) == files,
                  f"{client} standalone {name}")
    with ZipFile(release / f"BeyondPrompt-v{version}.zip") as z:
        check({p:z.read(p) for p in z.namelist()} == bundle, "bundle = union of single downloads")
    check(all(hashlib.sha256((release / name).read_bytes()).hexdigest() == digest
              for name, digest in sums.items()), "checksums match bytes")
    project = base / "cli"
    project.mkdir()
    dest = project / ".agents/skills"
    opts = ["--project", str(project)]
    cli(*opts, "--all", "--dry-run")
    check(not dest.exists(), "batch preview is read-only")
    cli(*opts, "--skill", "../example", ok=False)
    cli(*opts, "--all", "--skill", CORE, ok=False)
    check(not dest.exists(), "unknown name and conflicting flags refused")
    cli(*opts)
    check([p.name for p in dest.iterdir()] == [CORE], "legacy defaults to core only")
    added = [name for name in CATALOG if name != CORE]
    before = contents(dest)
    install_args = [part for name in added for part in ("--skill",name)]
    cli(*opts, *install_args, "--skill", CORE, ok=False)
    check(contents(dest) == before, "preflight catches last conflict without partial installs")
    cli(*opts, *install_args)
    check(contents(dest) == bundle, "add only new skills to original installation")
    project = base / "fresh"
    project.mkdir()
    with patch("install.shutil.copyfile", side_effect=OSError("simulated error")):
        try:
            install_many(project, "codex", CATALOG)
        except OSError:
            pass
    check(not any((project / ".agents/skills").iterdir()), "failed copy leaves no skill")
    cli("--project", str(project), "--all")
    check(contents(project / ".agents/skills") == bundle, "all on clean project")
    other = base/"other"
    other.mkdir()
    (other/".agents").symlink_to(project/".agents", target_is_directory=True)
    cli("--project", str(other), "--all", ok=False)
    check(contents(project / ".agents/skills") == bundle, "symlink destination refused")
    check((ROOT / f"release/v{version}.md").is_file(), "release notes exist")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        run(Path(tmp))
    print("passed",checks)
