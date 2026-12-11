from utils import parse_input, invert_intervals

def main():
    program = list(parse_input("input"))

    cur = [(2026, 2026)]
    for kind, x, op, y in reversed(program):
        cur = invert_intervals(cur, kind, x, op, y)
    print(sum(hi - lo + 1 for lo, hi in cur))

if __name__ == "__main__":
    main()
