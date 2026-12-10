from itertools import combinations, permutations, product, count, cycle
from functools import reduce, cache
from collections import Counter, defaultdict, deque
from math import prod
import numpy as np
from re import findall
import networkx as nx
from tqdm import tqdm
from utils import read, print_answers


# raw = read().split("\n\n")
raw = read(2026, 10).split("\n\n")

cases = [
    {r + i*1j: c
        for i, line in enumerate(block.split("\n"))
        for r, c in enumerate(line)}
    for block in raw]


def solve(D, start):
    todo = [start]
    seen = set()
    frontier = set()
    for i in range(1000):
        for x in todo:
            if D[x] == "S":
                return i
            seen.add(x)
            frontier |= {x + d for d in [1, -1, 1j, -1j] if D.get(x+d, "#") != "#"}
        todo = frontier - seen

a1 = prod(sum(solve(D, x) for x, c in D.items() if c=="@") for D in cases)

a2 = None

print_answers(a1, a2, day=10)
