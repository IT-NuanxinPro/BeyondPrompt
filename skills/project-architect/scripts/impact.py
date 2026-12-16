"""Find one shortest path from each affected caller to a changed component."""
from collections import defaultdict, deque
import json
import sys


def analyze(data):
    changed, edges = data["changed"], data["edges"]
    if not isinstance(changed, list) or not changed or not isinstance(edges, list):
        raise ValueError("expected nonempty changed list and edges list")
    if not all(isinstance(v, str) and v.strip() for v in changed):
        raise ValueError("invalid component")
    callers = defaultdict(list)
    for edge in edges:
        if not isinstance(edge, list) or len(edge) != 3 or not all(
                isinstance(v, str) and v.strip() for v in edge):
            raise ValueError("each edge needs caller, dependency and source")
        callers[edge[1]].append(edge)
    parent = dict.fromkeys(changed)
    queue = deque(parent)
    rows = []
    while queue:
        node = queue.popleft()
        for edge in callers[node]:
            caller = edge[0]
            if caller in parent:
                continue
            parent[caller] = edge
            queue.append(caller)
            chain = []
            step = edge
            while step:
                chain.append(step)
                step = parent[step[1]]
            rows.append(dict(component=caller, distance=len(chain), path=chain))
    return dict(changed=list(dict.fromkeys(changed)), affected=rows)


if __name__ == "__main__":
    try:
        print(json.dumps(analyze(json.load(sys.stdin)), ensure_ascii=False))
    except (ValueError, KeyError, TypeError) as exc:
        sys.exit(f"Invalid graph: {exc}")
