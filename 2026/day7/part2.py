from collections import defaultdict, Counter, deque
from math import gcd

def read_equations(filename):
    equations = []
    graph = defaultdict(set)
    nodes = set()

    with open(filename) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            location, rest = line.split(" is ", 1)
            nodes.add(location)
            coeffs = defaultdict(int)

            if rest.startswith("at "):
                x, y = map(int, rest[3:].split(","))
                coeffs[location] += 1

            elif rest.startswith("between "):
                a, b = rest[8:].split(" and ")
                nodes.update((a, b))
                coeffs[location] += 2
                coeffs[a] -= 1
                coeffs[b] -= 1
                x, y = 0, 0

            elif " from " in rest:
                offset, base = rest.split(" from ")
                dx, dy = map(int, offset.split(","))
                nodes.add(base)
                coeffs[location] += 1
                coeffs[base] -= 1
                x, y = dx, dy

            else:
                continue

            coeffs = {k: v for k, v in coeffs.items() if v}
            equations.append((coeffs, x, y))

            for node in coeffs:
                for other in coeffs:
                    if node != other:
                        graph[node].add(other)

    return equations, graph, nodes


def combine(r1, x1, y1, m1, r2, x2, y2, m2):
    row = {}
    for j in r1.keys() | r2.keys():
        v = m1 * r1.get(j, 0) - m2 * r2.get(j, 0)
        if v:
            row[j] = v
    return row, m1 * x1 - m2 * x2, m1 * y1 - m2 * y2


def normalize(row, rx, ry):
    g = 0
    for v in row.values():
        g = gcd(g, v)
    g = gcd(g, gcd(rx, ry))
    if g > 1:
        row = {j: v // g for j, v in row.items()}
        rx //= g
        ry //= g
    return row, rx, ry


def solve_positions(filename, target):
    equations, graph, nodes = read_equations(filename)

    if target not in nodes:
        return None

    component = {target}
    queue = deque([target])
    while queue:
        node = queue.popleft()
        for other in graph[node]:
            if other not in component:
                component.add(other)
                queue.append(other)

    equations = [
        (c, x, y)
        for c, x, y in equations
        if all(node in component for node in c)
    ]

    degree = Counter()
    for coeffs, _, _ in equations:
        degree.update(coeffs.keys())

    variables = sorted(component, key=lambda n: degree[n])
    index = {node: i for i, node in enumerate(variables)}

    pivots = {}

    for coeffs, x, y in equations:
        row = {index[node]: v for node, v in coeffs.items()}
        rx, ry = x, y

        for p in list(pivots):
            f = row.get(p, 0)
            if not f:
                continue
            pr, px, py = pivots[p]
            row, rx, ry = combine(row, rx, ry, pr[p], pr, px, py, f)
            row, rx, ry = normalize(row, rx, ry)

        if not row:
            if rx or ry:
                raise ValueError("Inconsistent equations")
            continue

        row, rx, ry = normalize(row, rx, ry)
        p = min(row)

        for q in list(pivots):
            qr, qx, qy = pivots[q]
            f = qr.get(p, 0)
            if not f:
                continue
            pivots[q] = normalize(*combine(qr, qx, qy, row[p], row, rx, ry, f))

        pivots[p] = (row, rx, ry)

    i = index[target]

    if i not in pivots or len(pivots[i][0]) != 1:
        raise ValueError(f"Position of {target} is not unique")

    row, rx, ry = pivots[i]
    c = row[i]

    if rx % c or ry % c:
        raise ValueError(f"Position of {target} is not an integer point")

    return rx // c, ry // c


def main():
    x, y = solve_positions("input", "X")
    print(f"{x},{y}")


if __name__ == "__main__":
    main()