def main():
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

    def getDistPoints(pos, d): 
        # Get set of points that are d squares away from pos
        points = { pos }
        had = set()
        for i in range(d):
            had |= points
            new = set()
            for p1 in points:
                for p2 in connections[p1]:
                    if p2 in had: continue
                    new.add(p2)
            points = new
        return points

    corners = [c for c in connections if len(connections[c]) == 2]
    # Get distance from corners to center
    d = int(len(connections) ** 0.5) - 1

    # Find point that is distance d from all 4 corners
    union = getDistPoints(corners[0], d)
    for c in corners: union &= getDistPoints(c, d)
    return list(union)[0]

if __name__ == "__main__":
    print(f"The answer is {main()}")
