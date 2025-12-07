from functools import cache

def read_grid(input):
    return input.read().splitlines()

def main():
    with open("input") as input:
        grid = read_grid(input)

    @cache
    def dfs(row, col):
        if row >= len(grid):
            return 1

        if  col < 0 or col >= len(grid[0]):
            return 0

        if grid[row][col] == '^':
            return dfs(row, col-1) + dfs(row, col+1)
        else:
            return dfs(row+1, col)

    total = dfs(0, grid[0].index('S'))

    print(f"Total: {total}")

if __name__ == "__main__":
    main()