
def parse_data(input):
    for line in input:
        target, *switches, joltage = line.strip().split(' ')
        target = tuple(ch == '#' for ch in target.lstrip('[').rstrip(']'))
        switches = [
            tuple(map(int, switch.lstrip('(').rstrip(')').split(','))) for switch in switches
        ]
        joltage = tuple(map(int, joltage.lstrip('{').rstrip('}').split(',')))

        yield target, switches, joltage