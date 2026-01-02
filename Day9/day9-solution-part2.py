class Point:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

class Rectangle:
    def __init__(self, point1: Point, point2: Point):
        self.topLeft = Point(min(point1.x, point2.x), min(point1.y, point2.y))
        self.topRight = Point(max(point1.x, point2.x), min(point1.y, point2.y))
        self.bottomLeft = Point(min(point1.x, point2.x), max(point1.y, point2.y))
        self.bottomRight = Point(max(point1.x, point2.x), max(point1.y, point2.y))

    def lineThroughRectangle(self, point1, point2):
        lineThroughRectangle = False

        #Check vertically
        if point1.x > self.topLeft.x and point1.x < self.topRight.x and point1.x == point2.x:
            if point1.y <= self.topLeft.y and point2.y > self.topLeft.y:
                lineThroughRectangle = True
            elif point1.y >= self.bottomLeft.y and point2.y < self.bottomLeft.y:
                lineThroughRectangle = True
            elif point1.y > self.topLeft.y and point1.y < self.bottomLeft.y:
                lineThroughRectangle = True

        #Check horizontally
        if point1.y > self.topLeft.y and point1.y < self.bottomLeft.y and point1.y == point2.y:
            if point1.x <= self.topLeft.x and point2.x > self.topLeft.x:
                lineThroughRectangle = True
            elif point1.x >= self.topRight.x and point2.x < self.topRight.x:
                lineThroughRectangle = True
            elif point1.x > self.topLeft.x and point1.x < self.topRight.x:
                lineThroughRectangle = True

        return lineThroughRectangle

    def onlyRedGreenPoints(self, points):
        topLeftInside = False
        topRightInside = False
        bottomLeftInside = False
        bottomRightInside = False

        hasLineThroughRectangle = False
        
        for index in range(len(points)):
            point = points[index]
            if point.x <= self.topLeft.x and point.y <= self.topLeft.y:
                topLeftInside = True
            elif point.x >= self.topRight.x and point.y <= self.topRight.y:
                topRightInside = True
            elif point.x <= self.bottomLeft.x and point.y >= self.bottomLeft.y:
                bottomLeftInside = True
            elif point.x >= self.bottomRight.x and point.y >= self.bottomRight.y:
                bottomRightInside = True     

            #If the next point is only 1 unit away, it might be fine. Check that if this doesn't work.
            previousPoint = points[index - 1] if index > 0 else points[len(points) - 1]
            nextPoint = points[index + 1] if index < len(points) - 1 else points[0]
            hasLineThroughRectangle = self.lineThroughRectangle(previousPoint, point) or self.lineThroughRectangle(point, nextPoint)

            if hasLineThroughRectangle:
                break

        return topLeftInside and topRightInside and bottomLeftInside and bottomRightInside and not hasLineThroughRectangle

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
            rectangle = Rectangle(startPoint, point)
            if rectangle.onlyRedGreenPoints(points):
                pointPairs.append(PointPair(startPoint, point, calculateArea(startPoint, point)))
        skip += 1

    pointPairs.sort(key=lambda pair: pair.area, reverse=True)
    print(f"{pointPairs[0].point1.x},{pointPairs[0].point1.y} to {pointPairs[0].point2.x},{pointPairs[0].point2.y}")
    print(f"Largest area: {pointPairs[0].area}")