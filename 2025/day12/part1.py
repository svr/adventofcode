def parse_data(input):
    present_sizes = []
    size = 0
    for line in input:
        line = line.strip()
        if line.rstrip(':').isnumeric():
            while present := next(input).strip():
                for ch in present:
                    if ch == '#':
                        size += 1
            present_sizes.append(size)
            size = 0
            if len(present_sizes) >= 6:
                yield tuple(present_sizes)
                break

    yield from parse_regions(input)


def parse_regions(input):
    for line in input:
        region, *presents = line.strip().split(' ')
        region = tuple(map(int, region.rstrip(':').split('x')))
        presents = tuple(map(int, presents))

        yield region, presents


def main():
    total = 0
    with open("input") as input:
        data = parse_data(input)
        present_sizes = next(data)

        for (x, y), presents in data:
            region_size = x * y
            required_region = sum(present_sizes[num]*count for num, count in enumerate(presents))
            if region_size >= required_region:
                total += 1

        print(f"Total: {total}")

if __name__ == "__main__":
    main()