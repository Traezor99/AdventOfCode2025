timesSplit = 0
beams = set()
with open("C:\\Users\\petro\\Documents\\Python\\AdventOfCode2025\\Day7\\Input.txt", mode="r") as file:
    firstLine = True
    
    for fileLine in file:
        line = fileLine.strip()

        if firstLine:
            beams.add(line.find("S"))
            firstLine = False
            continue

        beamsList = list(beams)
        for beam in beamsList:
            if line[beam] == "^":
                beams.remove(beam)
                beams.add(beam - 1)
                beams.add(beam + 1)
                timesSplit += 1
                

print(f"Times beams split: {timesSplit}")