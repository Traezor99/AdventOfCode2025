def mapToDial(number):
    passedZeroCount = 0
    
    while number < 0:
        number += 100
        passedZeroCount += 1
    while number >= 100:
        number -= 100
        passedZeroCount += 1

    return (number, passedZeroCount)
    
currentNumber = 50
zeroCount = 0

with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day1\\Input.txt", mode="r") as file:
    for fileLine in file:
        line = fileLine.strip()
        amount = int(line[1:])
        if line.startswith("L"):
            if currentNumber == 0: #If starting from zero and subtracting, mapToDial will return an extra zero hit
                zeroCount -= 1
            currentNumber -= amount

            if currentNumber != 0 and currentNumber % 100 == 0: #If the current number is a multiple of 100 (but not zero), mapToDial will miss a zero hit
                zeroCount += 1
        elif line.startswith("R"):
            currentNumber += amount
        
        if currentNumber == 0:
            zeroCount += 1

        currentNumber, passedZeroCount = mapToDial(currentNumber)
        zeroCount += passedZeroCount

print(f"Final dial number: {currentNumber}")
print(f"Number of times dial hit zero: {zeroCount}")