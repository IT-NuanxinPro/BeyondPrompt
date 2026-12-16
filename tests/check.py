"""Reproducible release checks. Run from the repository root."""
import json
from pathlib import Path
import sys
import re

import subprocess
from tempfile import TemporaryDirectory
root = Path(__file__).resolve().parents[1]
scripts = root / "skills/spec-helper/scripts"
sys.path[:0] = [str(scripts), str(root/"tools")]
from install import install, CLIENTS
from track import load, update, summary, render
from inspect_project import scan
count=0
def test(cond,name):
    global count
    assert cond,name
    print("OK",name);count+=1
with TemporaryDirectory() as folder:
    d=Path(folder)
    p=d/'demo.jsonl'
    def submit(*batch):
        state=update(p,load(p)[0]["rev"],list(batch))
        assert state==load(p)[0]
        return summary(state)
    def rejected(*batch,rev=None):
        before=p.read_bytes()
        try:
            update(p,load(p)[0]["rev"] if rev is None else rev,list(batch))
        except (ValueError,FileExistsError):
            return p.read_bytes()==before
        return False
    init=dict(op="init",title="订单",goal="核对",scope="授权订单")
    events=[init,dict(op="context",text="分页",source="main.py")]
    for n in range(1,4):
        events.extend([dict(op="req",id=f"R{n}",text=f"目标{n}",accept=f"条件{n}"),
             dict(op="task",id=f"T{n}",req=f"R{n}",text=f"实施{n}",deps=[f"T{n-1}"] if n>1 else [])])
    test(submit(*events)["ready"]==["T1"],"create & dependencies")
    def work(n,status="done"):
        return dict(op="work",id=f"T{n}",status=status,note="测试记录")
    def check(n,result="pass"):
        return dict(op="check",id=f"R{n}",result=result,evidence="本地样例 | 行数测试")
    test(rejected(work(2)),"no missing dependency")
    test(rejected(check(1)),"no early pass")
    test(rejected(work(1),rev=1),"optimistic concurrency")
    test(rejected(work(1),init),"atomic failure")
    test(rejected(dict(op="oops")),"unknown op")
    test(rejected(dict(op="task",id="T4",req="R4",text="试",deps=[])),"orphan task")
    test(rejected(dict(op="task",id="T4",req="R3",text="试",deps=["T4"])),"self dependency")
    test(submit(work(1,"blocked"))["blocked"]==["T1"],"blocked")
    change=dict(op="change",id="R1",text="导出所有",accept="全量",why="需求改了")
    blocked=dict(work(2,"blocked"),note="缺脱敏权限")
    x=submit(work(1),blocked,dict(change,text="导出当前页",accept="10行"),work(1))
    test(x["blocked"]==["T2"] and "T2" not in x["ready"] and
         load(p)[0]["tasks"]["T2"]["note"]==blocked["note"],"upstream changes preserve blocker")
    submit(dict(op="revise",id="T2",text="核对脱敏列",why="调整任务描述"))
    test(load(p)[0]["tasks"]["T2"]["note"]==blocked["note"],"revision keeps the blocker reason")
    test(submit(work(2,"doing"))["blocked"]==[],"explicit unblock")

    f1=dict(check(1,"fail"),evidence="缺一条订单")
    f2=dict(check(2,"fail"),evidence="手机号未脱敏")
    for first,second,reset in [(f1,f2,change),(f2,f1,work(1))]:
        log=d/(first["id"]+".jsonl")
        update(log,0,events+[work(1),work(2),first,second])
        state=load(log)[0]
        reqs=state["requirements"]
        test(all(reqs[f["id"]]["result"]=="fail" and reqs[f["id"]]["evidence"]==f["evidence"]
                 for f in (f1,f2)),"both failures retained after "+first["id"]+" first")
        reqs=update(log,state["rev"],[reset])["requirements"]
        test(reqs["R1"]["result"]==reqs["R2"]["result"]=="open","reopen after "+reset["op"])

    test(submit(work(1),check(1),work(2),check(2),work(3),check(3))["complete"],"complete")
    test(rejected(dict(check(1),evidence="  ")),"blank proof")
    x=submit(change)
    test(x["accepted"]==0 and x["ready"]==["T1"],"transitive invalidation")
    test(submit(dict(op="revise",id="T1",text="跨页",why="新范围"),work(1),check(1))["ready"]==["T2"],"revised task")
    test(submit(work(2),check(2),work(3),check(3),check(2,"fail"))["accepted"]==1,"failure propagation")
    test(submit(dict(op="drop",id="R2",why="已取消"))["ready"]==["T3"],"retire requirement")
    test(submit(work(3),check(3),dict(op="lesson",issue="重复",cause="范围",action="加用例",proof="未验证"),dict(op="next",text="移交"))["complete"],"finish after scope change")
    test(json.loads(subprocess.check_output([sys.executable,str(scripts/"track.py"),p,"status"]))["next"]=="移交","resume in new process")
    # Dropping R2 must invalidate R3 once, then disconnect the old path.
    branch = d/"retired.jsonl"
    branch.write_bytes(p.read_bytes())
    state = update(branch, load(branch)[0]["rev"], [change])
    test(summary(state)["accepted"] == 1 and state["requirements"]["R3"]["result"] == "pass"
         and state["tasks"]["T3"]["status"] == "done", "retired task stops future invalidation")
    test(load(branch)[0] == state, "retirement survives replay")
    direct = d/"direct.jsonl"
    alt = events[:-1] + [dict(events[-1], deps=["T1","T2"])]
    state = update(direct, 0, alt + [work(1),work(2),work(3),check(3),
                   dict(op="drop",id="R2",why="取消"),work(3),check(3),change])
    test(state["tasks"]["T3"]["status"] == "review", "remaining direct path still invalidates")
    for name in ["all","spec","plan","qa","history","lessons"]:
        out=subprocess.check_output([sys.executable,str(scripts/"track.py"),p,"report","--part",name]).decode()
        test("订单" in out and "##" in out,name)
    test("目标1" in render(*load(p),"history") and "目标1" not in render(*load(p),"spec"),"old evidence and scope")
    test("目标2" not in render(*load(p),"spec"),"dropped item not active")
    test(not submit(dict(op="reframe",title="变更",goal="新目标",scope="新范围",why="升级"))["complete"],"full scope invalidation")
    test("新目标" in render(*load(p),"spec") and "订单" in render(*load(p),"history"),"current scope vs history")
    lock=p.with_name(p.name+".lock")
    lock.touch()
    test(rejected(work(1)),"overlapping write")
    lock.unlink()
    old=p.read_bytes()
    p.write_bytes(old+b"bad\n")
    test(rejected(work(1),rev=1),"damaged log")
    p.write_bytes(old)
    (d/"main.py").touch()
    (d/"pyproject.toml").touch()
    (d/".env").write_text("SECRET=NO")
    (d/"vendor").mkdir()
    (d/"vendor"/"package.json").touch()
    (d/"package.json").symlink_to(d/"main.py")
    (d/"tests").mkdir()
    (d/"tests/test_flow.py").touch()
    rs=scan(d)
    test(rs["signals"]=={"Python":["pyproject.toml"]} and "main.py" in rs["entry_candidates"] and "tests/test_flow.py" in rs["validation"],"guided discovery")
    test("SECRET" not in str(rs) and ".env" not in str(rs),"skip private content")
    for client in CLIENTS:
        target=d/client
        target.mkdir()
        predicted=install(target,client,True)
        test(not predicted.exists(),client+" dry-run")
        actual=install(target,client)
        test(predicted==actual and (actual/"SKILL.md").read_bytes()==(scripts.parent/"SKILL.md").read_bytes(),client+" copy")
        try:
            install(target,client)
        except FileExistsError:
            test(True,client+" overwrite refused")
        else:
            raise AssertionError("overwrote a skill")
    for path in root.rglob("*.md"):
        if ".git" in path.parts or "dist" in path.parts:
            continue
        txt=path.read_text(encoding="utf8")
        for item in re.findall(r"\]\(([^)]+)\)",txt):
            if not item.startswith(("https://","http://","#")):
                assert (path.parent/item.split("#")[0]).exists(), (path,item)
    test(True,"documentation links")
    print("passed",count)
