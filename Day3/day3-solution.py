def part1GetMaxJoltage(bank):
    largestValue = 0
    indexOfLargest = 0

    bankLength = len(bank)
    for i in range(bankLength):
        val = bank[i]
        if val > largestValue and i != bankLength - 1:
            largestValue = val
            indexOfLargest = i

    largestSecondValue = 0
    for i in range(indexOfLargest + 1, bankLength):
        val = bank[i]
        if val > largestSecondValue:
            largestSecondValue = val

    return largestValue * 10 + largestSecondValue

def getMaxJoltage(bank, maxSize = 12, startIndex = 0):
    if maxSize == 0 or startIndex >= len(bank):
        return 0

    largestValue = 0
    indexOfLargest = 0

    bankLength = len(bank)
    for i in range(startIndex, bankLength):
        val = bank[i]
        if val > largestValue and i < bankLength - (maxSize - 1):
            largestValue = val
            indexOfLargest = i

    return largestValue * pow(10, maxSize - 1) + getMaxJoltage(bank, maxSize - 1, indexOfLargest + 1)

totalJoltage = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day3\\Input.txt", mode="r") as file:
    for fileLine in file:
        line = fileLine.strip()
        batteryBank = list(map(int, line))
        print(batteryBank)
        maxJoltage = getMaxJoltage(batteryBank)
        print(f"Max joltage for bank: {maxJoltage}")
        totalJoltage += maxJoltage

print(f"Total joltage from all banks: {totalJoltage}")