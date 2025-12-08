import math
from collections import deque, defaultdict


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

def find(x, parents):
    while x != parents[x]:
        x = parents[x]
    return x

def union(a, b, parents, size):
    a = find(a, parents)
    b = find(b, parents)
    if a == b:
        return 0
    parents[b] = a
    size[a] += size[b]
    return size[a]

def main():
    with open("input") as input:
        points = read_points(input)
        distances = sort_distances(points)
        n = len(points)
        parents = list(range(n))
        size = [1] * n
        max_connections = 10
        for i in range(max_connections):
            _, a, b = distances[i]
            union(a, b, parents, size)

        for _, a, b, in distances:
            if union(a, b, parents, size) == n:
                break

        total = points[a][0] * points[b][0]
        print(f"Total: {total}")


if __name__ == "__main__":
    main()