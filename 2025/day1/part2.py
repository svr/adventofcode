def main(): 
    password = 0
    position = 50
    circle = 100

    with open("input") as input_file:
        for line in input_file:
            line = line.strip() 
            direction = line[0]
            count = int(line[1:])
      
            if count >= circle:
                rotations, count = divmod(count, circle)
                password += rotations

            if direction == "L":
                count = -count
                if position > 0 and position + count <= 0:
                    password += 1
  
            elif direction == "R":            
                if position + count >= circle:
                    password += 1

            position = (position + count) % circle

    print(f"Password: {password}")


if __name__ == "__main__":
    main()
