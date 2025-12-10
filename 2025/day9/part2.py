from  utils import read_points, get_area

def edge_intersects(x1, y1, x2, y2, rx1, ry1, rx2, ry2):
    # Horizontal line
    if y1 == y2:
        if ry1 < y1 < ry2:
            if max(x1, x2) > rx1 and min(x1, x2) < rx2:
                return True

    # Vertical line
    elif x1 == x2:
        if rx1 < x1 < rx2:
            if max(y1, y2) > ry1 and min(y1, y2) < ry2:
                return True

    return False


def point_in_poly(x: int, y: int, points):
    in_bounds = False

    for i1 in range(len(points)):
        i2 = (i1 + 1) % len(points)

        x1, y1 = points[i1]
        x2, y2 = points[i2]

        # # Check if point lies exactly on a polygon edge
        if (x == x1 and x == x2 and min(y1, y2) <= y <= max(y1, y2)) or (y == y1  and y == y2 and min(x1, x2) <= x <= max(x1, x2)):
            return True

        # Ray casting
        if ((y1 > y) != (y2 > y)) and (x < (x2 - x1) * (y - y1) / (y2 - y1) + x1):
            in_bounds = not in_bounds

    return in_bounds

def is_valid(x1, y1, x2, y2, points):
    # Normalize coordinates so x1<x2 and y1<y2
    if x1 > x2: x1, x2 = x2, x1
    if y1 > y2: y1, y2 = y2, y1

    # Corners must be inside polygon
    for x, y in ((x1,y1), (x2,y1), (x1,y2), (x2,y2)):
        if not point_in_poly(x, y, points):
            return False

    # No polygon edge intersects rectangle
    for i1 in range(len(points)):
        i2 = (i1 + 1) % len(points)

        ex1, ey1 = points[i1]
        ex2, ey2 = points[i2]

        if edge_intersects(ex1, ey1, ex2, ey2, x1, y1, x2, y2):
            return False

    return True


def main():
    total = 0
    with open("input") as input:
        points = read_points(input)
        for i in range(len(points)):
            for j in range(i + 1, len(points)):
                d = get_area(points[i], points[j])
                if d > total and is_valid(points[i][0], points[i][1], points[j][0], points[j][1], points):
                    total = d
        print(f"Total: {total}")

if __name__ == "__main__":
    main()