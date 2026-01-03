from z3 import *

def parseJoltageConfig(configStr: str):
    lightConfig = []
    configStr = configStr.removeprefix("{").removesuffix("}") 
    return list(map(int, configStr.split(',')))

def parseButtonConfig(configStr: str):
    configStr = configStr.removeprefix("(").removesuffix(")") 
    return set(map(int, configStr.split(',')))

def parseInputLine(line: str):
    items = line.strip().split()
    joltageConfig = parseJoltageConfig(items.pop())
    buttonConfigs = list(map(parseButtonConfig, items[1:]))

    return (joltageConfig, buttonConfigs)

def getButtonIndexesForJoltage(joltageIndex, buttonConfigs):
    indexes = []
    for buttonIndex in range(len(buttonConfigs)):
        if joltageIndex in buttonConfigs[buttonIndex]:
            indexes.append(buttonIndex)
    return indexes

totalButtonPresses = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day10\\Input.txt", mode="r") as file:
    for fileLine in file:
        joltageConfig, buttonConfigs = parseInputLine(fileLine)

        opt = Optimize()
        variables = []
        for index in range(len(buttonConfigs)):
            x = Int("x" + str(index))
            opt.add(x >= 0)
            variables.append(x)

        for joltageIndex in range(len(joltageConfig)):
            buttonIndexes = getButtonIndexesForJoltage(joltageIndex, buttonConfigs)
            opt.add(Sum([variables[i] for i in buttonIndexes]) == joltageConfig[joltageIndex])

        opt.minimize(Sum(variables))

        if opt.check() == sat:
            model = opt.model()
            totalPressesForLine = model.eval(Sum(variables)).as_long()
            print(totalPressesForLine)
            totalButtonPresses += totalPressesForLine
    
print(f"Total button presses: {totalButtonPresses}")