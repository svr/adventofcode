import re

LINE = re.compile(
    r"acc = (?:acc \+ (?P<add>-?\d+)|(?P<sub>-?\d+) - acc)"
    r"(?: if acc (?P<op>[<>]) (?P<y>-?\d+))?$"
)

def parse_input(path):
    with open(path, "r") as input:
        for line in input:
            m = LINE.match(line.strip())
            if m.group("add") is not None:
                kind, x = "add", int(m.group("add"))
            else:
                kind, x = "sub", int(m.group("sub"))
            op = m.group("op")
            y = int(m.group("y")) if m.group("y") else None
            yield (kind, x, op, y)


def run(prog, acc):
    kind, x, op, y = prog
    if op and (op == "<" and not (acc < y)) or (op == ">" and not (acc > y)):
        return acc

    return acc + x if kind == "add" else x - acc

def merge(intervals):
    intervals.sort()
    out = []
    for lo, hi in intervals:
        if out and lo <= out[-1][1] + 1:      # overlapping or adjacent
            if hi > out[-1][1]:
                out[-1] = (out[-1][0], hi)
        else:
            out.append((lo, hi))
    return out


def invert_intervals(intervals, kind, x, op, y):
    out = []
    for lo, hi in intervals:
        # Case 1: instruction was skipped -> input == output, condition must be FALSE
        if op == "<":                         # false means acc >= y
            a, b = max(lo, y), hi
            if a <= b:
                out.append((a, b))
        elif op == ">":                       # false means acc <= y
            a, b = lo, min(hi, y)
            if a <= b:
                out.append((a, b))

        # Case 2: instruction ran -> invert the arithmetic, condition must be TRUE
        if kind == "add":                     # v = u + x  ->  u = v - x
            a, b = lo - x, hi - x
        else:                                 # v = x - u  ->  u = x - v (ends swap)
            a, b = x - hi, x - lo
        if op == "<":                         # true means u <= y - 1
            b = min(b, y - 1)
        elif op == ">":                       # true means u >= y + 1
            a = max(a, y + 1)
        if a <= b:
            out.append((a, b))
    return merge(out)

