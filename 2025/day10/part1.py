from collections import deque
from utils import parse_data

def dfs(target, switches):
    start = (False,) * len(target)
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        current, count = queue.popleft()
        if current == target:
            return count

        for switch in switches:
            new_state = list(current)
            for pos in switch:
                new_state[pos] = not new_state[pos]
            new_state = tuple(new_state)
            if new_state not in visited:
                queue.append((new_state, count+1))
                visited.add(new_state)
    return 0


def main():
    total = 0
    with open("input") as input:
        for target, switches, _ in parse_data(input):
            total += dfs(target, switches)

        print(f"Total: {total}")

if __name__ == "__main__":
    main()