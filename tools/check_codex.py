"""Ask the installed Codex CLI to discover a skill in a disposable project. No model call."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import queue
import threading
import time
from catalog import CORE
from install import install

def main():
    exe = shutil.which("codex")
    if not exe:
        raise SystemExit("Install Codex CLI first.")
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp).resolve()
        project = base / "demo"
        home = base / "home"
        for p in [project,home / ".codex"]:
            p.mkdir(parents=True)
        expected = install(project, "codex") / "SKILL.md"
        opts = dict(os.environ,HOME=str(home),CODEX_HOME=str(home/".codex"))
        for k in ("OPENAI_API_KEY","CODEX_API_KEY"):
            opts.pop(k,None)
        print(subprocess.check_output([exe, "--version"],text=True).strip())
        child = subprocess.Popen([exe,"app-server","--stdio"],cwd=project,env=opts,
            stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding="utf-8")
        replies = queue.Queue()
        def read():
            for line in child.stdout:
                replies.put(line)
        threading.Thread(target=read,daemon=True).start()
        def message(method, params=None, seq=None):
            payload = dict(method=method)
            if params is not None:
                payload["params"]=params
            if seq is not None:
                payload["id"]=seq
            print(json.dumps(payload),file=child.stdin,flush=True)
            if seq is None:
                return
            deadline = time.monotonic()+20
            while time.monotonic()<deadline:
                try:
                    result = json.loads(replies.get(timeout=1))
                except (queue.Empty,ValueError):
                    continue
                if result.get("id")==seq:
                    if "error" in result:
                        raise RuntimeError(result["error"])
                    return result["result"]
            raise RuntimeError("Codex CLI did not respond within 20 seconds")
        try:
            message("initialize",{"clientInfo":{"name":"spec_helper_check","version":"1.0"}},1)
            message("initialized")
            result = message("skills/list",{"cwds":[str(project)],"forceReload":True},2)
            paths = [Path(s["path"]).resolve() for g in result["data"] for s in g["skills"]
                     if s["name"] == CORE and s.get("enabled", True)]
            if paths != [expected]:
                raise SystemExit(f"Expected one enabled {CORE} at {expected}, got {paths}")
            print(f"PASS  skills/list  {CORE}  .agents/skills/{CORE}/SKILL.md")
        finally:
            child.terminate()
            try:
                child.wait(timeout=3)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()

if __name__=="__main__":
    main()
