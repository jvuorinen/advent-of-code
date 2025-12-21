import numpy as np
from time import time
from dataclasses import dataclass, field
from itertools import combinations, product
from collections import defaultdict
from re import findall
from tqdm import tqdm
from ortools.sat.python import cp_model
from utils import read, print_answers

raw = read(2025, 10).split("\n")
# raw = read().split("\n")

machines = []
for line in raw:
    a, b, c = findall(r"\[(.*)\] (.*)\{(.*)}", line)[0]
    target = tuple([x == "#" for x in a])
    buttons = [tuple(map(int, x.split(","))) for x in findall(r"\(([,\d]*)\)", b)]
    buttons = sorted(buttons, key=lambda x: (len(x), x))[::-1]
    jolts = tuple(map(int, c.split(",")))
    machines.append((target, buttons, jolts))


machine = machines[18]
_, buttons, jolts = machine

rules = sorted(
    [(jolt, [ib for ib, btn in enumerate(buttons) if ij in btn]) for ij, jolt in enumerate(jolts)],
    key=lambda x: len(x[1]),
)


def press(btn, times, rules):
    # print(f"Rules: {rules}")
    # print(f"Pressing {btn} {times} times")
    seen = {}
    nxt = []
    for n, rl in rules:
        if btn in rl:
            if n < times:
                return  # infeasible
            if len(rl) == 1:
                if n != times:
                    return  # infeasible
                continue  
            nxt.append((n - times, [x for x in rl if x != btn]))
        else:
            nxt.append((n, rl))
    # return sorted(nxt)
    return sorted(nxt, key=lambda x: len(x[1]))
    

def solve(rules, cnt=0):
    if len(rules) == 0:
        # print(f"SOLUTION: {cnt}")
        # print()
        return cnt
    (times, rl) = rules[0]
    todo = [times] if len(rl) == 1 else range(times + 1)
    return min(
        [solve(_rules, cnt + t) for t in todo 
        if (_rules := press(rl[0], t, rules)) is not None]
        or [999]
    )



def solve_ilp(machine):
    _, buttons, jolts = machine

    model = cp_model.CpModel()
    x = [model.NewIntVar(0, 1000, f"x{i}") for i in range(len(buttons))]

    coeffs = [[0 for _ in range(len(buttons))] for _ in range(len(jolts))]
    for i, b in enumerate(buttons):
        for j in b:
            coeffs[j][i] = 1

    for cf, jolt in zip(coeffs, jolts):
        ixs = [i for i, val in enumerate(cf) if val]
        model.Add(sum(x[i] for i in ixs) == jolt)

    model.Minimize(sum(x))

    solver = cp_model.CpSolver()
    solver.Solve(model)
    return sum(solver.Value(v) for v in x)



# rules = [(0, [4]), (4, [4])]
%time solve(rules)

press(0, 4, rules)

_rules = press(0, 20, rules)

press(1, 8, _rules)
