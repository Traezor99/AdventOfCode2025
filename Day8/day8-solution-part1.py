class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __eq__(self, other):
        if isinstance(other, Point):
            return self.x == other.x and self.y == other.y and self.z == other.z
        return False

class PointPair:
    def __init__(self, point1: Point, point2: Point, distanceSquared: int):
        self.point1 = point1
        self.point2 = point2
        self.distanceSquared = distanceSquared

class Circuit:
    def __init__(self):
        self.points = []

    def addPoint(self, point: Point):
        self.points.append(point)

    def containsPoint(self, point: Point):
        return point in self.points
    
    def combineWith(self, otherCircuit):
        for point in otherCircuit.points:
            if point not in self.points:
                self.addPoint(point)

def calculateDistanceSquared(p1: Point, p2: Point):
    return (p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2 + (p1.z - p2.z) ** 2

def parseInputLine(line: str):
    coords = list(map(int, line.strip().split(",")))
    return Point(coords[0], coords[1], coords[2])


with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day8\\Input.txt", mode="r") as file:
    points = list(map(parseInputLine, file.readlines()))

    pointPairs = []
    skip = 0
    while skip < len(points) - 1:
        startPoint = points[skip]
        for point in points[skip + 1:]:
            pointPairs.append(PointPair(startPoint, point, calculateDistanceSquared(startPoint, point)))
        skip += 1

    pointPairs.sort(key=lambda pair: pair.distanceSquared)

    circuits = list[Circuit]()
    index = 0
    while index < 1000:
        pair = pointPairs[index]
        
        relevantCircuits = list[Circuit]()
        for circuit in circuits:
            containsPoint1 = circuit.containsPoint(pair.point1)
            containsPoint2 = circuit.containsPoint(pair.point2)

            if containsPoint1 and containsPoint2:
                relevantCircuits.append(circuit)
            elif containsPoint1:
                circuit.addPoint(pair.point2)
                relevantCircuits.append(circuit)
            elif containsPoint2:
                circuit.addPoint(pair.point1)
                relevantCircuits.append(circuit)

        if len(relevantCircuits) > 1:
            mainCircuit = relevantCircuits[0]
            for otherCircuit in relevantCircuits[1:]:
                mainCircuit.combineWith(otherCircuit)
                circuits.remove(otherCircuit)
        elif len(relevantCircuits) == 0:
            circuit = Circuit()
            circuit.addPoint(pair.point1)
            circuit.addPoint(pair.point2)
            circuits.append(circuit)      

        index += 1

    circuits.sort(key=lambda c: len(c.points), reverse=True)
    productOfThreeLargest = len(circuits[0].points) * len(circuits[1].points) * len(circuits[2].points)
    print(f"Product of sizes of three largest circuits: {productOfThreeLargest}")