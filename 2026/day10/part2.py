from utils import parse_input, solve2

def main():
    total = 1
    for grid in parse_input("input"):
        total *= solve2(grid)

    print(total)


if __name__ == "__main__":
    main()
