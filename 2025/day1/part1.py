
def main(): 
    password = 0
    position = 50
    circle = 100
    with open("input") as input:
        for line in input:
            line = line.strip() 
            direction = line[0]
            count = int(line[1:])

            if direction == "L":
                count = -1 * count

            position = (position + count) % circle

            if position == 0:
                password += 1


    print(f"Password: {password}")

if __name__ == "__main__":
    main()