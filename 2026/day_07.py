import numpy as np
from re import findall
from utils import read, print_answers

raw = read(2026, 7)
lines = raw.split("\n")

# Solve linear system
VARS = {x: i for i, x in enumerate(set(findall(r"[A-Z]+", raw)))}

A = []
S = []
for line in lines:
    if "is at" in line:
        a, x = line.split(" is at ")
        row = np.zeros(len(VARS), dtype=complex)
        row[VARS[a]] = 1
        A.append(row)
        S.append(complex(*map(int, x.split(','))))

    elif "from" in line:
        a, _, b, _, c = line.split(' ')
        row = np.zeros(len(VARS), dtype=complex)
        row[VARS[a]] = 1
        row[VARS[c]] = -1
        A.append(row)
        S.append(complex(*map(int, b.split(','))))

    elif "between" in line:
        a, _, _, b, _, c = line.split(' ')
        row = np.zeros(len(VARS), dtype=complex)
        row[VARS[a]] = 2
        row[VARS[b]] = -1
        row[VARS[c]] = -1
        A.append(row)
        S.append(0)


x, _, _, _ = np.linalg.lstsq(np.array(A), np.array(S))

# Format answers
def round_and_format(c):
    _c = np.round(c)
    return f"{int(_c.real)},{int(_c.imag)}"

a1 = round_and_format(x[VARS["SHOVEL"]])
a2 = round_and_format(x[VARS["X"]])

print_answers(a1, a2, day=8)
