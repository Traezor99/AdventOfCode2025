def solve(numbers: list, operation):
    if operation == "+":
        return sum(numbers)
    elif operation == "*":
        product = 1
        for number in numbers:
            product *= number
        return product
    else:
        raise ValueError("Unsupported operation")

def readColumn(lines, index):
    values = []
    
    for i in range(len(lines)):
        values.append(lines[i][index] if index < len(lines[i]) else " ")

    return values

total = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day6\\Input.txt", mode="r") as file:
    lines = file.readlines()

    operatorIndex = len(lines) - 1
    maxLineLength = max([len(line) for line in lines])

    index = 0
    numbers = []
    operation = ""
    while index < maxLineLength:
        column = readColumn(lines, index)
        possibleOperation = column.pop()
        if possibleOperation != " ":
            operation = possibleOperation

        numberStr = str.join("", column).replace(" ", "").replace("\n", "")
        if numberStr != "":
            numbers.append(int(numberStr))
        else:
            total += solve(numbers, operation)
            numbers = []
            operation = ""

        index += 1    

print(f"Total: {total}")