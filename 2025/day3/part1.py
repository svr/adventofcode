def main():
    total = 0
    with open("input") as input:
        for line in input:
            digits = line.strip()
            first_max = digits[-2]
            second_max = digits[-1]
            for i in range(len(digits) - 3, -1, -1):
                digit = digits[i]
                if digit >= first_max:
                    second_max = max(first_max, second_max)
                    first_max = digit

            value = int(first_max + second_max)
            total += value

    print(f"Total: {total}")

if __name__ == "__main__":
    main()