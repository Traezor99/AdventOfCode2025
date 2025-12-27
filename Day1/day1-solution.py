def mapToDial(number):
    while number < 0:
        number += 100
    while number >= 100:
        number -= 100
    return number
    
currentNumber = 50
zeroCount = 0

with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day1\\Input.txt", mode="r") as file:
    for fileLine in file:
        line = fileLine.strip()
        amount = int(line[1:])
        if line.startswith("L"):
            currentNumber -= amount
        elif line.startswith("R"):
            currentNumber += amount
        
        currentNumber = mapToDial(currentNumber)
        if currentNumber == 0:
            zeroCount += 1

print(f"Number of times dial hit zero: {zeroCount}")