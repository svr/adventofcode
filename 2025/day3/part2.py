def main():
    target_length = 12
    total = 0
    with open("input") as input_file:
        for line in input_file:
            digits = line.strip()
            num_skips = len(digits) - target_length

            target_digits = []
            current_index = 0

            while len(target_digits) < target_length:
                next_digit = max(digits[current_index:current_index + num_skips + 1])

                while digits[current_index] != next_digit:
                    current_index += 1
                    num_skips -= 1

                current_index += 1
                target_digits.append(next_digit)


            value = int(''.join(target_digits))
            total += value

    print(f"Total: {total}")

if __name__ == "__main__":
    main()