from itertools import combinations

def main():
    grid = set()
    squares = set()

    with open("input") as input:
        for row, line in enumerate(input):
            for col, char in enumerate(line.strip()):
                if char == "#":
                    grid.add((row, col))

    for (r1, c1), (r2, c2) in combinations(grid, 2):
        dr = r2 - r1
        dc = c2 - c1

        candidates = (
            ((r1 - dc, c1 + dr), (r2 - dc, c2 + dr)),
            ((r1 + dc, c1 - dr), (r2 + dc, c2 - dr)),
        )
        for point1, point2 in candidates:
            if point1 in grid and point2 in grid:
                squares.add(frozenset([point1, point2, (r1, c1), (r2, c2)]))

    print(len(squares))


if __name__ == "__main__":
    main()