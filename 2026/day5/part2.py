from utils import apply, step

def main():
    buttons = []
    with open("input") as input:
        for button in input.readline().split():
            buttons.append(button.strip('[]'))

    reached = {0}
    frontier = {0}
    while frontier:
        new = set()
        for state in frontier:
            for button in buttons:
                result = step(button, state)
                if result not in reached:
                    new.add(result)
        reached |= new
        frontier = new

    print(sum(reached))


if __name__ == "__main__":
    main()