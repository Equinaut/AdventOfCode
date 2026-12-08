def main():
    with open("input.txt") as file:
        for line in file:
            if line.startswith("Seed"): seed = line[:-1].split(": ")[1]
            if line.startswith("Password start"): start = int(line[:-1].split(": ")[1])
            if line.startswith("Password length"): length = int(line[:-1].split(": ")[1])

    password = seed
    i = 1
    while len(password) <= start + length:
        password += password[i - 1 : i - 1 + i][::-1]
        i += 1
    return password[start - 1 : start - 1 + length]
        
if __name__ == "__main__":
    print(f"The answer is {main()}")
