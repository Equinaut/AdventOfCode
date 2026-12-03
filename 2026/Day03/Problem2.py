def main():
    grid = []
    with open("input.txt") as file:
        for line in file: grid.append(list(line[:-1]))

    # Make ordered list of points and number the points within the grid structure
    points = []
    for y in range(0, len(grid)):
        for x in range(0, len(grid[0])):
            if grid[y][x] == "#": 
                grid[y][x] = len(points)
                points.append((x, y))
            else: grid[y][x] = -1

    # Search all pairs of points to see if they can form a square
    ans = 0
    for i, (x1, y1) in enumerate(points):
        for j in range(i + 1, len(points)):
            x2, y2 = points[j]
            if x2 <= x1: continue
            d1, d2 = (x2 - x1), (y2 - y1)
            x3, y3 = (x2 - d2), (y2 + d1)
            # Check that 3rd point is valid (must be a tree point, 
            # and later in the list than the second point (ordering constraint to avoid double counting))
            if x3 < 0 or y3 >= len(grid) or grid[y3][x3] <= j: continue
            x4, y4 = (x3 - d1), (y3 - d2)
            ans += 1 if (x4 >= 0 and y4 >= 0 and grid[y4][x4] > -1) else 0
    return ans

if __name__ == "__main__":
    print(f"The answer is {main()}")
