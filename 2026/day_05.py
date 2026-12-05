import sys
from utils import read, print_answers

sys.setrecursionlimit(10_000)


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


def solve(x=0, seen=None, p=0, pmax=None):
    seen = seen or set()
    if (x in seen) or (x > 9999) or (p > pmax):
        return
    seen.add(x)
    for b in buttons:
        solve(press(x, b), seen, p + 1, pmax)
    return sum(seen)


buttons = read(2026, 5).split(" ")

a1 = solve(pmax=3)
a2 = solve(pmax=9999)

print_answers(a1, a2, day=5)
