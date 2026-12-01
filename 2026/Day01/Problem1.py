def main():
    counts = dict()
    with open("input.txt") as file:
        for line in file:
            v = int(line[:-1])
            counts[v] = counts.get(v, 0) + 1
    sortedCounts = tuple(sorted(counts.items(), key = lambda l: l[1]))
    ans = 1
    for v, c in sortedCounts[-3:]: ans *= v
    return ans

if __name__ == "__main__":
    print(f"The answer is {main()}")
