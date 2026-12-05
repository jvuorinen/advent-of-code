from utils import read, print_answers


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


def solve(pmax):
    seen = set()
    todo = [0]
    for _ in range(pmax+1):
        _todo = []
        for x in todo:
            if x > 9999:
                continue
            seen.add(x)
            for b in buttons:
                if (_x := press(x, b)) not in seen:
                    _todo.append(_x)
        todo = _todo
    return sum(seen)


buttons = read(2026, 5).split(" ")

a1 = solve(3)
a2 = solve(9999)

print_answers(a1, a2, day=5)
