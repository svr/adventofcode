def read_grid(input):
    for row in input:
        yield list(row.strip())

def main():
    total = 0
    with open("input") as input:
        grid = read_grid(input)
        prev_row = next(grid)

        for row in grid:
            for idx, ch in enumerate(row):
                if ch == '^' and (prev_row[idx] == 'S' or prev_row[idx] == '|'):
                    total += 1
                    prev_row[idx] = '.'
                    if idx > 0:
                        prev_row[idx - 1] = '|'
                    if idx < len(row) - 1:
                        prev_row[idx + 1] = '|'

    print(f"Total: {total}")

if __name__ == "__main__":
    main()