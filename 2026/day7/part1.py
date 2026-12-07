from utils import read_rules, get_pos


def main():
    rules = read_rules("input")
    x, y = get_pos("SHOVEL", rules, {})
    print(f"{x},{y}")


if __name__ == "__main__":
    main()