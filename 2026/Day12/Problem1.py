import heapq

# Get distances between border points of a mundane room
def getPathL1(room):
    finalDists = dict()
    for y in range(0, len(room)):
        for x in range(0, len(room)):
            if not (x == 0 or y == 0 or x + 1 == len(room) or y + 1 == len(room)): continue
            if room[y][x] == ".":
                dists = dict()
                h = []
                heapq.heappush(h, (0, (x, y)))
                while h:
                    dist, (x2, y2) = heapq.heappop(h)
                    if (x2, y2) in dists and dists[x2, y2] < dist: continue
                    dists[x2, y2] = dist
                    for (xo, yo) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        if x2 + xo < 0: continue
                        if y2 + yo < 0: continue
                        if x2 + xo >= len(room): continue
                        if y2 + yo >= len(room): continue
                        if room[y2 + yo][x2 + xo] != ".": continue
                        heapq.heappush(h, (dist + 1, (x2 + xo, y2 + yo)))

                for (x2, y2), d in dists.items():
                    if not (x2 == 0 or y2 == 0 or x2 + 1 == len(room) or y2 + 1 == len(room)): continue
                    if d > 0:
                        finalDists[((x, y), (x2, y2))] = d
    return finalDists, len(room)

# Get distances between border points of a recursive room
def getPathL2(room, roomDists, subRoomSize):

    # Get boundary points of each room
    starts = dict()
    for y in range(0, len(room)):
        for x in range(0, len(room)):
            if room[y][x] in starts: continue
            starts[room[y][x]] = set()
            for ((x2, y2), (x3, y3)) in roomDists[room[y][x]]:
                starts[room[y][x]].add((x2, y2))

    # Get distances of all boundary points from each other boundary point as separate lists rather than all in one dict
    roomDists2 = dict()
    for r in roomDists:
        roomDists2[r] = dict()
        for (a, b), d in roomDists[r].items():
            if a not in roomDists2[r]: roomDists2[r][a] = []
            roomDists2[r][a].append((b, d))

    roomOutSize = subRoomSize * len(room)
    finalDists = dict()
    for y in range(0, len(room)):
        for x in range(0, len(room)):
            if not (x == 0 or y == 0 or x + 1 == len(room) or y + 1 == len(room)): continue
            # Check all boundary squares
            for (x2, y2) in starts[room[y][x]]:
                if not any((
                    (x == 0 and x2 == 0),
                    (y == 0 and y2 == 0),
                    (x == len(room) - 1 and x2 == subRoomSize - 1),
                    (y == len(room) - 1 and y2 == subRoomSize - 1),
                )): continue

                # Get distance to all other reachable squares
                dists = dict()
                h = []
                heapq.heappush(h, (0, (x, y, x2, y2)))
                while h:
                    dist, (x3, y3, x4, y4) = heapq.heappop(h)
                    if (x3, y3, x4, y4) in dists and dists[(x3, y3, x4, y4)] <= dist: continue
                    dists[(x3, y3, x4, y4)] = dist
                    for (b, newD) in roomDists2[room[y3][x3]][x4,y4]:
                        heapq.heappush(h, (dist + newD, (x3, y3, *b)))

                    if x4 == 0 and x3 > 0 and (subRoomSize - 1, y4) in starts[room[y3][x3 - 1]]:
                        heapq.heappush(h, (dist + 1, (x3 - 1, y3, subRoomSize - 1, y4)))
                    if x4 == subRoomSize - 1 and x3 + 1 < len(room) and (0, y4) in starts[room[y3][x3 + 1]]: 
                        heapq.heappush(h, (dist + 1, (x3 + 1, y3, 0, y4)))
                    if y4 == 0 and y3 > 0 and (x4, subRoomSize - 1) in starts[room[y3 - 1][x3]]: 
                        heapq.heappush(h, (dist + 1, (x3, y3 - 1, x4, subRoomSize - 1)))
                    if y4 == subRoomSize - 1 and y3 + 1 < len(room) and (x4, 0) in starts[room[y3 + 1][x3]]: 
                        heapq.heappush(h, (dist + 1, (x3, y3 + 1, x4, 0)))

                # Save distances out of reached boundary squares
                for (x3, y3, x4, y4), d in dists.items():
                    sourceCoordinate = (x * subRoomSize + x2, y * subRoomSize + y2)
                    destinationCoordinate = (x3 * subRoomSize + x4, y3 * subRoomSize + y4)
                    if d > 0 and (destinationCoordinate[0] == 0 or destinationCoordinate[0] == roomOutSize - 1 or destinationCoordinate[1] == 0 or destinationCoordinate[1] == roomOutSize - 1):
                        finalDists[sourceCoordinate, destinationCoordinate] = d

    return finalDists, len(room) * subRoomSize

def getWidth(dists):
    maxX = max(max(x1, x2) for ((x1, _), (x2, _)) in dists)
    return max(d for ((x1, _), (x2, _)), d in dists.items() if x1 == 0 and x2 == maxX)

def main():
    with open("input.txt") as file:
        lines = file.read()[:-1]
        # Load grids from the text file
        roomDict = dict()
        grids1 = lines.split("\n\n\n")
        for roomSet in grids1:
            subrooms = roomSet.split(" ")[1].split("\n\n")
            roomDict[subrooms[0][1:-2]] = (subrooms[1].split("\n"), subrooms[2].split("\n"))

    # Get distances between boundary points of each mundane room
    currentPaths = dict()
    for name, rooms in roomDict.items():
        currentPaths[name], subRoomSize = getPathL1(rooms[1])

    # Expand distances for each recursive expansion of the grid
    for i in range(9):
        print(i)
        newPaths = dict()
        for room in roomDict: newPaths[room], newSubRoomSize = getPathL2(roomDict[room][0], currentPaths, subRoomSize)
        currentPaths, subRoomSize = newPaths, newSubRoomSize
    return getWidth(currentPaths["T"])

if __name__ == "__main__":
    print(f"The answer is {main()}")
