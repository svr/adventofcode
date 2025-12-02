from utils import read_chunk

def get_invalid_ids(start: str, end: str):
    invalid_ids = set()

    range_start = int(start)
    range_end = int(end)

    for length in range(len(start), len(end) + 1):
        low_bound = 10 ** (length - 1)
        high_bound = 10 ** length

        # Loop over all possible block lengths that divide `length`
        for block_len in range(1, length // 2 + 1):
            if length % block_len != 0:
                continue

            repeats = length // block_len
            if repeats < 2:
                continue  # block must repeat at least twice

            # Generate all possible block values of size `block_len`
            start_block = 10 ** (block_len - 1)
            end_block = 10 ** block_len

            for block_value in range(start_block, end_block):
                repeated = str(block_value) * repeats
                # Skip if the repeated pattern is outside the allowed length (leading zeros etc.)
                if len(repeated) != length:
                    continue

                invalid_id = int(repeated)
                if range_start <= invalid_id <= range_end:
                    invalid_ids.add(invalid_id)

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