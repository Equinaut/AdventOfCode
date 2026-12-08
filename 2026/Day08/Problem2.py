def getPasswordManual(seed, start, length):
    password = seed
    i = 1
    while len(password) <= start + length:
        password += password[i - 1 : i - 1 + i][::-1]
        i += 1
    return password[start - 1 : start - 1 + length]

def getPasswordFast(seed, start, length):
    actualLength = len(seed)
    i = 1
    increment = 1
    while ((i + increment - 1) * (i + increment)) // 2 + len(seed) < start: increment <<= 1
    while increment >= 1:
        if ((i + increment - 1) * (i + increment)) // 2 + len(seed) < start: i += increment
        increment >>= 1
    if ((i - 1) * (i)) // 2 + len(seed) < start: i += 1
    actualLength = ((i - 1) * (i)) // 2 + len(seed)
    chunkIndex = i
    startChunkOffset = start - actualLength
    smartAnswer = getPasswordManual(seed, chunkIndex - 1, chunkIndex - 1 + chunkIndex)[::-1][startChunkOffset - 1:startChunkOffset - 1 + length]
    chunkIndex += 1
    while len(smartAnswer) < length:
        smartAnswer += getPasswordManual(seed, chunkIndex - 1, chunkIndex - 1 + chunkIndex)[::-1]
        chunkIndex += 1
    return smartAnswer[:length]
    
def main():
    with open("input.txt") as file:
        for line in file:
            if line.startswith("Seed"): seed = line[:-1].split(": ")[1]
            if line.startswith("Password start"): start = int(line[:-1].split(": ")[1])
            if line.startswith("Password length"): targetLength = int(line[:-1].split(": ")[1])
    return getPasswordFast(seed, start + 100000000000000, targetLength)
        
if __name__ == "__main__":
    print(f"The answer is {main()}")
