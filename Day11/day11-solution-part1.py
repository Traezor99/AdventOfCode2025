def parseInputLine(line: str):
    line = line.strip()
    items = line.split(": ")
    deviceName = items[0]
    outputs = items[1].split()
    return (deviceName, outputs)
    
def possiblePaths(deviceName, devices):
    if deviceName == "out":
        return 1
    
    totalPaths = 0
    for output in devices[deviceName]:
        totalPaths += possiblePaths(output, devices)

    return totalPaths

totalButtonPresses = 0
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day11\\Input.txt", mode="r") as file:
    devices = dict()
    
    for fileLine in file:
        deviceName, outputs = parseInputLine(fileLine)
        devices[deviceName] = outputs

    totalPaths = possiblePaths("you", devices)
    print(f"Total possible paths to 'out': {totalPaths}")