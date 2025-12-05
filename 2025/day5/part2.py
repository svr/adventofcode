from utils import read_ranges

def main():
    total = 0

    with open("input") as input:
        for start, end in read_ranges(input):
            total += end - start + 1
    print(f"Total: {total}")

if __name__ == "__main__":
    main()