def main():
    locationDescriptions = dict()
    with open("input.txt") as file:
        for line in file:
            if "is at" in line:
                name = line.split(" ")[0]
                coords = line[:-1].split(" ")[-1].split(",")
                locationDescriptions[name] = ("D", int(coords[0]), int(coords[1]))

            if "from" in line:
                n1 = line.split(" ")[0]
                n2 = line[:-1].split(" ")[-1]
                coords = line.split(" ")[2].split(",")
                locationDescriptions[n1] = ("O", int(coords[0]), int(coords[1]), n2)
                
            if "between" in line:
                a = line.split(" ")[0]
                b = line.split(" ")[3]
                c = line[:-1].split(" ")[5]
                locationDescriptions[a] = ("B", b, c)

    def getLocation(item):
        l = locationDescriptions[item]
        if l[0] == "D": return l[1:]
        elif l[0] == "O":
            x1, y1 = getLocation(l[3])
            x2, y2 = l[1], l[2]
            return (x1 + x2, y1 + y2)
        elif l[0] == "B":
            x1, y1 = getLocation(l[1])
            x2, y2 = getLocation(l[2])
            return ((x1 + x2) // 2, (y1 + y2) // 2)
    return ",".join(map(str, getLocation("SHOVEL")))

if __name__ == "__main__":
    print(f"The answer is {main()}")
