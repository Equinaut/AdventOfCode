def main():
    positions = "roygbv"
    counts = [0] * len(positions)
    with open("input.txt") as file:
        line = file.readline()
        for c in line: counts[positions.index(c)] += 1

    ans = prev = current = 0
    while sum(counts) > 0:
        if counts[current] > 0:
            ans += (current - prev - 1) % 6 + (6 * counts[current]) - 5
            counts[current] = 0
            prev = current
        current -= 1
    return ans

if __name__ == "__main__":
    print(f"The answer is {main()}")
