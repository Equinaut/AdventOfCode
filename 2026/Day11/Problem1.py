def main(startValue = 2026):
    acc = startValue
    with open("input.txt") as file:
        for instruction in file:
            assert(instruction.startswith("acc = "))
            conditionApplies = True
            if "if" in instruction:
                calculation, condition = instruction[:-1].split(" if ")
                assert(condition.startswith("acc < ") or condition.startswith("acc > "))
                v1, c, v2 = condition.split(" ")
                conditionApplies = (c == "<" and acc < int(v2)) or (c == ">" and acc > int(v2))
            else: 
                calculation = instruction[:-1]
            if conditionApplies:
                calculation = calculation.split(" = ")[1]
                terms = ["+",] + calculation.split(" ")
                v = 0
                for i in range(0, len(terms), 2):
                    if terms[i] == "+":
                        if (terms[i + 1].isnumeric() or (terms[i + 1][0] == "-" and terms[i + 1][1:].isnumeric())): v += int(terms[i + 1])
                        else: v += acc
                    elif terms[i] == "-":
                        if (terms[i + 1].isnumeric() or (terms[i + 1][0] == "-" and terms[i + 1][1:].isnumeric())): v -= int(terms[i + 1])
                        else: v -= acc
                acc = v
    return acc

if __name__ == "__main__":
    print(f"The answer is {main(2026)}")
