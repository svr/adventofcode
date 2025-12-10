from collections import deque
from utils import parse_data
import numpy as np
from scipy.optimize import milp, LinearConstraint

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
        for _, switches, targets in parse_data(input):
            c = np.ones(len(switches), dtype=int)
            b = np.array(targets, dtype=int)
            nrows = len(targets)
            ncols = len(switches)
            A = np.zeros((nrows, ncols), dtype=int)
            for j, switch in enumerate(switches):
                for i in switch:
                    A[i][j] = 1
            constraints = LinearConstraint(A, b, b)
            integrality = np.ones_like(c)
            res = milp(c, constraints=constraints, integrality=integrality)
            total += int(sum(res.x))

        print(f"Total: {total}")

if __name__ == "__main__":
    main()