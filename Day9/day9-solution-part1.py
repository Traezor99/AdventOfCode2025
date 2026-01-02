class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

class PointPair:
    def __init__(self, point1: Point, point2: Point, area: int):
        self.point1 = point1
        self.point2 = point2
        self.area = area

def calculateArea(p1, p2):
    x = abs(p1.x - p2.x) + 1
    y = abs(p1.y - p2.y) + 1
    return x * y

def parseInputLine(line: str):
    coords = list(map(int, line.strip().split(",")))
    return Point(coords[0], coords[1])


with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day9\\Input.txt", mode="r") as file:
    points = list(map(parseInputLine, file.readlines()))

    pointPairs = []
    skip = 0
    while skip < len(points) - 1:
        startPoint = points[skip]
        for point in points[skip + 1:]:
            pointPairs.append(PointPair(startPoint, point, calculateArea(startPoint, point)))
        skip += 1

    pointPairs.sort(key=lambda pair: pair.area, reverse=True)
    print(f"Largest area: {pointPairs[0].area}")