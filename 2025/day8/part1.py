import math
from collections import defaultdict, deque


def read_points(input):
    points = []
    for row in input:
        points.append(tuple(map(int, row.strip().split(','))))
    return points

def sort_distances(points):
    distances = []
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = math.dist(points[i], points[j])
            distances.append((d, i, j))
    distances.sort()
    return distances

def main():
    total = 0
    with open("input") as input:
        distances = sort_distances(read_points(input))
        graph = defaultdict(list)
        max_connections = 10
        for idx in range(max_connections):
            _, start, end = distances[idx]
            graph[start].append(end)
            graph[end].append(start)

        sizes = []
        seen = set()

        for node in graph:
            size = 0
            queue = deque([node])
            while queue:
                curr_node = queue.popleft()
                if curr_node in seen:
                    continue

                seen.add(curr_node)
                size += 1

                for neighbor in graph[curr_node]:
                    queue.append(neighbor)

            sizes.append(size)


        sizes.sort(reverse=True)
        total = sizes[0] * sizes[1] * sizes[2]
        print(f"Total: {total}")

if __name__ == "__main__":
    main()