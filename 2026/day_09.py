from itertools import combinations, permutations, product, count, cycle
from functools import reduce, cache
from collections import Counter, defaultdict, deque
from math import prod
import numpy as np
from re import findall
import networkx as nx
from tqdm import tqdm
import sys
from utils import read, print_answers


raw = read().split("\n")
# raw = read(2026, 9).split("\n")

D = {r - i*1j:c for i, line in enumerate(raw) for r, c in enumerate(line)}


def get_possible(x, D):
    nb = tuple(D.get(x+d, "#") for d in [-1j, 1j, 1, -1])

    strict = (nb[0] in "|JL", nb[1] in "|7F", nb[2] in "-7J", nb[3] in "-LF")
    for a,b,c in [
            (0,1,"|"), (2,3,"-"), (0,2,"F"), (0,3,"7"), (1,2,"L"), (1,3,"J")
        ]:
        if strict[a] and strict[b]:
            return [c]

    loose = (nb[0] in ".|JL", nb[1] in ".|7F", nb[2] in ".-7J", nb[3] in ".-LF")
    return [c for a, b, c in [
            (0,1,"|"), (2,3,"-"), (0,2,"F"), (0,3,"7"), (1,2,"L"), (1,3,"J")
        ] if loose[a] and loose[b]]


def step(D, x, c):
    _D = D.copy()
    _D[x] = c
    return _D



def is_possible(D):
    for x, c in D.items():
        if c == "." and not get_possible(x, D):
            return False
    return True

def do_forced_moves(D):
    D = D.copy()
    keep_going = True
    while keep_going:
        keep_going = False
        for x, c in D.items():
            if c == ".":
                ps = get_possible(x, D)
                if not ps:
                    return
                if len(ps) == 1:
                    D = step(D, x, ps[0])
                    keep_going = True
    return D

def get_cost(D):
    s = 0
    for x, c in D.items():
        if c not in  "#.":
            p = [2, 3, 5, 7, 11, 13]["|-F7LJ".index(c)]
            s += p * (1 + int(x.real) * 1000 - int(x.imag)) 
    return s


def solve(D):
    if '.' not in D.values():
        return D
    for x, c in D.items():
        if c == '.':
            possibles = get_possible(x, D)
            nxt = do_forced_moves(step(D, x, possibles[0]))
            if nxt:
                solution = solve(nxt)
                if solution:
                    return solution
    

D = do_forced_moves(D)
print(get_cost(D))


print(get_cost(solve(D)))


a1 = 0
a2 = None

print_answers(a1, a2, day=9)

solve(D)


# 1853455

# 2600132155 low
# 3871362485 low