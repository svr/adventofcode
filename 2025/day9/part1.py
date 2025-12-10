from  utils import read_points, get_area

def main():
    total = 0
    with open("input") as input:
        points = read_points(input)
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                d = get_area(points[i], points[j])
                total = max(total, d)

        print(f"Total: {total}")

if __name__ == "__main__":
    main()