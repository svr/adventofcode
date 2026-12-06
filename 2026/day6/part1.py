from collections import defaultdict, deque

def main():
    grid = defaultdict(list)

    with open("input") as input:
        for instructions in input:
            start_node, next_nodes = instructions.strip().split('-')
            for next_node in next_nodes.split(','):
                grid[start_node].append(next_node)
                grid[next_node].append(start_node)

    corners = [node for node, neighbors in grid.items() if len(neighbors) == 2]
    queue = deque(corners)
    dist = {corner: 0 for corner in corners}
    while queue:
        node = queue.popleft()
        for neighbor in grid[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                queue.append(neighbor)

    middle = max(dist, key=dist.get)
    print(middle)


if __name__ == "__main__":
    main()