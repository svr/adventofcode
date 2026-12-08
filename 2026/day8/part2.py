from utils import parse_input, get_password

def main():
    config = parse_input("input")
    start = int(config['Password start']) - 1 + 100000000000000
    length = int(config['Password length'])
    print(get_password(config['Seed'], start, length))

if __name__ == "__main__":
    main()