import heapq
import sys

# A doorway is (side, index). Sides: 0=N, 1=E, 2=S, 3=W.
STEP = [(-1, 0), (0, 1), (1, 0), (0, -1)]


def parse_input(path):
    rooms = {}
    mode = 'START'
    room = None
    with open(path, "r") as input:
        for line in input:
            line = line.strip()
            if mode == 'START':
                if not line:
                    continue
                elif line.startswith("Room "):
                    room = line[len("Room ") + 1]
                    rooms[room] = {'recursive': [], 'mundane': []}
                    mode = 'ROOM'
            elif mode == 'ROOM':
                if not line:
                    mode = 'RECURSIVE'
            elif mode == 'RECURSIVE':
                if not line:
                    mode = 'MUNDANE'
                else:
                    rooms[room]['recursive'].append(list(line))
            elif mode == 'MUNDANE':
                if not line:
                    mode = 'START'
                    room = None
                else:
                    rooms[room]['mundane'].append(list(line))
    return rooms


def dijkstra(graph, sources):
    dist = {s: 0 for s in sources}
    heap = [(0, s) for s in sources]
    heapq.heapify(heap)
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph.get(u, {}).items():
            if d + w < dist.get(v, float('inf')):
                dist[v] = d + w
                heapq.heappush(heap, (d + w, v))
    return dist


def mundane_summary(grid):
    """Shortest distances between the doorways of one mundane room."""
    h, w = len(grid), len(grid[0])
    cells = {(r, c): {} for r in range(h) for c in range(w) if grid[r][c] == '.'}
    for r, c in cells:
        for dr, dc in STEP:
            if (r + dr, c + dc) in cells:
                cells[r, c][r + dr, c + dc] = 1

    doors = {}
    for r, c in cells:
        for side, on_edge, i in ((0, r == 0, c), (1, c == w - 1, r),
                                 (2, r == h - 1, c), (3, c == 0, r)):
            if on_edge:
                doors[side, i] = (r, c)

    summary = {}
    for a, start in doors.items():
        dist = dijkstra(cells, [start])
        edges = {b: dist[end] for b, end in doors.items() if b != a and end in dist}
        if edges:  # drop doorways that lead nowhere
            summary[a] = edges
    return summary


def combine(layout, summaries, size):
    """
    Join a grid of already-summarised rooms. `size` is the side length of each
    sub-room in cells. Returns the graph and its doorways on the outer edge.
    """
    rows, cols = len(layout), len(layout[0])
    graph = {}
    for r in range(rows):
        for c in range(cols):
            for (side, i), edges in summaries[layout[r][c]].items():
                graph[r, c, side, i] = {(r, c, s, j): d for (s, j), d in edges.items()}

    outer = {}
    for u in graph:
        r, c, side, i = u
        y, x = r + STEP[side][0], c + STEP[side][1]
        if 0 <= y < rows and 0 <= x < cols:
            v = (y, x, (side + 2) % 4, i)
            if v in graph:
                graph[u][v] = 1  # step through the doorway into the neighbour
        else:
            outer[u] = (side, (c if side in (0, 2) else r) * size + i)
    return graph, outer


def solve(rooms, start_room='T', expansions=8):
    summaries = {name: mundane_summary(room['mundane']) for name, room in rooms.items()}
    size = len(rooms[start_room]['mundane'])
    factor = len(rooms[start_room]['recursive'])

    # Summarise every room at each depth, reusing the previous depth.
    for _ in range(expansions):
        deeper = {}
        for name, room in rooms.items():
            graph, outer = combine(room['recursive'], summaries, size)
            summary = {}
            for u, door in outer.items():
                dist = dijkstra(graph, [u])
                edges = {outer[v]: d for v, d in dist.items() if v in outer and v != u}
                if edges:
                    summary[door] = edges
            deeper[name] = summary
        summaries = deeper
        size *= factor

    # The starting room is itself one recursive deployment.
    graph, outer = combine(rooms[start_room]['recursive'], summaries, size)
    dist = dijkstra(graph, [u for u, (side, _) in outer.items() if side == 3])
    exits = [dist[u] for u, (side, _) in outer.items() if side == 1 and u in dist]
    return min(exits, default=None)


