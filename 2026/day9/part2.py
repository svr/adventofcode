import sys
from utils import parse_input, solve2, calc_cost

def main():
    sys.setrecursionlimit(1_000_000)
    grid = solve2(parse_input("input"))
    print(calc_cost(grid))

if __name__ == "__main__":
    main()
