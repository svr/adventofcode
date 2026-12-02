from functools import cmp_to_key
from utils import get_distance

def compare(position1, position2):
    pattern = {char: idx for idx, char in enumerate("roygbv")}
    pattern["r"] = 6

    if pattern[position1] > pattern[position2]:
        return -1
    elif pattern[position1] < pattern[position2]:
        return 1
    else:
        return 0


def main():
    with open("input") as input:
        program = sorted(input.readline().strip(), key=cmp_to_key(compare))
        program = "".join(program)

        distance = get_distance(program, "roygbv")
        print(distance)

if __name__ == "__main__":
    main()