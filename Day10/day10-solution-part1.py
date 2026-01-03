def parseLightConfig(configStr: str):
    lightConfig = []
    configStr = configStr.removeprefix("[").removesuffix("]") 
    for c in configStr:
        if c == '.':
            lightConfig.append(False)
        elif c == '#':
            lightConfig.append(True)
        else:
            raise ValueError("Invalid character in light configuration: " + c)
        
    return lightConfig

def parseButtonConfig(configStr: str):
    configStr = configStr.removeprefix("(").removesuffix(")") 
    return list(map(int, configStr.split(',')))

def applyButtonPress(lightConfig, buttonConfig):
    for index in buttonConfig:
        lightConfig[index] = not lightConfig[index]

def parseInputLine(line: str):
    items = line.strip().split()
    items.pop() #Remove the joltage configuration at the end

    lightConfig = parseLightConfig(items[0])
    buttonConfigs = list(map(parseButtonConfig, items[1:]))

    return (lightConfig, buttonConfigs)

def hasCorrectConfiguration(lightConfig, testConfig, buttonConfigs, pressCount):
    if pressCount == 1:
        for buttonConfig in buttonConfigs:
            currentTestConfig = testConfig.copy()
            applyButtonPress(currentTestConfig, buttonConfig)
            if currentTestConfig == lightConfig:
                return True
        return False
    
    for index in range(len(buttonConfigs)):
        buttonConfig = buttonConfigs[index]
        currentTestConfig = testConfig.copy()
        applyButtonPress(currentTestConfig, buttonConfig)
        if hasCorrectConfiguration(lightConfig, currentTestConfig, buttonConfigs[index + 1:], pressCount - 1):
            return True
    
    return False

totalButtonPresses = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day10\\Input.txt", mode="r") as file:
    for fileLine in file:
        lightConfig, buttonConfigs = parseInputLine(fileLine)

        for pressCount in range(1, len(buttonConfigs) + 1):
            testConfig = [False] * len(lightConfig)
            if hasCorrectConfiguration(lightConfig, testConfig, buttonConfigs, pressCount):
                totalButtonPresses += pressCount
                break
    
print(f"Total button presses: {totalButtonPresses}")