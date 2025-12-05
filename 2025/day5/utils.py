def read_ranges(input):
    raw_ranges = []

    while (line := input.readline().strip()) != "":
        start, end = map(int, line.split("-"))
        raw_ranges.append((start, end))
    
    raw_ranges.sort(key=lambda range: range[0])
    ranges = []
    prev = None
    for start, end in raw_ranges:
        if prev is not None and start <= prev[1]:
            prev[1] = max(prev[1], end)
        else:
            prev = [start, end]
            ranges.append(prev)

    return ranges