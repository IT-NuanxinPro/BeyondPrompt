"""Exercise every specialist as a standalone ZIP, with no repository on its import path."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from catalog import CORE
from package import build

count = 0


def check(ok, name):
    global count
    assert ok, name
    print("OK", name)
    count += 1


def test(base):
    dist = base / "dist"
    build(dist)
    version = (ROOT / "VERSION").read_text().strip()
    modules = {
        "project-architect": "impact",
        "code-reviewer": "hunks",
        "bug-hunter": "trials",
        "performance-optimizer": "compare",
    }
    scripts = {}
    for name, tool in modules.items():
        dest = base / tool
        with ZipFile(dist / f"{name}-v{version}.zip") as z:
            z.extractall(dest)
        folder = dest / name
        check(list(dest.iterdir()) == [folder], name + " isolated ZIP")
        text = (folder / "SKILL.md").read_text(encoding="utf-8")
        agent = (folder / "agents/openai.yaml").read_text(encoding="utf-8")
        check(f"scripts/{tool}.py" in text and "allow_implicit_invocation: false" in agent,
              name + " explicit entry and helper")
        check(all(f"/tree/v{version}/skills/{name}" in (ROOT / f).read_text(encoding="utf-8")
                  for f in ("README.md", "README.en.md")), name + " install links")
        scripts[tool] = folder / "scripts" / (tool + ".py")

    def run(module, value, reject=False):
        raw = value if isinstance(value, str) else json.dumps(value)
        script = scripts[module]
        r = subprocess.run([sys.executable, "-I", "-B", str(script)], input=raw,
                           cwd=script.parents[1], capture_output=True, encoding="utf-8", timeout=10)
        if reject:
            return r.returncode != 0 and not r.stdout and "Traceback" not in r.stderr
        assert r.returncode == 0, r.stderr
        return json.loads(r.stdout)

    graph = dict(changed=["page"], edges=[["export","page","s:9"], ["list","page","r:2"],
                 ["download","export","r:4"], ["export","download","s:7"], ["x","y","z:1"]])
    affected = run("impact",graph)["affected"]
    check([r["component"] for r in affected] == ["export","list","download"], "cycle and disconnected nodes")
    check(affected[-1]["path"] == [graph["edges"][2], graph["edges"][0]], "sources on reverse path")
    graph["changed"].append("export")
    check(run("impact",graph)["affected"][-1]["distance"] == 1, "nearest of two changed nodes")
    check(run("impact",dict(changed=["page"],edges=[["x","page",""]]),True), "require edge evidence")

    patch = """--- a/f
+++ b/f
@@ -2,3 +2,4 @@ function
 context
-old
+new
+++ text
 same
@@ -10 +11,0 @@
-deleted
\\ No newline at end of file
--- /dev/null
+++ b/g
@@ -0,0 +1 @@
+line
"""
    hunks = run("hunks",patch)
    check(hunks[0] == dict(old="a/f",new="b/f",deleted=[3],added=[3,4]), "context and header-like content")
    check(hunks[1]["deleted"] == [10] and not hunks[1]["added"], "deletion line numbers")
    check(hunks[2]["new"] == "b/g" and hunks[2]["added"] == [1], "created file")
    check(run("hunks",patch.rsplit("+line",1)[0],True), "reject truncated input")
    check(run("hunks","@@@ -1 -1 +1 @@@\n",True), "reject combined diff")

    trials = [dict(id=str(i),group=g,result=r) for i,(g,r) in enumerate(
        [("A","fail"),("A","pass"),("A","unknown"),("B","unknown")])]
    summary = run("trials",trials)
    check(summary["A"]["failure_rate"] == .5 and summary["A"]["total"] == 3, "classified denominator")
    check(summary["B"]["failure_rate"] is None, "unclassified group")
    check(run("trials",trials + trials,True), "duplicate experiment")
    check(run("trials",[dict(trials[0],result="maybe")],True), "unknown result code")

    pairs = [dict(id=str(i),before_ms=i*2,after_ms=i,equal=True) for i in range(1,21)]
    data = dict(comparable=True,pairs=pairs)
    stats = run("compare",data)
    check(stats["median_speedup"] == 2 and stats["latency_reduction_pct"] == 50, "median ratio")
    check(stats["before"]["p95_ms"] == 38 and stats["after"]["median_ms"] == 10.5, "nearest rank and median")
    check(run("compare",dict(data,pairs=pairs[:3]))["after"]["p95_ms"] is None, "small sample tail")
    for case, reason in [(dict(data,comparable=False),"different conditions"),
                         (dict(data,pairs=pairs[:2]),"too few pairs")]:
        result = run("compare",case)
        check("median_speedup" not in result and reason in result["withheld"], reason)
    for fields, reason in [({"equal":False},"output mismatch"), ({"equal":None},"output not verified"),
                           ({"after_ms":None},"failed observations")]:
        result = run("compare",dict(data,pairs=[dict(pairs[0],**fields)] + pairs[1:]))
        check("median_speedup" not in result and reason in result["withheld"], reason)
    for invalid in [0, -1, True, float("nan"), float("inf")]:
        check(run("compare",dict(data,pairs=[dict(pairs[0],after_ms=invalid)]),True),
              f"invalid sample {invalid}")
    check(run("compare",dict(data,pairs=pairs+pairs),True), "duplicate sample")
    check(run("compare",dict(data,pairs=[dict(pairs[0],equal="yes")]),True), "unverified correctness flag")

    project = base/"existing"
    project.mkdir()
    def install(*args):
        subprocess.run([sys.executable, str(ROOT/"tools/install.py"), "--project", str(project), *args],
                       check=True, capture_output=True)
    install()
    skills = project/".agents/skills"
    marker = skills/CORE/"existing.txt"
    marker.write_text("retain")
    install(*(v for name in modules for v in ["--skill",name]))
    check(marker.read_text() == "retain" and all((skills/k/"SKILL.md").exists() for k in modules),
          "add specialists while preserving customized core")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        test(Path(tmp).resolve())
    print("passed", count)
