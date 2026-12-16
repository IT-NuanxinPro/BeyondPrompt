"""Summarize paired latency observations and withhold unsafe comparisons."""
import json
import math
from statistics import median
import sys


def stats(samples):
    values = sorted(v for v in samples if v is not None)
    n = len(values)
    return dict(completed=n, failures=len(samples)-n,
                median_ms=median(values) if n else None,
                p95_ms=values[math.ceil(.95*n)-1] if n >= 20 else None)


def compare(data):
    if not isinstance(data, dict) or type(data.get("comparable")) is not bool:
        raise ValueError("expected explicit comparable flag")
    pairs = data.get("pairs")
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("expected nonempty pairs")
    seen = set()
    for row in pairs:
        if not isinstance(row, dict) or set(row) != {"id", "before_ms", "after_ms", "equal"}:
            raise ValueError("missing or extra sample fields")
        key = row["id"]
        if not isinstance(key, str) or not key.strip() or key.strip() in seen:
            raise ValueError("need unique nonempty string ids")
        seen.add(key.strip())
        if row["equal"] is not None and type(row["equal"]) is not bool:
            raise ValueError("expected boolean or null for equal")
        for field in ("before_ms", "after_ms"):
            v = row[field]
            if v is not None and (type(v) not in (int, float) or not math.isfinite(v) or v <= 0):
                raise ValueError("need finite positive milliseconds or null for a failure")
    before, after = (stats([r[field] for r in pairs]) for field in ("before_ms", "after_ms"))
    reasons = []
    if not data["comparable"]:
        reasons.append("different conditions")
    if len(pairs) < 3:
        reasons.append("too few pairs")
    if before["failures"] or after["failures"]:
        reasons.append("failed observations")
    if any(r["equal"] is False for r in pairs):
        reasons.append("output mismatch")
    if any(r["equal"] is None for r in pairs):
        reasons.append("output not verified")
    report = dict(pairs=len(pairs), before=before, after=after, withheld=reasons)
    if not reasons:
        base, candidate = before["median_ms"], after["median_ms"]
        report.update(median_speedup=base/candidate, latency_reduction_pct=100*(1-candidate/base))
    return report


if __name__ == "__main__":
    try:
        print(json.dumps(compare(json.load(sys.stdin)), allow_nan=False))
    except (ValueError, OverflowError) as exc:
        sys.exit(str(exc))
