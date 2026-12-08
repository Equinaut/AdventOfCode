import z3

def main():
    with open("input.txt") as file:
        lines = file.readlines()
        s = z3.Solver()
        vars = dict()
        for line in lines:
            if "is at" in line:
                name = line.split(" ")[0]
                coords = line[:-1].split(" ")[-1].split(",")
                for v in [f"x_{name}", f"y_{name}"]:
                    if v not in vars: vars[v] = z3.Real(v)
                s.add(vars[f"x_{name}"] == int(coords[0]))
                s.add(vars[f"y_{name}"] == int(coords[1]))

            if "from" in line:
                n1 = line.split(" ")[0]
                n2 = line[:-1].split(" ")[-1]
                coords = line.split(" ")[2].split(",")
                for v in [f"x_{n1}", f"y_{n1}", f"x_{n2}", f"y_{n2}"]:
                    if v not in vars: vars[v] = z3.Real(v)
                s.add(vars[f"x_{n1}"] == vars[f"x_{n2}"] + int(coords[0]))
                s.add(vars[f"y_{n1}"] == vars[f"y_{n2}"] + int(coords[1]))

            if "between" in line:
                b = line.split(" ")[0]
                a = line.split(" ")[3]
                c = line[:-1].split(" ")[5]
                for v in [f"x_{a}", f"x_{b}", f"x_{c}", f"y_{a}", f"y_{b}", f"y_{c}"]:
                    if v not in vars: vars[v] = z3.Real(v)
                s.add(vars[f"x_{b}"] - vars[f"x_{a}"] == vars[f"x_{c}"] - vars[f"x_{b}"])
                s.add(vars[f"y_{b}"] - vars[f"y_{a}"] == vars[f"y_{c}"] - vars[f"y_{b}"])
        assert(s.check() == z3.sat)
        model = s.model()
        return f"{model[vars["x_X"]]},{model[vars["y_X"]]}"
        
if __name__ == "__main__":
    print(f"The answer is {main()}")
