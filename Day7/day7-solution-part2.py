lines = []
cache = dict()

def processTimelines(currentBeamIndex, lineNumber):   
    cached = cache.get((currentBeamIndex, lineNumber))
    if cached is not None:
        return cached
    
    if lineNumber >= len(lines):
        return 1
    
    if lines[lineNumber][currentBeamIndex] == "^":
        leftPaths = processTimelines(currentBeamIndex - 1, lineNumber + 1)
        rightPaths = processTimelines(currentBeamIndex + 1, lineNumber + 1)
        cache[(currentBeamIndex, lineNumber)] = leftPaths + rightPaths
        return leftPaths + rightPaths
    
    val = processTimelines(currentBeamIndex, lineNumber + 1)
    cache[(currentBeamIndex, lineNumber)] = val
    return val

with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day7\\Input.txt", mode="r") as file:
    lines = list(map(str.strip, file.readlines()))
    
    beamStart = lines[0].find("S")
    totalPaths = processTimelines(beamStart, 1)
    print(f"Total timelines: {totalPaths}")