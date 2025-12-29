def rollsNearCurrentOnLine(line, j) -> int:
    rollsAroundCurrent = 0
    if line:
        currentChar = line[j]
        if currentChar == '@':
            rollsAroundCurrent += 1

        previousChar = line[j - 1] if j > 0 else None
        if previousChar == '@':
            rollsAroundCurrent += 1

        nextChar = line[j + 1] if j < len(line) - 1 else None
        if nextChar == '@':
            rollsAroundCurrent += 1

    return rollsAroundCurrent

def getAccessibleRolls(lines: list) -> int:
    accessibleRolls = 0
    
    for i in range(len(lines)):
        line = lines[i]
        lineAbove = lines[i - 1] if i > 0 else None
        lineBelow = lines[i + 1] if i < len(lines) - 1 else None
        print(f"Line {i}: {line}")
        
        for j in range(len(line)):
            rollsAroundCurrent = 0
            currentChar = line[j]
            if currentChar == '.' or currentChar == 'x':
                continue
            if currentChar != '@':
                raise ValueError(f"Unexpected character '{currentChar}' at line {i}, position {j}")

            previousChar = line[j - 1] if j > 0 else None
            if previousChar == '@':
                rollsAroundCurrent += 1

            nextChar = line[j + 1] if j < len(line) - 1 else None
            if nextChar == '@':
                rollsAroundCurrent += 1

            rollsAroundCurrent += rollsNearCurrentOnLine(lineAbove, j)
            rollsAroundCurrent += rollsNearCurrentOnLine(lineBelow, j)

            if rollsAroundCurrent < 4:
                accessibleRolls += 1
                line[j] = 'x' #Remove the roll

    return accessibleRolls

def stripAndMakeCharList(line: str) -> list:
    line = line.strip()
    return list(line)

totalAccessibleRolls = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day4\\Input.txt", mode="r") as file:
    lines = list(map(stripAndMakeCharList, file.readlines()))

    lookForRolls = True

    while lookForRolls:
        accessibleRolls = getAccessibleRolls(lines)
        totalAccessibleRolls += accessibleRolls

        print(f"Accessible rolls found this pass: {accessibleRolls}")

        if accessibleRolls == 0:
            lookForRolls = False

print(f"Total accessible rolls: {totalAccessibleRolls}")