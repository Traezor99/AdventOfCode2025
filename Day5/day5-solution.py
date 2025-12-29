def readRange(line: str):
    parts = line.split("-")
    if len(parts) != 2:
        raise ValueError(f"Invalid range line: {line}")

    start = int(parts[0])
    end = int(parts[1])
    return (start, end)

def isValueInRanges(value: int, ranges: list) -> bool:
    for r in ranges:
        if value >= r[0] and value <= r[1]:
            return True
    return False

totalFreshIngredients = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day5\\Input.txt", mode="r") as file:
    readRanges = True
    ranges = []

    for fileLine in file:
        line = fileLine.strip()

        if line == "":
            readRanges = False
            continue

        if readRanges:
            ranges.append(readRange(line))
            continue
        
        if isValueInRanges(int(line), ranges):
            totalFreshIngredients += 1


print(f"Total fresh ingredients: {totalFreshIngredients}")