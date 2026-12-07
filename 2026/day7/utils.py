
def read_rules(filename):
    rules = {}

    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            location, rest = line.split(" is ")

            if rest.startswith("at "):
                x, y = map(int, rest[3:].split(","))
                rules[location] = ("at", (x, y))
            elif rest.startswith("between "):
                a, b = rest[len("between "):].split(" and ")
                rules[location] = ("between", a, b)
            elif " from " in rest:
                offset, base = rest.split(" from ")
                dx, dy = map(int, offset.split(","))
                rules[location] = ("from", (dx, dy), base)

    return rules

def get_pos(node, rules, memo):
    if node in memo:
        return memo[node]

    rule = rules[node]
    kind = rule[0]

    if kind == "at":
        pos = rule[1]
    elif kind == "from":
        _, (dx, dy), base = rule
        bx, by = get_pos(base, rules, memo)
        pos = (bx + dx, by + dy)
    else:  # "between"
        _, a, b = rule
        ax, ay = get_pos(a, rules, memo)
        bx, by = get_pos(b, rules, memo)
        pos = ((ax + bx) // 2, (ay + by) // 2)

    memo[node] = pos
    return pos
