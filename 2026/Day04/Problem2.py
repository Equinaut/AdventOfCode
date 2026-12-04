def solveBarcode(instruction):
    length = 1
    while True:
        if all(len(set(instruction[i::length]) - {"?"}) <= 1 for i in range(0, length)): return length
        length += 1

def main():
    with open("input.txt") as file:
        ans = solveBarcode(file.read().replace("\n", "")) 
    return ans

if __name__ == "__main__":
    print(f"The answer is {main()}")
