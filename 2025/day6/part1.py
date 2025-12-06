from collections import deque
from utils import get_last_line, parse_operations

def read_numbers(input):
    input.seek(0)
    buffer = deque(maxlen=2)
    while line := input.readline().strip():
        buffer.append(line)
        if len(buffer) == 2:
            yield [int(ch) for ch in buffer[0].split() if ch != ' ']

def main():
    with open("input") as input:
        operations = parse_operations(get_last_line(input))
        acc_row = [1 if op == '*' else 0 for op in operations]

        for curr_row in read_numbers(input):
            for i, num in enumerate(curr_row):
                if operations[i] == '+':
                    acc_row[i] += num
                elif operations[i] == '*':
                    acc_row[i] *= num

    print(f"Total: {sum(acc_row)}")

if __name__ == "__main__":
    main()