def rollsNearCurrentOnLine(line: str) -> int:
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

totalAccessibleRolls = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day4\\Input.txt", mode="r") as file:
    lines = list(map(str.strip, file.readlines()))

    for i in range(len(lines)):
        line = lines[i]
        lineAbove = lines[i - 1] if i > 0 else None
        lineBelow = lines[i + 1] if i < len(lines) - 1 else None
        print(f"Line {i}: {line}")
        
        for j in range(len(line)):
            rollsAroundCurrent = 0
            currentChar = line[j]
            if currentChar == '.':
                continue
            if currentChar != '@':
                raise ValueError(f"Unexpected character '{currentChar}' at line {i}, position {j}")

            previousChar = line[j - 1] if j > 0 else None
            if previousChar == '@':
                rollsAroundCurrent += 1

            nextChar = line[j + 1] if j < len(line) - 1 else None
            if nextChar == '@':
                rollsAroundCurrent += 1

            rollsAroundCurrent += rollsNearCurrentOnLine(lineAbove)
            rollsAroundCurrent += rollsNearCurrentOnLine(lineBelow)

            if rollsAroundCurrent < 4:
                totalAccessibleRolls += 1 

print(f"Total accessible rolls: {totalAccessibleRolls}")