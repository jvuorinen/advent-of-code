from collections import defaultdict
from math import sqrt
from utils import read, print_answers


def parse_grid(raw):
    G = defaultdict(set)
    for line in raw:
        a, _b = line.split("-")
        for b in _b.split(','):
            G[a].add(b)
            G[b].add(a)

    # Untangle by going through points in a snake pattern
    node = min(G, key=lambda x: len(G.get(x)))
    P = {}
    seen = set()
    size = int(sqrt(len(G.keys())))
    loc = 0j
    dir = 1
    for _ in range(size):
        for _ in range(size):
            P[loc] = node
            seen.add(node)
            neighbors = G[node] - seen
            node = max(neighbors, key=lambda n: (len(G[n] & seen), -len(G[n]))) if neighbors else None
            loc += dir
        dir *= -1
        loc += (dir + 1j)
    return P


def solve_2(P):
    P = P.copy()
    get_position = lambda node: next(a for a, b in P.items() if b==node)
    for _ in range(2): 
        for _ in range(4):
            t1 = (47+30j) - get_position('1')
            t2 = (29+59j) - get_position('2')
            t3 = (56+35j) - get_position('3')
            if t1 == t2 == t3:
                P = {a + t1: b for a, b in P.items()}
                p = get_position('2026')
                return f"{int(p.real)},{int(p.imag)}"
            P = {a * 1j: b for a, b in P.items()}  # rotate 90
        P = {a.conjugate(): b for a, b in P.items()}  # flip


raw = read(2026, 6).split("\n")
P = parse_grid(raw)

a1 = P[20+20j]
a2 = solve_2(P)

print_answers(a1, a2, day=6)
