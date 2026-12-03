def main():
    positions = "roygbv"
    ans = 0
    with open("input.txt") as file:
        line = [0] + [positions.index(c) for c in file.readline()]
        ans += sum(((line[i] - line[i - 1] - 1) % 6 + 1) for i in range(1, len(line)))
    return ans

if __name__ == "__main__":
    print(f"The answer is {main()}")
