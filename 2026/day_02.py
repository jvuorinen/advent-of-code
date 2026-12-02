from itertools import cycle
from functools import reduce, cache
from collections import Counter, defaultdict, deque
from math import prod
import numpy as np
from re import findall
import networkx as nx
from tqdm import tqdm
from utils import read, print_answers

# raw = read().split("\n")
raw = read(2026, 2)

BASE = "oygbvr"


def solve(code, d=0, Q=None):
    Q = Q or BASE
    if not code:
        return d
    # print(code[0], Q, d)
    i = Q.index(code[0]) + 1
    return solve(code[1:], d+i, Q[i:] + Q[:i])

solve("vvvvvv")

solve(raw)

a1 = None
a2 = None

print_answers(a1, a2, day=99)
