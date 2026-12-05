from itertools import combinations, permutations, product, count, cycle
from functools import reduce, cache
from collections import Counter, defaultdict, deque
from math import prod
import numpy as np
from re import findall
import networkx as nx
from tqdm import tqdm
from random import sample
from utils import read, print_answers

# buttons = read().split(" ")
buttons = read(2026, 5).split(" ")

def press(x, button):
    todo = button[1:-1]
    if todo[0] == "*":
        return x * int(todo[1:])
    if todo[0] == "/":
        return x // int(todo[1:])
    elif todo == "oct":
        return int(oct(x)[2:])
    elif todo == "bksp":
        return int(str(x)[:-1] or 0) 
    elif "->" in todo:
        a, b = todo.split("->")
        return int(str(x).replace(a, b))
    else:
        return int(str(x) + todo)

stuff = set()
for i in range(0, 4):
    for prm in product(buttons, repeat=i):
        x = 0
        for b in prm:
            x = press(x, b)
        stuff.add(x)
        # print(prm, x)

a1 = sum(stuff)
a2 = None

print_answers(a1, a2, day=5)
