import re
import math

class Tree:
    def __init__(self, area: int, presents: list[int]):
        self.area = area
        self.presents = presents

class Present:
    def __init__(self, shape: list[list[bool]]):
        self.shape = shape
        width = len(shape)
        height = len(shape[-1])
        self.area = width * height

    def addRowToShape(self, row):
        self.shape.append(row)
        width = len(self.shape)
        height = len(self.shape[-1])
        self.area = width * height


with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day12\\Input.txt", mode="r") as file:
    shapes = list[Present]()
    trees = list[Tree]()

    shapeIndex = 0
    parseShape = False
    parseTrees = False
    for fileLine in file:
        line = fileLine.strip()

        if not parseTrees:
            if parseShape:
                if line == "":
                    parseShape = False
                    continue

                shapeRow = [True if c == '#' else False for c in line]
                if len(shapes) <= shapeIndex:
                    shapes.insert(shapeIndex, Present([shapeRow]))
                else:
                    present = shapes[shapeIndex]
                    present.addRowToShape(shapeRow)
                continue

            matches = re.search(r"^\d:$", line)
            if matches:
                shapeIndex = int(line[:-1])
                parseShape = True
                continue

        parseTrees = True    
        parts = line.split(": ")
        area =  math.prod(map(int, parts[0].split("x")))
        presents = list(map(int, parts[1].split()))
        trees.append(Tree(area, presents))

    numberTreesFit = 0
    for tree in trees:
        totalPresentArea = 0
        for i in range(len(tree.presents)):
            totalPresentArea += shapes[i].area * tree.presents[i]
        
        if totalPresentArea <= tree.area:
            numberTreesFit += 1

    print(f"Number of trees that fit: {numberTreesFit}")
