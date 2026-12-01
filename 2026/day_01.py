from collections import Counter
from math import prod
from utils import read, print_answers

raw = read(2026, 1).split("\n")

C = Counter(map(int, raw))
s = sorted(C, key=C.get)

a1 = prod(s[-3:])
a2 = prod(s[:3])

print_answers(a1, a2, day=99)
