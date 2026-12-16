"""Project-local, versioned requirements log. Python 3.9+, standard library."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import tempfile

def require(condition, message):
    if not condition:
        raise ValueError(message)

def valid_text(x):
    return isinstance(x, str) and bool(x.strip()) and len(x) <= 12000

# Each line of the event log is an independent user decision or observation.
FIELDS = {
    "init": "title goal scope",
    "reframe": "title goal scope why",
    "context": "text source",
    "req": "id text accept",
    "change": "id text accept why",
    "drop": "id why",
    "task": "id req text deps",
    "work": "id status note",
    "revise": "id text why",
    "check": "id result evidence",
    "decision": "text why",
    "lesson": "issue cause action proof",
    "next": "text",
}
WORK = {"todo":"待办", "doing":"进行中", "blocked":"阻塞", "done":"已实施", "review":"待复查"}
RESULT = {"pass":"通过", "fail":"未通过", "open":"未验证"}
META = {"at", "rev"}

def fresh():
    return {"rev":0, "requirements":{}, "tasks":{}, "next":""}

def active(s, t):
    return s["requirements"][t["req"]]["active"]

def invalidate(s, ids, reason, *, keep_failures=False):
    tasks, reqs = s["tasks"], s["requirements"]
    affected = set(ids)
    while True:
        more = {k for k,t in tasks.items() if active(s, t) and affected.intersection(t["deps"])}
        if more <= affected:
            break
        affected |= more
    for k in affected:
        t = tasks[k]
        if t["status"] not in ("todo", "blocked"):
            t.update(status="review", note=reason)
        req = reqs[t["req"]]
        if not (keep_failures and req["result"] == "fail"):
            req.update(result="open", evidence=reason)

def apply(s, e):
    require(isinstance(e, dict), "每项事件须为对象")
    op = e.get("op")
    require(isinstance(op, str) and op in FIELDS, "未知事件类型")
    keys = set(FIELDS[op].split())
    require(set(e) - META == keys | {"op"}, f"{op} 需要字段 {FIELDS[op]}")
    for key in keys - {"deps"}:
        require(valid_text(e[key]), f"字段 {key} 须为非空文字")
    require((op == "init") == (s["rev"] == 0), "首条必须为 init，不能重复初始化")
    r, t = s["requirements"], s["tasks"]
    k = e.get("id")
    if op == "init":
        s.update({x:e[x] for x in keys})
    elif op == "reframe":
        invalidate(s, [i for i,v in t.items() if active(s,v)], "总体目标或范围调整，须重新核对")
        s.update(title=e["title"], goal=e["goal"], scope=e["scope"], next="")
    elif op == "req":
        require(re.fullmatch(r"R[1-9][0-9]*", k) and k not in r, "需求编号无效或重复")
        r[k] = dict(text=e["text"], accept=e["accept"], active=True, result="open", evidence="尚未验收")
    elif op in ("change", "drop"):
        require(k in r and r[k]["active"], "找不到有效需求")
        invalidate(s, [i for i,v in t.items() if v["req"] == k], f"{k} 已变更，须重新核对")
        r[k].update(active=op!="drop", result="open", evidence=e["why"])
        if op == "change":
            r[k].update(text=e["text"], accept=e["accept"])
        s["next"] = ""
    elif op == "task":
        a, ds = e["req"], e["deps"]
        require(re.fullmatch(r"T[1-9][0-9]*", k) and k not in t, "任务编号无效或重复")
        require(a in r and r[a]["active"], "任务必须关联有效需求")
        require(isinstance(ds, list) and all(valid_text(x) and x in t and active(s,t[x]) for x in ds),
                "依赖须为已有有效任务编号数组")
        t[k] = dict(req=a, text=e["text"], deps=ds, status="todo", note="")
        r[a].update(result="open", evidence="新增任务，须验收")
    elif op == "revise":
        require(k in t and active(s,t[k]), "任务无效")
        invalidate(s,[k],f"{k} 内容调整，须复验")
        t[k]["text"] = e["text"]
        if t[k]["status"] != "blocked":
            t[k]["note"] = e["why"]
    elif op == "work":
        status = e["status"]
        require(k in t and active(s,t[k]) and status in WORK, "任务或状态无效")
        if status in ("doing", "done"):
            require(all(t[d]["status"] == "done" for d in t[k]["deps"] if active(s,t[d])),
                    "请先完成有效前置任务")
        invalidate(s, [k], f"{k} 进度更新，须复验")
        t[k].update(status=status, note=e["note"])
    elif op == "check":
        result = e["result"]
        require(k in r and r[k]["active"] and result in RESULT, "验收对象或结果无效")
        work = [i for i,v in t.items() if v["req"] == k]
        if result == "pass":
            require(work and all(t[i]["status"] == "done" for i in work), "任务尚未全部实施")
        elif result == "fail":
            invalidate(s, work, f"{k} 验收未通过", keep_failures=True)
        r[k].update(result=result, evidence=e["evidence"])
    elif op == "next":
        s["next"] = e["text"]
    if op in ("req", "task", "work", "revise", "check"):
        s["next"] = ""
    s["rev"] += 1

def load(path):
    s, events = fresh(), []
    require(not path.is_symlink(), "不能使用符号链接日志")
    if path.exists():
        require(path.is_file() and path.stat().st_size, "日志为空或不可用")
        for num,line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            if not line:
                continue
            e = json.loads(line)
            require(isinstance(e,dict) and e.get("rev") == s["rev"]+1 and valid_text(e.get("at")),
                    f"第 {num} 行版本损坏")
            apply(s,e)
            events.append(e)
        require(events, "已有空日志，拒绝覆盖")
    return s,events

def update(path, rev, batch):
    require(isinstance(batch,list) and batch, "请提交非空事件数组")
    require(path.suffix == ".jsonl", "请使用 .jsonl 扩展名")
    path.parent.mkdir(parents=True,exist_ok=True)
    lock = path.with_name(path.name+".lock")
    handle = lock.open("x")
    tmp = None
    try:
        s,events = load(path)
        require(s["rev"] == rev, f"版本冲突，请重读当前版本 {s['rev']}")
        for e in batch:
            require(isinstance(e,dict) and not META.intersection(e), "事件格式有误或包含保留字段")
            apply(s,e)
            events.append(dict(e,rev=s["rev"],at=datetime.now(timezone.utc).isoformat(timespec="seconds")))
        with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as f:
            tmp=Path(f.name)
            for e in events:
                f.write(json.dumps(e,ensure_ascii=False)+"\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp,path)
        return s
    finally:
        handle.close()
        if tmp is not None and tmp.exists():
            tmp.unlink()
        lock.unlink()

def summary(s):
    rs = {k:v for k,v in s["requirements"].items() if v["active"]}
    ts = {k:v for k,v in s["tasks"].items() if active(s,v)}
    ready = [k for k,t in ts.items() if t["status"] in ("todo","review","doing") and
             all(d not in ts or ts[d]["status"]=="done" for d in t["deps"])]
    left = [k for k,r in rs.items() if r["result"] != "pass"]
    blocked = [k for k,t in ts.items() if t["status"] == "blocked"]
    return dict(rev=s["rev"], title=s.get("title",""), ready=ready, blocked=blocked,
                unverified_or_failed=left, accepted=len(rs)-len(left), total=len(rs),
                complete=bool(rs) and not left, next=s["next"])

def clean(v):
    return str(v).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace("|","｜").replace("\n"," ").replace("\r"," ").replace("[","&#91;")

def render(s,events,part):
    def row(*cells):
        return "| " + " | ".join(map(clean,cells)) + " |"
    def table(cols,values):
        return [row(*cols), row(*(["---"]*len(cols)))] + [row(*v) for v in values]
    def history(kinds):
        return ["- v{} · {} · {} · {}".format(e["rev"],e["at"][:10],e["op"],
                " / ".join(clean(e[k]) for k in FIELDS[e["op"]].split())) for e in events if e["op"] in kinds] or ["暂无记录。"]
    r,t,z = s["requirements"],s["tasks"],summary(s)
    docs = {
        "spec":["目标　"+clean(s["goal"]), "", "范围　"+clean(s["scope"]), "", "### 项目观察记录与依据（按时间顺序）", ""] +
               history({"context"}) + [""] + table(["需求","用户行为","可观察的完成条件"],
                 ((k,v["text"],v["accept"]) for k,v in r.items() if v["active"])),
        "plan":["下一步　"+clean(z["next"] or "结合待办和验收缺口确定"),""] +
               table(["任务","需求","工作内容","前置任务","状态","说明"],
                 ((k,v["req"],v["text"],",".join(d for d in v["deps"] if active(s,t[d])) or "—",
                   WORK[v["status"]],v["note"]) for k,v in t.items() if active(s,v))),
        "qa":[f"有效需求已通过 {z['accepted']} / {z['total']} 项。",""]+
              table(["需求","验收条件","关联任务","状态","实际结果与证据"],
                ((k,v["accept"],",".join(i for i,a in t.items() if a["req"]==k) or "未拆解",
                  RESULT[v["result"]],v["evidence"]) for k,v in r.items() if v["active"])),
        "history":history({"init","reframe","req","change","drop","decision","check","revise","task"}),
        "lessons":["按问题、根因、预防措施、验证结果记录。",""]+history({"lesson"}),
    }
    names = dict(spec="需求文档",plan="任务与进度",qa="验收清单",history="变更与决策",lessons="复盘与预防")
    lines = [f"# {clean(s['title'])} · 修订 {s['rev']}"]
    for k,v in docs.items():
        if part in ("all", k):
            lines += ["", "## "+names[k], ""]+v
    return "\n".join(lines)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file",type=Path)
    p.add_argument("action",choices=["status","apply","report","state","history"])
    p.add_argument("--rev",type=int)
    p.add_argument("--part",choices=["all","spec","plan","qa","history","lessons"],default="all")
    args=p.parse_args()
    try:
        if args.action=="apply":
            import sys
            require(args.rev is not None,"写入需提供 --rev")
            out = summary(update(args.file,args.rev,json.load(sys.stdin)))
        else:
            s,events=load(args.file)
            require(s["rev"],"日志不存在")
            if args.action=="report":
                print(render(s,events,args.part))
                return
            out = {"state":s,"history":events,"status":summary(s)}[args.action]
        print(json.dumps(out,ensure_ascii=False,indent=2))
    except (ValueError,OSError) as exc:
        p.error(str(exc))

if __name__=="__main__":
    main()
