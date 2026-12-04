from utils import count_instructions

def main():
    total_instructions = 0
    with open("input") as input:
        for code in input:
            total_instructions += count_instructions(code.strip())

    print(total_instructions)

if __name__ == "__main__":
    main()