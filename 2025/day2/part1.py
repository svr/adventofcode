from utils import read_chunk

def get_invalid_ids(start: str, end: str):
    invalid_ids = []

    range_start = int(start)
    range_end = int(end)

    for length in range(len(start), len(end) + 1):
        if length % 2 == 1 or length < 2:
            continue

        half_length = length // 2

        prefix_start = 10**(half_length - 1)
        prefix_end = 10**half_length

        for prefix in range(prefix_start, prefix_end):
            invalid_id = int(str(prefix) + str(prefix))
            if range_start <= invalid_id <= range_end:
                invalid_ids.append(invalid_id)

    return invalid_ids


def main():
    total_sum = 0

    with open("input") as input:
        for chunk in read_chunk(input, sep=',', size=100):
            start, end = chunk.split('-')
            total_sum += sum(get_invalid_ids(start, end))

    print(f"Total sum: {total_sum}")


if __name__ == "__main__":
    main()