from utils import parse_input, solve

def main():
    total = 1
    for grid in parse_input("input"):
        total *= solve(grid)

    print(total)


if __name__ == "__main__":
    main()
