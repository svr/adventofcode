from utils import parse_input, run

def main():
    acc = 2026
    for program in parse_input("input"):
        acc = run(program, acc)

    print(acc)


if __name__ == "__main__":
    main()
