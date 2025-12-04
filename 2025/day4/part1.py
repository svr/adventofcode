from collections import deque
from itertools import chain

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
    first_row = next(input).strip()
    dummy_row = '.' * len(first_row)
    grid = deque([], maxlen=3)
    for line in chain([dummy_row, first_row], input, [dummy_row]):
        grid.append(list(line.strip()))
        if len(grid) == 3:
            yield list(grid)

def main():
    total = 0

    with open("input") as input:
        for grid in read_grid(input):
            row = 1
            for col in range(len(grid[0])):
                if grid[row][col] == '@':
                    rolls = count_adjacent_rolls(grid, row, col)
                    if rolls < 4:
                        total += 1

    print(f"Total: {total}")

if __name__ == "__main__":
    main()