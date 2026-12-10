def shortestPath(lines, robotLocations, shelterLocations):
    # Flood fill from Shelter locations to generate distance matrix of all points to their closest shelter
    width = len(lines[0])
    distMatrix = [None] * (len(lines[0]) * len(lines))
    distFromShelterSet = set()
    for pos in shelterLocations: distFromShelterSet.add(pos)
    dist = 0
    while distFromShelterSet:
        newDistFromShelterSet = set()
        for (x, y) in distFromShelterSet:
            distMatrix[y * width + x] = dist
            for (xo, yo) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                if lines[y + yo][x + xo] != "#" and distMatrix[((y + yo) * width + x + xo)] is None and (x + xo, y + yo) not in distFromShelterSet:
                    newDistFromShelterSet.add((x + xo, y + yo))
        dist += 1
        distFromShelterSet = newDistFromShelterSet
    return sum(distMatrix[y * width + x] for (x, y) in robotLocations)

def main():
    with open("input.txt") as file:
        grids = file.read().split("\n\n")

    ans = 1
    for grid in grids:
        lines = grid.split("\n")
        robotLocations = []
        shelterLocations = []
        for y in range(0, len(lines)):
            for x in range(0, len(lines[y])):
                if lines[y][x] == "@": robotLocations.append((x, y))
                if lines[y][x] == "S": shelterLocations.append((x, y))
        ans *= shortestPath(lines, tuple(robotLocations), tuple(shelterLocations))
    return ans

if __name__ == "__main__":
    print(f"The answer is {main()}")
