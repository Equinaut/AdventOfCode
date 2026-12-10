shapeConnections = {
#         L, R, U, D
    "|": (0, 0, 1, 1),
    "-": (1, 1, 0, 0),
    "F": (0, 1, 0, 1),
    "7": (1, 0, 0, 1),
    "L": (0, 1, 1, 0),
    "J": (1, 0, 1, 0),
}
characterPrintTime = { "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13 }
offsetDirections = [(-1, 0, 0), (1, 0, 1), (0, -1, 2), (0, 1, 3)]
L, R, U, D = (0, 1, 2, 3)

def solvePart1(grid):
    prev = -1

    blanks = []
    for y in range(0, len(grid)):
        for x in range(0, len(grid)):
            if grid[y][x] == ".": 
                blanks.append((x, y))

    while True:
        printTime = sum(characterPrintTime.get(grid[y][x], 0) * (1 + (x * 1000) + y) for y in range(0, len(grid)) for x in range(0, len(grid[0])))
        if printTime == prev: break

        prev = printTime
        newBlanks = []
        for x, y in blanks:
            conns = [1, 1, 1, 1]
            for (xOff, yOff, d) in offsetDirections:
                if (y + yOff >= 0 and y + yOff < len(grid) and x + xOff >= 0 and x + xOff < len(grid[0])):
                    if grid[y + yOff][x + xOff] == ".": continue
                    if grid[y + yOff][x + xOff] == "#": 
                        conns[d] = 0
                        continue
                    conns[d] = shapeConnections[grid[y + yOff][x + xOff]][d ^ 1] * 2
                else: conns[d] = 0
            blockedCount = conns.count(0)
            mustConnectCount = conns.count(2)
            if mustConnectCount > 2: return None
            if blockedCount > 2: grid[y][x] = "#"
            elif blockedCount == 2:
                for (a, b, c) in ((L, U, "F"), (R, U, "7"), (L, D, "L"), (R, D, "J"), (L, R, "|"), (U, D, "-")):
                    if conns[a] == conns[b] == 0: 
                        grid[y][x] = c
                        break
            elif mustConnectCount == 2:                    
                for (a, b, c) in ((R, D, "F"), (L, D, "7"), (R, U, "L"), (L, U, "J"), (L, R, "-"), (U, D, "|")):
                    if conns[a] == conns[b] == 2: 
                        grid[y][x] = c
                        break
            if grid[y][x] == ".": newBlanks.append((x, y))
        blanks = newBlanks
    return grid

def main():
    grid = []
    with open("input.txt") as file:
        for line in file:
            grid.append([])
            for v in line[:-1]: grid[-1].append(v)
    grid = solvePart1(grid)
    return sum(characterPrintTime.get(grid[y][x], 0) * (1 + (x * 1000) + y) for y in range(0, len(grid)) for x in range(0, len(grid[0])))
    
        
if __name__ == "__main__":
    print(f"The answer is {main()}")
