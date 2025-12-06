from collections import deque
from utils import get_last_line, parse_operations, read_col_sizes

def read_grid(input, col_sizes):
    input.seek(0)
    grid = []
    buffer = deque(maxlen=2)
    while line := input.readline().rstrip('\n'):
        buffer.append(line)
        if len(buffer) == 2:
            row = []
            for col_size in col_sizes:
                row.append(buffer[0][:col_size])
                buffer[0] = buffer[0][col_size+1:]  # +1 for space

            grid.append(row)

    return grid

def main():
    with open("input") as input:
        last_line = get_last_line(input)
        operations = parse_operations(last_line)
        col_sizes = read_col_sizes(last_line)
        grid = read_grid(input, col_sizes)

        operations = parse_operations(get_last_line(input))
        acc_row = [1 if op == '*' else 0 for op in operations]

        for col in range(len(operations)):
            pos = -1
            rotated_row = []
            while True:
                val = ''
                for row in range(len(grid)):
                    num = grid[row][col]
                    if len(num) < abs(pos) or num[pos] == ' ':
                        continue
                    val += num[pos]

                if val == '':
                    break


                rotated_row.append(int(val))
                pos -= 1


            for i, num in enumerate(rotated_row):
                if operations[col] == '+':
                    acc_row[col] += num
                elif operations[col] == '*':
                    acc_row[col] *= num

    print(f"Total: {sum(acc_row)}")

if __name__ == "__main__":
    main()