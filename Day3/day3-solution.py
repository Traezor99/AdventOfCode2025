def getMaxJoltage(bank):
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