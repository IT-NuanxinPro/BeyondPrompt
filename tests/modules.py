"""Check the shipped inventory and a second, temporary skill without shipping fixtures."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from catalog import CATALOG, CORE, SKILLS, files_for, skill_files
from install import CLIENTS, install, install_many, copy_files
from maintenance import PREVIOUS, fingerprint, switch
from package import build

checks = 0


def check(condition, name):
    global checks
    assert condition, name
    print("OK", name)
    checks += 1


def cli(*args, ok=True, repo=ROOT, tool="install"):
    r = subprocess.run([sys.executable, str(repo / f"tools/{tool}.py"), *args],
                       capture_output=True, encoding="utf-8")
    assert (r.returncode == 0) == ok, (args, r.stderr)
    return r.stdout


def contents(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes()
            for p in folder.rglob("*") if p.is_file()}


def archives(out, expected):
    version = (ROOT / "VERSION").read_text().strip()
    labels = ["BeyondPrompt"] + (list(expected) if len(expected) > 1 else [])
    names = {f"{label}-v{version}.zip": label for label in labels}
    check({p.name for p in out.iterdir()} == set(names) | {"SHA256SUMS"}, "exact release files")
    sums = {name: sha for sha, name in
            (line.split() for line in (out/"SHA256SUMS").read_text().splitlines())}
    check(set(names) == set(sums), "checksum coverage")
    for file, label in names.items():
        path = out/file
        check(sums[file] == hashlib.sha256(path.read_bytes()).hexdigest(), "checksum " + label)
        entries = {f"{k}/{rel}": data for k, files in expected.items()
                   if label in (k, "BeyondPrompt") for rel, data in files.items()}
        with ZipFile(path) as z:
            check(len(z.namelist()) == len(entries) and
                  {p: z.read(p) for p in z.namelist()} == entries, "ZIP contents " + label)


def release(base):
    check(set(SKILLS.rglob("SKILL.md")) == {SKILLS/k/"SKILL.md" for k in CATALOG}, "inventory")
    check("--project" in cli("--help"), "installer help")
    check([line.split()[0] for line in cli("--list").splitlines()] == list(CATALOG), "list")
    version = (ROOT/"VERSION").read_text().strip()
    check((ROOT/f"release/v{version}.md").is_file(), "release notes")
    check(all(f"/tree/v{version}/skills/{CORE}" in (ROOT/page).read_text(encoding="utf-8")
              for page in ["README.md","README.en.md"]), "pinned bilingual instructions")
    files = {}
    for key in CATALOG:
        files[key] = data = {rel: p.read_bytes() for rel,p in files_for(key).items()}
        check("$" + key in data["agents/openai.yaml"].decode(), "default prompt " + key)
        check(data["LICENSE"] == (ROOT/"LICENSE").read_bytes(), "license " + key)
        links = re.findall(r"\]\((references/[^)#]+)", data["SKILL.md"].decode())
        check(set(links) == {p for p in data if p.startswith("references/") and p.endswith(".md")},
              "references " + key)
        for client, folder in CLIENTS.items():
            project = base/client/key
            project.mkdir(parents=True)
            installed, = install_many(project, client, [key])
            check(installed == project/folder/"skills"/key and contents(installed) == data,
                  f"{client} standalone {key}")
    check(files_for(CORE) == skill_files(), "v6.0 API compatibility")
    out = base/"dist"
    first = build(out)
    check(first == build(out), "reproducible checksums")
    archives(out, files)
    project = base/"cli"
    project.mkdir()
    dest = project/".agents/skills"
    opts = ["--project", str(project)]
    cli(*opts, "--all", "--dry-run")
    check(not dest.exists(), "preview is read-only")
    for name in ["deep-interview", "prompt-enhancer", "proof-check", "../example"]:
        cli(*opts, "--skill", name, ok=False)
    cli(*opts, "--all", "--skill", CORE, ok=False)
    check(not dest.exists(), "unknown name and conflicting flags refused")
    cli(*opts)
    snapshot = contents(dest)
    check(snapshot == {f"{CORE}/{r}": b for r,b in files[CORE].items()}, "default only core")
    cli(*opts, "--skill", CORE, ok=False)
    check(contents(dest) == snapshot, "existing install protected")
    check("current" in cli(*opts, "--doctor"), "doctor current")
    check("Already current" in cli(*opts, "--upgrade"), "idempotent upgrade")
    (dest/"proof-check").mkdir()
    check("legacy name" in cli(*opts, "--doctor"), "retired name reported")
    (dest/CORE/"local.txt").write_text("custom")
    cli(*opts, "--upgrade", ok=False)
    check("custom or unknown" in cli(*opts, "--doctor") and
          (dest/CORE/"local.txt").read_text() == "custom", "custom edits preserved")
    home = base/"custom-home"
    home.mkdir()
    cli("--codex-home", str(home), "--client", "claude", ok=False)
    cli("--codex-home", str(home))
    check(contents(home/"skills"/CORE) == files[CORE] and
          "current" in cli("--codex-home", str(home), "--doctor"), "explicit Codex home")
    other = base/"other"
    other.mkdir()
    (other/".agents").symlink_to(project/".agents", target_is_directory=True)
    cli("--project", str(other), "--all", ok=False)
    check((dest/CORE/"local.txt").exists(), "symlink destination refused")


def extension(base):
    repo = base/"fixture"
    shutil.copytree(ROOT/"tools", repo/"tools", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(SKILLS, repo/"skills", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copyfile(ROOT/"VERSION", repo/"VERSION")
    name = "sample-extension"
    extra = repo/"skills"/name
    (extra/"agents").mkdir(parents=True)
    (extra/"SKILL.md").write_text(f"---\nname: {name}\ndescription: Check a test example.\n---\n\nCheck a sample.\n")
    (extra/"agents/openai.yaml").write_text(f'interface:\n  default_prompt: "Use ${name}."\n')
    shutil.copyfile(ROOT/"LICENSE", extra/"LICENSE")
    meta = dict(CATALOG)
    meta[name] = dict(zh="sample", en="Example")
    catalog = repo/"skills/catalog.json"
    catalog.write_text(json.dumps(meta))
    client = base/"multi"
    client.mkdir()
    target = client/".agents/skills"

    def run(*args, ok=True):
        return cli("--project", str(client), *args, repo=repo, ok=ok)

    check(name in cli("--list", repo=repo), "auto-discover registered extension")
    run("--skill", name)
    check(contents(target/name) == contents(extra) and not (target/CORE).exists(), "extension alone")
    run("--all", ok=False)
    check(not (target/CORE).exists(), "preflight all before writes")
    shutil.rmtree(target/name)
    run("--skill", CORE, "--skill", name, "--skill", name)
    check({x.name for x in target.iterdir()} == {CORE,name}, "repeat and deduplicate")
    shutil.rmtree(target)
    run("--all")
    check({x.name for x in target.iterdir()} == set(meta), "full install")
    cli(repo=repo, tool="package")
    archives(repo/"dist", {**{k:{r:p.read_bytes() for r,p in files_for(k).items()}
                              for k in CATALOG}, name:contents(extra)})
    if "--codex" in sys.argv:
        result = cli(repo=repo, tool="check_codex")
        print(result.strip())
        check(all(f"skills/list  {k} " in result for k in meta), "CLI discovers fixture and core")
    meta[name]["extra"] = ["../VERSION"]
    catalog.write_text(json.dumps(meta))
    shutil.rmtree(target)
    run("--all", ok=False)
    check(not target.exists(), "path traversal refused before copy")
    with patch.dict(CATALOG, {name:meta[name]}), patch("catalog.SKILLS", repo/"skills"):
        meta[name]["extra"] = []
        def fail_second(dest, files):
            if dest.name == name:
                raise OSError("simulated error")
            copy_files(dest, files)
        with patch("install.copy_files", side_effect=fail_second):
            try:
                install_many(client, "codex", [CORE,name])
            except OSError:
                pass
            check(target.exists() and not any(target.iterdir()), "partial batch cleaned up")


def migration(base):
    project = base/"upgrade"
    project.mkdir()
    dest = install(project, "codex")
    log = project/".spec-helper/test.jsonl"
    log.parent.mkdir()
    log.write_text("keep")
    fresh = contents(dest)
    (dest/"SKILL.md").write_text("fixture version")
    old = contents(dest)
    def change(rollback=False, dry=False):
        switch(dest.parent, CORE, rollback, dry, copy_files)
    with patch.dict(PREVIOUS, {CORE:{fingerprint(dest):"fixture"}}):
        change(dry=True)
        check(contents(dest) == old and not (project/".agents/beyondprompt-backups").exists(), "dry upgrade")
        with patch("install.shutil.copyfile", side_effect=OSError("simulated error")):
            try:
                change()
            except OSError:
                pass
            check(contents(dest) == old, "failed staging preserves installation")
        change()
        check(contents(dest) == fresh, "upgraded to current")
        change(True, True)
        check(contents(dest) == fresh, "dry rollback")
        (dest/"local").write_text("keep")
        cli("--project", str(project), "--rollback", ok=False)
        check((dest/"local").read_text() == "keep", "rollback protects custom files")
        (dest/"local").unlink()
        change(True)
        check(contents(dest) == old and log.read_text() == "keep", "rollback restores files and keeps log")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        for test in (release, extension, migration):
            test(Path(tmp).resolve())
    print("passed", checks)
