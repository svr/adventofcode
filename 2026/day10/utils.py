from collections import deque
import heapq
import math

OPEN = ".@S"
DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))

def parse_input(path):
    grid = []
    with open(path, "r") as input:
        for line in input:
            line = line.rstrip("\r\n")
            if line.strip():
                grid.append(list(line))
            else:
                yield grid
                grid = []
    if grid:
        yield grid


def bfs(grid, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if (nr, nc) not in dist \
                    and 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) \
                    and grid[nr][nc] in OPEN:
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return dist


def solve(grid):
    robots = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "@"]
    shelters = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "S"]
    n, m = len(robots), len(shelters)
    if m < n:
        raise ValueError("fewer shelters than robots")

    cost = []
    for rb in robots:
        d = bfs(grid, rb)
        cost.append([d.get(s, math.inf) for s in shelters])

    dp = {0: 0}
    for i in range(n):
        nxt = {}
        for mask, total in dp.items():
            for j in range(m):
                if not mask & (1 << j) and cost[i][j] < math.inf:
                    nm = mask | (1 << j)
                    v = total + cost[i][j]
                    if v < nxt.get(nm, math.inf):
                        nxt[nm] = v
        dp = nxt
    return min(dp.values())

def is_open(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[r]) and grid[r][c] in OPEN


def move_all(grid, robots, dr, dc):
    order = sorted(robots, key=lambda p: -(p[0] * dr + p[1] * dc))
    occupied = set(robots)
    for r, c in order:
        nr, nc = r + dr, c + dc
        if is_open(grid, nr, nc) and (nr, nc) not in occupied:
            occupied.remove((r, c))
            occupied.add((nr, nc))
    return tuple(sorted(occupied))


def solve2(grid):
    coords = [(r, c) for r, row in enumerate(grid)
              for c, ch in enumerate(row) if ch in OPEN]
    index = {p: i for i, p in enumerate(coords)}
    n = len(coords)

    nxt = [[index.get((r + dr, c + dc), i) for i, (r, c) in enumerate(coords)]
           for dr, dc in DIRS]
    rank = [[-(r * dr + c * dc) for (r, c) in coords] for dr, dc in DIRS]

    robots = tuple(sorted(index[(r, c)] for r, row in enumerate(grid)
                          for c, ch in enumerate(row) if ch == "@"))
    shelters = [index[(r, c)] for r, row in enumerate(grid)
                for c, ch in enumerate(row) if ch == "S"]
    if len(shelters) < len(robots):
        raise ValueError("fewer shelters than robots")

    INF = 10 ** 9
    D = [INF] * n
    q = deque(shelters)
    for s in shelters:
        D[s] = 0
    while q:
        u = q.popleft()
        for d in range(4):
            v = nxt[d][u]
            if D[v] == INF:
                D[v] = D[u] + 1
                q.append(v)

    def h(state):
        return max(D[p] for p in state)

    # --- A* over the joint state ------------------------------------------
    h0 = h(robots)
    if h0 >= INF:
        raise ValueError("a robot cannot reach any shelter")
    best = {robots: 0}
    heap = [(h0, 0, robots)]  # (f, -g, state)
    while heap:
        f, neg_g, state = heapq.heappop(heap)
        g = -neg_g
        if best.get(state) != g:
            continue  # stale entry
        if f == g:
            return g
        for d in range(4):
            nd, rk = nxt[d], rank[d]
            occupied = set(state)
            for p in sorted(state, key=rk.__getitem__):
                t = nd[p]
                if t != p and t not in occupied:
                    occupied.remove(p)
                    occupied.add(t)
            new = tuple(sorted(occupied))
            ng = g + 1
            if ng < best.get(new, INF):
                nh = h(new)
                if nh < INF:
                    best[new] = ng
                    heapq.heappush(heap, (ng + nh, -ng, new))
    raise ValueError("region cannot be solved")