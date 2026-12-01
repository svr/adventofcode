from collections import defaultdict

def main():
    counts = defaultdict(int)
    with open("input") as input:
        for line in input:
            num = int(line.strip())
            counts[num] += 1

    most_common = sorted(
        counts.items(),
        key=lambda x: (-x[1], x[0])
    )

    print(most_common[0][0] * most_common[1][0] * most_common[2][0])

if __name__ == "__main__":
    main()