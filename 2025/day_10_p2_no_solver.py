from re import findall
from ortools.sat.python import cp_model
from tqdm import tqdm
from utils import read

raw = read(2025, 10).split("\n")
# raw = read().split("\n")

machines = []
for line in raw:
    _, b, c = findall(r"\[(.*)\] (.*)\{(.*)}", line)[0]
    buttons = [tuple(map(int, x.split(","))) for x in findall(r"\(([,\d]*)\)", b)]
    buttons = sorted(buttons, key=lambda x: (len(x), x))[::-1]
    jolts = tuple(map(int, c.split(",")))
    machines.append((buttons, jolts))


def get_rules(buttons, jolts):
    rules = {
        tuple([ib for ib, btn in enumerate(buttons) if ij in btn]): jolt
        for ij, jolt in enumerate(jolts)
    }
    keep_boiling = True
    while keep_boiling:
        keep_boiling = False
        keys = list(rules.keys())
        for a in keys:
            sa = set(a)
            for b in keys:
                sb = set(b)
                if (a in rules and b in rules) and (a != b) and (sa & sb == sa):
                    keep_boiling = True
                    n2 = rules.pop(b)
                    rules[tuple(sb - sa)] = n2 - rules[a] 
    return rules

def press(btn, times, rules):
    # print(f"Rules: {rules}")
    # print(f"Pressing {btn} {times} times")
    
    nxt = {}
    for rl, n in rules.items():
        if btn in rl:
            if n < times:
                return  # infeasible
            rl = tuple([x for x in rl if x != btn])
            n = n - times
        if rl in nxt and nxt[rl] != n:
            return  # infeasible
        if rl:
            nxt[rl] = n
    return nxt
    

def solve(rules, cnt=0):
    if len(rules) == 0:
        # print(f"SOLUTION: {cnt}")
        # print()
        return cnt
    (rl, times) = sorted(rules.items(), key=lambda x: len(x[0]))[0]
    todo = [times] if len(rl) == 1 else range(times + 1)
    return min(
        [solve(_rules, cnt + t) for t in todo 
        if (_rules := press(rl[0], t, rules)) is not None]
        or [999]
    )



# def solve(rules, cnt=0, best=None):
#     best = best or [999]
#     if cnt > best[0]:
#         return 999
#     if len(rules) == 0:
#         best[0] = min(best[0], cnt)
#         # print(f"SOLUTION: {cnt}")
#         # print()
#         return cnt
#     (rl, times) = rules[0]
#     todo = [times] if len(rl) == 1 else list(range(times + 1))
#     return min(
#         [solve(_rules, cnt + t, best) for t in todo 
#         if (_rules := press(rl[0], t, rules)) is not None]
#         or [999]
#     )


# def solve_ilp(machine):
#     buttons, jolts = machine

#     model = cp_model.CpModel()
#     x = [model.NewIntVar(0, 1000, f"x{i}") for i in range(len(buttons))]

#     coeffs = [[0 for _ in range(len(buttons))] for _ in range(len(jolts))]
#     for i, b in enumerate(buttons):
#         for j in b:
#             coeffs[j][i] = 1

#     for cf, jolt in zip(coeffs, jolts):
#         ixs = [i for i, val in enumerate(cf) if val]
#         model.Add(sum(x[i] for i in ixs) == jolt)

#     model.Minimize(sum(x))

#     solver = cp_model.CpSolver()
#     solver.Solve(model)
#     return sum(solver.Value(v) for v in x)


machine = machines[36]
buttons, jolts = machine

rules = get_rules(buttons, jolts)

# everybody = set.union(*[set(x) for x in rules])
# occur = {x: sum(1 for rl in rules if x in rl) for x in everybody}
# nmax = {x: min(v for rl, v in rules.items() if x in rl) for x in everybody}


solve(rules)


a = b = 0
for machine in tqdm(machines):
    buttons, jolts = machine
    rules = get_rules(buttons, jolts)

    a += solve(rules)
    # b += solve_ilp(machine)



# rules = [(0, [4]), (4, [4])]
# %time solve(rules)

# press(0, 1, rules)

# _rules = press(0, 20, rules)

# press(1, 8, _rules)
