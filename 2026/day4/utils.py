def count_instructions(code):
    for p in range(1, len(code) + 1):
        seen = [None] * p
        good = True

        for i, char in enumerate(code):
            if char == "?":
                continue
            pos = i % p
            if seen[pos] is not None and seen[pos] != char:
                good = False
                break
            seen[pos] = char

        if good:
            return p

    return len(code)
