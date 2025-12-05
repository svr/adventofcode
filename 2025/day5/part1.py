from utils import read_ranges

def in_range(ranges, id):
    left = 0
    right = len(ranges) - 1

    while left <= right:
        mid = left + (right - left) // 2
        start, end = ranges[mid]
        if start <= id <= end:
            return True

        elif id < start:
            right = mid - 1
        else:
            left = mid + 1
    
    return False

def read_ingredient_id(input):
    while line := input.readline().strip():
        yield int(line)

def main():
    total = 0

    with open("input") as input:
        ranges = read_ranges(input)

        for id in read_ingredient_id(input):
            if in_range(ranges, id):
                total += 1

    print(f"Total: {total}")

if __name__ == "__main__":
    main()