
def get_last_line(input):
    input.seek(0)
    last_line = None
    while line:= input.readline().rstrip('\n'):
        last_line = line

    return last_line


def parse_operations(last_line):
    return [ch for ch in last_line if ch != ' ']


def read_col_sizes(last_line):
    col_sizes = []
    col_size = 0

    for ch in last_line:
        if ch == ' ':
            col_size += 1
        else:
            if col_size > 0:
                col_sizes.append(col_size)
            col_size = 0

    if col_size > 0:
        col_sizes.append(col_size + 1)

    return col_sizes
