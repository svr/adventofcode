from utils import parse_data

def count_paths_through_all(start, end, graph, required):
    required = list(required)
    n = len(required)
    goal = (1 << n) - 1
    bitpos = {node: i for i, node in enumerate(required)}

    memo = {}

    def dfs(node, mask):
        if node == end:
            return 1 if mask == goal else 0

        if (node, mask) in memo:
            return memo[node, mask]

        ways = 0
        for nei in graph.get(node, []):
            new_mask = mask
            if nei in bitpos:
                new_mask |= (1 << bitpos[nei])
            ways += dfs(nei, new_mask)

        memo[node, mask] = ways
        return ways

    return dfs(start, 0)


def main():
    with open("input") as f:
        graph = parse_data(f)

    result = count_paths_through_all('svr', 'out', graph, {'fft', 'dac'})
    print(f"Total: {result}")

if __name__ == "__main__":
    main()