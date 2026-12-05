from utils import apply

def main():
    buttons = []
    with open("input") as input:
        for button in input.readline().split():
            buttons.append(button.strip('[]'))

    reached = {0}
    for _ in range(3):
        new = set()
        for state in reached:
            for button in buttons:
                new.add(apply(button, state))
        reached |= new

    print(sum(reached))


if __name__ == "__main__":
    main()