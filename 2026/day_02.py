from utils import read, print_answers


def solve(code, part1, d=0, Q=None):
    Q = Q or "oygbvr"
    if not code:
        return d
    code = code if part1 else "".join(sorted(list(code), key=Q.index)[::-1])
    i = Q.index(code[0]) + 1
    return solve(code[1:], part1, d+i, Q[i:] + Q[:i])


code = read(2026, 2)

a1 = solve(code, True)
a2 = solve(code, False)

print_answers(a1, a2, day=2)