from itertools import combinations, permutations, product, count, cycle
from functools import reduce, cache
from collections import Counter, defaultdict, deque
from math import prod
import numpy as np
from re import findall
import networkx as nx
from tqdm import tqdm
from utils import read, print_answers

# raw = read().split("\n")
raw = read(2026, 3).split("\n")

size = max(len(raw[0]), len(raw))

coords = [x+y*1j for x, line in enumerate(raw) for y, char in enumerate(line) if char=="#"]

a1 = 0
for point in coords:
    for s in range(1, size+1):
        if all([
                (point + s) in coords,
                (point + s*1j) in coords,
                (point + s + s*1j) in coords,
            ]):
            a1 += 1


sets = set()
for a, b in combinations(coords, 2):
    d = (b - a) * -1j
    if (a + d in coords) and (b + d in coords):
        sets.add(frozenset([a, b, a+d, b+d]))

print_answers(a1, len(sets), day=3)

#275
#906