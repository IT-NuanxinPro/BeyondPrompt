"""Reproduce the requirement-change example with local, synthetic data."""
from pathlib import Path
import json
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"skills/spec-helper/scripts"))
from track import update, summary, render, load

with TemporaryDirectory() as tmp:
    log=Path(tmp)/"export.jsonl"
    rows = list(range(1,24))
    current = rows[10:20]
    assert len(current)==10
    before=update(log,0,[
        dict(op="init",title="订单导出",goal="核对筛选结果",scope="只处理允许查看的记录"),
        dict(op="req",id="R1",text="导出当前页",accept="第 2 页导出 10 条"),
        dict(op="task",id="T1",req="R1",text="选择当前页记录",deps=[]),
        dict(op="work",id="T1",status="done",note="取第 11 至 20 条"),
        dict(op="check",id="R1",result="pass",evidence=f"样例共 {len(rows)} 条，第 2 页有 {len(current)} 条")
    ])
    after=update(log,before["rev"],[
        dict(op="change",id="R1",text="导出所有筛选结果",accept="从任意页发起都导出 23 条",why="需要跨页核对")
    ])
    assert summary(before)["complete"] and not summary(after)["complete"]
    assert summary(after)["ready"]==["T1"]
    if "--json" in sys.argv:
        print(json.dumps([before,after],ensure_ascii=False))
    else:
        print("Before:",summary(before))
        print(render(*load(log),"all"))
