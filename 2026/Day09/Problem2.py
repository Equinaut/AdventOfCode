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

def boxDrawS(s):
    s = s.replace("-", "─")
    s = s.replace("|", "│")
    s = s.replace("J", "┘")
    s = s.replace("L", "└")
    s = s.replace("F", "┌")
    s = s.replace("7", "┐")
    return s

# Get solutions to a particular region, making the correct connections to areas outside of the region
def getRegionWays(grid, region, endPoints):
    stack = [tuple()]
    epDict = dict()
    output = []
    for (x, y, d) in endPoints: epDict[x, y] = d

    regionIndex = dict()
    for (i, (x, y)) in enumerate(region): regionIndex[x, y] = i

    while stack:
        current = stack.pop()

        if len(current) >= len(region):
            output.append(current)
        else:
            (x, y) = region[len(current)]
            for s in shapeConnections:
                if (x, y) in epDict and shapeConnections[s][epDict[(x, y)]] != 1: continue

                for (xo, yo, d) in offsetDirections:
                    if (x, y) in epDict and d == epDict[x, y]:
                        if shapeConnections[s][d] != 1: break
                    elif (x + xo >= 0 and x + xo < len(grid[0]) and y + yo >= 0 and y + yo < len(grid)) and (x + xo, y + yo) not in regionIndex:
                        if shapeConnections[s][d] == 1: break
                    elif (x + xo < 0 or x + xo >= len(grid[0]) or y + yo < 0 or y + yo >= len(grid)):
                        if shapeConnections[s][d] == 1: break
                    if (x + xo, y + yo) in regionIndex and regionIndex[(x + xo, y + yo)] < len(current):
                        otherShape = current[regionIndex[(x + xo, y + yo)]]
                        if shapeConnections[s][d] != shapeConnections[otherShape][d ^ 1]: break

                else: stack.append(current + (s,))
    return output

# Detect if there are any loops in a partial grid solution
def detectLoops(grid, blockedSquares, startPos = None):
    visited = set()
    if startPos is None: startPos = ((x, y) for y in range(0, len(grid)) for x in range(0, len(grid[y])))
    for (x, y) in startPos:
        if (x, y) in visited: continue
        if grid[y][x] == "#" or grid[y][x] == ".": continue
        seqLen = 1
        seqSet = set()
        while seqLen < len(grid) * len(grid[0]) - blockedSquares:
            if grid[y][x] == ".": break # Reached a blank square, the current line is not part of a loop

            g = grid[y][x]
            gShapeConnections = shapeConnections[g]
            for (xo, yo, d) in offsetDirections:
                if gShapeConnections[d] == 0: continue # The current square doesn't connect in this direction
                if g == "#": continue # Hits a wall
                if (x + xo, y + yo) in seqSet: continue # Visited this position before (Found a loop)
                seqSet.add((x + xo, y + yo))
                seqLen += 1
                x, y = (x + xo, y + yo)
                break
            else: return True # Found a loop or ran into a dead end
        visited |= seqSet
    return False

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
    blockedSquareCount = sum(1 for y3 in range(0, len(grid)) for x3 in range(0, len(grid[0])) if grid[y3][x3] == "#")

    # Find connected regions of blank areas that need to be completed
    regions = []
    visited = set()
    for y in range(0, len(grid)):
        for x in range(0, len(grid[y])):
            if grid[y][x] != ".": continue
            if (x, y) in visited: continue
            region = set()
            stack = [(x, y)]
            while stack:
                x1, y1 = stack.pop()
                if (x1, y1) in region: continue
                region.add((x1, y1))
                if (x1 - 1 >= 0) and grid[y1][x1 - 1] == ".": stack.append((x1 - 1, y1))
                if (x1 + 1 < len(grid[0])) and grid[y1][x1 + 1] == ".": stack.append((x1 + 1, y1))
                if (y1 - 1 > 0) and grid[y1 - 1][x1] == ".": stack.append((x1, y1 - 1))
                if (y1 + 1 < len(grid)) and grid[y1 + 1][x1] == ".": stack.append((x1, y1 + 1))
            for (x1, y1) in region: visited.add((x1, y1))
            regions.append(tuple(sorted(region)))

    regions.sort(key = len, reverse=True)

    # Find the list of end points for each region (squares within a region that directly connect with a square outside of the region)
    regionEndPoints = dict()
    for regionIndex, region in enumerate(regions):
        endPoints = []
        for (x, y) in region:
            for (xOff, yOff, d) in offsetDirections:
                if x + xOff < 0 or x + xOff >= len(grid[0]): continue
                if y + yOff < 0 or y + yOff >= len(grid): continue
                if grid[y + yOff][x + xOff] not in shapeConnections: continue
                if shapeConnections[grid[y + yOff][x + xOff]][d ^ 1] != 1: continue
                endPoints.append((x, y, d))
        regionEndPoints[regionIndex] = tuple(endPoints)

    # Generate list of regions and number of feasible solutions for each region
    varyRegions = list(r for r in range(0, len(regions)))
    fillWays = [None] * len(regions)
    loopFreeRegionSolutions = set()
    noLoopWays = [len(fillWays[r]) if fillWays[r] is not None else 0 for r in range(0, len(regions))]

    # Repeatedly apply all region solutions for regions with only one feasible solution, then recalculate feasible solutions for other regions
    reduced = True
    while reduced:
        varyRegions.sort(key = lambda r : noLoopWays[r], reverse=True)
        print(len(varyRegions), region)

        reduced = False
        newVaryRegions = []
        for region in varyRegions:
            cycleFreeWays = []
            if fillWays[region] is None: fillWays[region] = getRegionWays(grid, regions[region], regionEndPoints[region])
            endPointSet = set((x, y) for (x, y, d) in regionEndPoints[region])

            newGrid = list(map(list, grid))
            for i, w in enumerate(fillWays[region]):
                for (x2, y2), v in zip(regions[region], w): newGrid[y2][x2] = v

                if not detectLoops(newGrid, blockedSquareCount, endPointSet):
                    cycleFreeWays.append(w)
                    loopFreeRegionSolutions.add((region, i))

            noLoopWays[region] = len(cycleFreeWays)
            fillWays[region] = cycleFreeWays
            if len(cycleFreeWays) == 1:
                grid = list(map(list, grid))
                for (x2, y2), v in zip(regions[region], cycleFreeWays[0]): grid[y2][x2] = v
                grid = tuple(map(tuple, grid))
                reduced = True
            else:
                newVaryRegions.append(region)
        varyRegions = newVaryRegions

    # DFS final solution (Incase there remain any regions with multiple valid options)
    stack = [tuple()]
    while stack:
        current = stack.pop()
        newGrid = list(map(list, grid))
        for i in range(0, len(current)):
            r = varyRegions[i]
            w = fillWays[r][current[i]]
            for (x2, y2), v in zip(regions[r], w): newGrid[y2][x2] = v
        newGrid = tuple(map(tuple, newGrid))

        if detectLoops(newGrid, blockedSquareCount): continue
        if len(current) >= len(varyRegions):
            print(boxDrawS("\n".join("".join(l) for l in newGrid)))
            return sum(characterPrintTime.get(newGrid[y][x], 0) * (1 + (x * 1000) + y) for y in range(0, len(newGrid)) for x in range(0, len(newGrid[0])))
        else:
            for i in range(0, len(fillWays[varyRegions[len(current)]])):
                if (varyRegions[len(current)], i) not in loopFreeRegionSolutions: continue
                stack.append(current + (i,))

if __name__ == "__main__":
    print(f"The answer is {main()}")
