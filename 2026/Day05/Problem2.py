def pressButton(*button):
    if button[0] == "A": return lambda v: int(str(v) + str(button[1]))
    if button[0] == "M": return lambda v: v * button[1]
    if button[0] == "D": return lambda v: v // button[1]
    if button[0] == "R": return lambda v: int(str(v).replace(str(button[1]), str(button[2])))
    if button[0] == "O": return lambda v: int(oct(v)[2:])
    if button[0] == "B": return lambda v: v // 10

def main():
    buttonFunctions = []
    with open("input.txt") as file:
        buttons = file.read().split(" ")
        for b in buttons:
            if b[0] == "[" and b[2] == "]" and b[1].isdigit(): 
                buttonFunctions.append(pressButton("A", int(b[1])))
            if b[0:2] == "[*" and b[-1] == "]" and b[2:-1].isnumeric(): 
                buttonFunctions.append(pressButton("M", int(b[2:-1])))
            if b[0:2] == "[/" and b[-1] == "]" and b[2:-1].isnumeric(): 
                buttonFunctions.append(pressButton("D", int(b[2:-1])))
            if "->" in b:
                v1, v2 = b[1:-1].split("->")
                buttonFunctions.append(pressButton("R", int(v1), int(v2)))
            if b == "[oct]": 
                buttonFunctions.append(pressButton("O",))
            if b == "[bksp]": 
                buttonFunctions.append(pressButton("B",))

    reachableValues = {0}
    anyNew = True
    while anyNew:
        anyNew = False
        new = set()
        for v in reachableValues:
            for b in buttonFunctions:
                newV = b(v)
                if len(str(newV)) <= 4 and newV not in reachableValues: 
                    new.add(newV)
                    anyNew = True
        reachableValues |= new
    return sum(reachableValues)

if __name__ == "__main__":
    print(f"The answer is {main()}")
