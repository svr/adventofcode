from utils import get_distance

def main():
    with open("input") as input:
        program = input.readline()
        distance = get_distance(program, "roygbv")
        print(distance)

if __name__ == "__main__":
    main()