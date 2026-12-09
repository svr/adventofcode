from utils import parse_input, solve, calc_cost

def main():
    grid = solve(parse_input("input"))
    print(calc_cost(grid))

if __name__ == "__main__":
    main()
