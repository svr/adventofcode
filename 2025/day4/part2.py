
def count_adjacent_rolls(grid, row, col):
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]
    rolls = 0
    for dr, dc in directions:
        r, c = row + dr, col + dc
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
            if grid[r][c] == '@':
                rolls += 1
    return rolls


def read_grid(input):
    grid = []
    for line in input:
        grid.append(list(line.strip()))

    return grid


def main():
    total = 0

    with open("input") as input:
        grid = read_grid(input)
        changed = True
        while changed:
            changed = False
            for row in range(len(grid)):
                for col in range(len(grid[0])):
                    if grid[row][col] == '@':
                        if count_adjacent_rolls(grid, row, col) < 4:
                            changed = True
                            total += 1
                            grid[row][col] = '.'

    print(f"Total: {total}")

if __name__ == "__main__":
    main()