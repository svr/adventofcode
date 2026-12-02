def get_distance(program, pattern):
    positions = {char: idx for idx, char in enumerate(pattern)}
    n = len(pattern)

    distance = 0
    current_char = "r"
    for next_char in program:
        current_pos = positions[current_char]
        next_pos = positions[next_char]
        if next_pos > current_pos:
            steps = next_pos - current_pos
        else:
            steps = n - current_pos + next_pos

        distance += steps
        current_char = next_char

    return distance
