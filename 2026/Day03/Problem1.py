def main():
    ans = 0
    with open("input.txt") as file:
        grid = []
        for line in file: grid.append(line[:-1])
        for y1 in range(0, len(grid)):
            for x1 in range(0, len(grid[0])):
                if grid[y1][x1] == "#":
                    for offset in range(1, min(len(grid) - y1, len(grid[0]) - x1)):
                        if all(grid[y2][x2] == "#" for (x2, y2) in [(x1 + offset, y1), (x1, y1 + offset), (x1 + offset, y1 + offset)]):
                            ans += 1
    return ans

if __name__ == "__main__":
    print(f"The answer is {main()}")
