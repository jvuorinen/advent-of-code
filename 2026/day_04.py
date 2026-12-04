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
raw = read(2026, 4).split("\n")




def check(code):
    for i in range(1, len(code) + 1):
        for prm in product("rgbvoy", repeat=i):
            candidate = ("".join(prm) * 8)[:len(code)]
            if all(x==c for x, c in zip(candidate, code) if c != "?"):
                return i
    


a1 = sum(map(check, raw))
a2 = None

print_answers(a1, a2, day=4)
