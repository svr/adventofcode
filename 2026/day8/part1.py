from utils import parse_input, get_seed

def main():
    config = parse_input("input")
    start = int(config['Password start']) - 1
    length = int(config['Password length'])
    seed = get_seed(config['Seed'], start + length)
    password = seed[start:start+length]
    print(password)

if __name__ == "__main__":
    main()
