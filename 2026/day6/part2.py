from collections import defaultdict, deque

def bfs(grid, start):
    queue = deque([start])
    dist = {start: 0}
    while queue:
        node = queue.popleft()
        for neighbor in grid[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)

    return dist

def main():
    grid = defaultdict(list)

    with open("input") as input:
        for instructions in input:
            start_node, next_nodes = instructions.strip().split('-')
            for next_node in next_nodes.split(','):
                grid[start_node].append(next_node)
                grid[next_node].append(start_node)

    corners = [node for node, neighbors in grid.items() if len(neighbors) == 2]
    corner1 = corners[0]
    dist1 = bfs(grid, corner1)
    corner2 = min(corners[1:], key=lambda c: dist1[c])
    dist2 = bfs(grid, corner2)
    width = dist1[corner2] + 1
    local = {}
    for node in grid:
        y = (dist1[node] + dist2[node] - (width - 1)) // 2
        x = dist1[node] - y
        local[node] = (x, y)

    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (-y, x),
        lambda x, y: (-x, -y),
        lambda x, y: (y, -x),
        lambda x, y: (-x, y),
        lambda x, y: (y, x),
        lambda x, y: (x, -y),
        lambda x, y: (-y, -x),
    ]

    targets = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
    query = '2026'
    for T in transforms:
        tx, ty = T(*local['1'])
        dx = targets['1'][0] - tx
        dy = targets['1'][1] - ty

        def place(node):
            px, py = T(*local[node])
            return px + dx, py + dy

        if all(place(n) == targets[n] for n in targets):
            print(place(query))
            break

if __name__ == "__main__":
    main()