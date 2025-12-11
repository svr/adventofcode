from utils import parse_data

def dfs(node, end, graph, visited):
    if node in visited:
        return 0

    if node == end:
        return 1

    visited.add(node)
    count = 0

    for neighbor in graph.get(node, []):
        count += dfs(neighbor, end, graph, visited)

    visited.remove(node)
    return count


def main():
    total = 0
    with open("input") as input:
        graph = parse_data(input)
        total = dfs('you', 'out', graph, set())

        print(f"Total: {total}")

if __name__ == "__main__":
    main()