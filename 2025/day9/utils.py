def read_points(input):
    points = []
    for row in input:
        points.append(tuple(map(int, row.strip().split(','))))
    return points

def get_area(point1, point2):
    return (1 + abs(point1[0] - point2[0])) * (1 + abs(point1[1] - point2[1]))