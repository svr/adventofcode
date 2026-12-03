from itertools import combinations
from collections import defaultdict


def main():
    rows_group = defaultdict(set)
    squares = 0

    with open("input") as input:
        for row, line in enumerate(input):
            for col, char in enumerate(line.strip()):
                if char == "#":
                    rows_group[row].add(col)

    for row, rcols in rows_group.items():
        if len(rcols) < 2:
            continue
        for left, right in combinations(rcols, 2):
            side = abs(right - left)
            bottom_row = row + side

            if not rows_group.get(bottom_row) \
               or left not in rows_group[bottom_row] \
               or right not in rows_group[bottom_row]:
                continue
            squares += 1

    print(squares)


if __name__ == "__main__":
    main()