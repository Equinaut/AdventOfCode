from functools import cache

def main(knownPoints, targetSquare):
    # Load in grid connections
    connections = dict()
    with open("input.txt") as file:
        for line in file:
            first, others = line.split("-")
            first = int(first)
            if first not in connections: connections[first] = []
            for v in map(int, others[:-1].split(",")):
                if v not in connections: connections[v] = []
                connections[first].append(v)
                connections[v].append(first)

    # Get list of sets of the points at each distance level from p1
    @cache
    def getDistancesFrom(p1):
        output = dict()
        prev = set()
        current = { p1 }
        depth = 0
        while current:
            output[depth] = current
            depth += 1
            new = set()
            for p1 in current:
                prev.add(p1)
                for p2 in connections[p1]:
                    if p2 in prev: continue
                    new.add(p2)
            current = new
        return output

    # Used to get min and max values for coordinates
    minX = min(x for (p, (x, y)) in knownPoints)
    minY = min(y for (p, (x, y)) in knownPoints)
    maxX = max(x for (p, (x, y)) in knownPoints)
    maxY = max(y for (p, (x, y)) in knownPoints)

    corners = [c for c in connections if len(connections[c]) == 2]
    cornerPositionOptions = { corner: [] for corner in corners }

    # Find all valid positions for each corner and the target can go, bbased on distances to the given pieces
    targetOptions = []
    gridSize = int(len(connections) ** 0.5)
    for x in range(minX - gridSize, maxX + gridSize):
        for y in range(minY - gridSize, maxY + gridSize):
            targetDistances = [(p, (abs(x2 - x) + abs(y2 - y))) for (p, (x2, y2)) in knownPoints]
            dSets = [getDistancesFrom(p).get(d, set()) for (p, d) in targetDistances]
            for corner in corners:
                if all(corner in s for s in dSets): cornerPositionOptions[corner].append((x, y))
            if all(targetSquare in s for s in dSets): targetOptions.append((x, y))

    # Find the unique valid arrangement of corner positions
    cornerStack = [tuple()]
    cornerOptions = []
    while cornerStack:
        current = cornerStack.pop()
        if len(current) >= len(corners):
            cornerOptions.append(current)
        else:
            corner = corners[len(current)]
            for pos in cornerPositionOptions[corner]:
                for (c1, pos1) in current:
                    dist = abs(pos1[0] - pos[0]) + abs(pos1[1] - pos[1])
                    if corner not in getDistancesFrom(c1).get(dist, set()): break
                else:
                    cornerStack.append(current + ((corner, pos),))

    for x, y in targetOptions:
        targetDistances = ((p, (abs(x2 - x) + abs(y2 - y))) for (p, (x2, y2)) in tuple(knownPoints) + cornerOptions[0])
        dSets = (getDistancesFrom(p).get(d, set()) for (p, d) in targetDistances)
        if all(targetSquare in s for s in dSets): return f"{x},{y}"
    
if __name__ == "__main__":
    knownPoints = ((1, (47, 30)), (2, (29, 59)), (3, (56, 35)))
    targetSquare = 2026
    print(f"The answer is {main(knownPoints, targetSquare)}")
