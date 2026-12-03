from itertools import combinations
from utils import read, print_answers

raw = read(2026, 3).split("\n")
points = [x + y*1j 
    for x, line in enumerate(raw)
    for y, char in enumerate(line) if char=="#"]

a1 = a2 = 0
for a, b in combinations(points, 2):
    d = (b - a) * -1j+0
    if not (d.real > 0 and d.imag <= 0):
        continue  # prevent counting multiple times
    if (a + d in points) and (b + d in points):
        if d.imag == 0:
            a1 += 1
        a2 += 1

print_answers(a1,  a2, day=3)