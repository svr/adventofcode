
def main(): 
    password = 0
    position = 50
    circle = 100
    with open("input") as input:
        for line in input:
            count = int(line[1:].strip())

            if line[0] == "L":
                count = -1 * count

            position = (position + count) % circle

            if position == 0:
                password += 1


    print(f"Password: {password}")

if __name__ == "__main__":
    main()