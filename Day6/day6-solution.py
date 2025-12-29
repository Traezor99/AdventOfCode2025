class Problem:
    def __init__(self, numbers, operation):
        self.numbers = numbers
        self.operation = operation

    def solve(self):
        if self.operation == "+":
            return sum(self.numbers)
        elif self.operation == "*":
            product = 1
            for number in self.numbers:
                product *= number
            return product
        else:
            raise ValueError("Unsupported operation")
        
def solve(numberLines: list, index):
    numbers = []

    for i in range(len(numberLines)):
        numbers.append(numberLines[i][index])

    operation = numbers.pop()
    if operation == "+":
        return sum(numbers)
    elif operation == "*":
        product = 1
        for number in numbers:
            product *= number
        return product
    else:
        raise ValueError("Unsupported operation")

total = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day6\\Input.txt", mode="r") as file:
    lines = list(map(str.strip, file.readlines()))

    index = 0
    numberLines = []
    for line in lines:
        if index == len(lines) - 1:
            numberLines.append(line.split())
            break

        numbers = [int(x) for x in line.split() if x.isdigit()]
        numberLines.append(numbers)
        index += 1

    for i in range(len(numberLines[0])):
        total += solve(numberLines, i)

print(f"Total: {total}")