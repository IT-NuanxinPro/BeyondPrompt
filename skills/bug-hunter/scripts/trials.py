"""Count classified and unknown observations without treating retries as evidence of cause."""
import json
import sys


def summarize(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty list")
    groups, seen = {}, set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"id", "group", "result"}:
            raise ValueError("each trial needs id, group and result")
        if not all(isinstance(v, str) and v.strip() == v and v for v in row.values()):
            raise ValueError("expected nonempty trimmed strings")
        if row["id"] in seen or row["result"] not in ("pass", "fail", "unknown"):
            raise ValueError("duplicate id or invalid result")
        seen.add(row["id"])
        counts = groups.setdefault(row["group"], {"pass": 0, "fail": 0, "unknown": 0})
        counts[row["result"]] += 1
    for counts in groups.values():
        n = counts["pass"] + counts["fail"]
        counts.update(total=n + counts["unknown"], classified=n,
                      failure_rate=counts["fail"] / n if n else None)
    return groups


if __name__ == "__main__":
    try:
        print(json.dumps(summarize(json.load(sys.stdin)), ensure_ascii=False))
    except ValueError as exc:
        sys.exit(str(exc))
