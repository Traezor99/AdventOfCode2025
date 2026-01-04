def parseInputLine(line: str):
    line = line.strip()
    items = line.split(": ")
    deviceName = items[0]
    outputs = items[1].split()
    return (deviceName, outputs)

cache = dict()

def possiblePaths(deviceName, devices, foundDac=False, foundFft=False):
    cached = cache.get((deviceName, foundDac, foundFft))
    if cached is not None:
        return cached

    if deviceName == "out":
        if foundDac and foundFft:
            return 1
        return 0
    
    totalPaths = 0
    for output in devices[deviceName]:
        if not foundDac and output == "dac":
            totalPaths += possiblePaths(output, devices, True, foundFft)
        elif not foundFft and output == "fft":
            totalPaths += possiblePaths(output, devices, foundDac, True)
        else:
            totalPaths += possiblePaths(output, devices, foundDac, foundFft)

    cache[(deviceName, foundDac, foundFft)] = totalPaths
    return totalPaths

with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day11\\Input.txt", mode="r") as file:
    devices = dict()
    
    for fileLine in file:
        deviceName, outputs = parseInputLine(fileLine)
        devices[deviceName] = outputs

    totalPaths = possiblePaths("svr", devices)
    print(f"Total possible paths to 'out' that include 'dac' and 'fft': {totalPaths}")