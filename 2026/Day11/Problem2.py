from functools import cache

def applyToValue(v, terms):
    ans = 0
    for a, b in terms:
        if a == "+V": ans += v
        if a == "-V": ans -= v
        if a == "+I": ans += int(b)
        if a == "-I": ans -= int(b)
    return ans

def testCondition(v, cond):
    return ((cond[1] == ">") and (v > int(cond[2]))) or ((cond[1] == "<") and (v < int(cond[2])))

def applyInstruction(r1, r2, assertation, condition):
    if r1 > r2: return applyInstruction(r2, r1, assertation, condition)
    if (condition is None) or (testCondition(r1, condition) and testCondition(r2, condition)):
        return ((applyToValue(r1, assertation), applyToValue(r2, assertation)),)
    
    if (not testCondition(r1, condition)) and (not testCondition(r2, condition)): return ((r1, r2),)
    output = tuple()
    if (r1 <= int(condition[2]) - 1): output += applyInstruction(r1, int(condition[2]) - 1, assertation, condition)
    output += applyInstruction(int(condition[2]), int(condition[2]), assertation, condition)
    if (int(condition[2]) + 1 <= r2): output += applyInstruction(int(condition[2]) + 1, r2, assertation, condition)
    return output

def main(targetV):
    # Parse instructions from text file
    instructions = []
    with open("input.txt") as file:
        for instruction in file:
            assert(instruction.startswith("acc = "))
            condition = None
            if "if" in instruction:
                calculation, condition = instruction[:-1].split(" if ")
                assert(condition.startswith("acc < ") or condition.startswith("acc > "))
                v1, c, v2 = condition.split(" ")
                condition = (v1, c, v2)
            else: 
                calculation = instruction[:-1]

            calculation = calculation.split(" = ")[1]
            terms = ["+",] + calculation.split(" ")
            newTerms = []
            for i in range(0, len(terms), 2):
                if terms[i] == "+":
                    if (terms[i + 1].isnumeric() or (terms[i + 1][0] == "-" and terms[i + 1][1:].isnumeric())): newTerms.append(("+I", int(terms[i + 1])))
                    else: newTerms.append(("+V", terms[i + 1]))
                elif terms[i] == "-":
                    if (terms[i + 1].isnumeric() or (terms[i + 1][0] == "-" and terms[i + 1][1:].isnumeric())): newTerms.append(("-I", int(terms[i + 1])))
                    else: newTerms.append(("-V", terms[i + 1]))
            instructions.append((tuple(newTerms), condition))

    # Read instructions top down, split reachable ranges, starting with infinite range, and adjusting with each instruction
    @cache
    def solve(targetV, range, pos = 0):
        if pos >= len(instructions): 
            return 1 if (range[0] <= targetV <= range[1]) else 0
        else:
            newRanges = applyInstruction(range[0], range[1], *instructions[pos])
            ans = 0
            for r in newRanges:
                ans += solve(targetV, r, pos + 1)
            return ans
    # Max reachable value, used to calculate initial range
    rangeVal = sum(sum(abs(b) for (a, b) in ins[0] if a[1] == "I") for ins in instructions)
    return solve(targetV, (-rangeVal * 10, rangeVal * 10))

if __name__ == "__main__":
    print(f"The answer is {main(2026)}")
