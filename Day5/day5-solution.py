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

def combineRanges(ranges):
    combinedRanges = sorted(ranges, key=lambda x: x[0])

    index = 1
    keepCombining = True

    while keepCombining:
        previousRange = combinedRanges[index - 1]
        currentRange = combinedRanges[index]

        if previousRange[1] >= currentRange[0] - 1:
            newRange = (previousRange[0], max(previousRange[1], currentRange[1]))
            combinedRanges[index - 1] = newRange
            combinedRanges.pop(index)
        else:
            index += 1

        if index >= len(combinedRanges):
            keepCombining = False

    return combinedRanges

totalPossibleFreshIngredients = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day5\\Input.txt", mode="r") as file:
    readRanges = True
    ranges = []

    for fileLine in file:
        line = fileLine.strip()

        if line == "":
            readRanges = False
            break

        if readRanges:
            ranges.append(readRange(line))

    combinedRanges = combineRanges(ranges)
    print(f"Combined Ranges: {combinedRanges}")

    for combinedRange in combinedRanges:
        totalPossibleFreshIngredients += (combinedRange[1] - combinedRange[0] + 1)

print(f"Total possible fresh ingredients: {totalPossibleFreshIngredients}")