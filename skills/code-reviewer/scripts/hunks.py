"""Map unified diff changes to old and new line numbers without emitting source."""
import json
import re
import sys

HEADER = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*$")


def parse(lines):
    old = new = None
    left = right = 0
    result = []
    for raw in lines:
        line = raw.rstrip("\r\n")
        if line.startswith("\\ No newline"):
            continue
        if left or right:
            if not line or line[0] not in " +-":
                raise ValueError("incomplete diff hunk")
            if line[0] == "-":
                item["deleted"].append(a)
            if line[0] == "+":
                item["added"].append(b)
            if line[0] != "+":
                a, left = a + 1, left - 1
            if line[0] != "-":
                b, right = b + 1, right - 1
            if min(left, right) < 0:
                raise ValueError("hunk length mismatch")
        elif line.startswith("diff "):
            old = new = None
        elif line.startswith("--- "):
            old, new = line[4:].split("\t")[0], None
        elif line.startswith("+++ "):
            new = line[4:].split("\t")[0]
        elif line.startswith("@@"):
            match = HEADER.fullmatch(line)
            if not match or not old or not new:
                raise ValueError("expected a unified diff with file names")
            a, left, b, right = [int(v) for v in match.groups("1")]
            item = dict(old=old, new=new, deleted=[], added=[])
            result.append(item)
        elif line.startswith(("+", "-")) and line != "-- ":
            raise ValueError("unexpected change outside hunk")
    if left or right:
        raise ValueError("truncated diff")
    return result


if __name__ == "__main__":
    try:
        print(json.dumps(parse(sys.stdin), ensure_ascii=False))
    except ValueError as exc:
        sys.exit(str(exc))
