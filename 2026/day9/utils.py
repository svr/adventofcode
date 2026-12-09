import copy

def parse_input(path):
    grid = []
    with open(path, "r") as input:
        for line in input:
            line = line.strip()
            row = []
            for tile in line:
                row.append(tile)
            grid.append(row)
    return grid

OPEN = {
    '|': {'U', 'D'}, '-': {'L', 'R'},
    'F': {'D', 'R'}, '7': {'D', 'L'},
    'L': {'U', 'R'}, 'J': {'U', 'L'},
}
DELTA = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
OPPOSITE = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
SHAPE = {frozenset(v): k for k, v in OPEN.items()}
COST = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def tile_at(grid, r, c):
    if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
        return grid[r][c]
    return '#'


def points_at_us(tile, d):
    """True if `tile`, a neighbor in direction d, has a connection back to us."""
    return OPPOSITE[d] in OPEN.get(tile, ())


def analyze(grid, r, c):
    """Return (forced, possible) direction sets for the '.' at (r, c)."""
    forced, possible = set(), set()
    for d, (dr, dc) in DELTA.items():
        n = tile_at(grid, r + dr, c + dc)
        if points_at_us(n, d):
            forced.add(d)
            possible.add(d)
        elif n == '.':
            possible.add(d)
    return forced, possible


def solve(grid):
    changed = True
    while changed:
        changed = False
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] != '.':
                    continue
                forced, possible = analyze(grid, r, c)
                for candidate in (forced, possible):
                    if len(candidate) == 2:
                        grid[r][c] = SHAPE[frozenset(candidate)]
                        changed = True
                        break
    return grid

def calc_cost(grid):
    cost = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] in COST:
                cost += (1 + r + c*1000) * COST[grid[r][c]]

    return cost


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.history = []

    def find(self, x):
        while self.parent[x] != x:
            x = self.parent[x]
        return x

    def union(self, a, b, full):
        a, b = self.find(a), self.find(b)
        if a == b:
            return self.size[a] == full
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.parent[b] = a
        self.size[a] += self.size[b]
        self.history.append(b)
        return True

    def mark(self):
        return len(self.history)

    def rollback(self, mark):
        while len(self.history) > mark:
            b = self.history.pop()
            a = self.parent[b]
            self.size[a] -= self.size[b]
            self.parent[b] = b


def fits(grid, r, c, shape):
    for d, (dr, dc) in DELTA.items():
        n = tile_at(grid, r + dr, c + dc)
        connect = d in OPEN[shape]
        if n in OPEN:
            if points_at_us(n, d) != connect:
                return False
        elif n == '#' and connect:
            return False
    return True


def solve2(grid):
    grid = solve(copy.deepcopy(grid))
    cols = len(grid[0])
    cells = [(r, c) for r in range(len(grid)) for c in range(cols) if grid[r][c] != '#']
    total = len(cells)
    uf = UnionFind(len(grid) * cols)

    def dfs(i):
        if i == total:
            return True
        r, c = cells[i]
        original = grid[r][c]
        for shape in ([original] if original in OPEN else OPEN):
            if not fits(grid, r, c, shape):
                continue
            mark = uf.mark()
            if all(uf.union(r * cols + c,
                            (r + DELTA[d][0]) * cols + c + DELTA[d][1],
                            total)
                   for d in 'UL' if d in OPEN[shape]):
                grid[r][c] = shape
                if dfs(i + 1):
                    return True
            uf.rollback(mark)
            grid[r][c] = original
        return False

    return grid if dfs(0) else None