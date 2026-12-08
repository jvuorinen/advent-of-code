from re import findall
from utils import read, print_answers

seed, _i, _ln = findall(r": (.+)", read(2026, 8))
i = int(_i) - 1
ln = int(_ln)

def solve(i):
    if i < len(seed):
        return seed[i]
    b = int(0.5 * (-1 + (1 - 8 * (len(seed) - i)) ** 0.5))  # batch number
    batch_start = b * (b+1) / 2 + len(seed)
    relative = int(i - batch_start)
    return solve(b + (b - relative))

a1 = "".join(map(solve, range(i, i + ln)))
a2 = "".join(map(solve, range(i + 100000000000000, i + ln + 100000000000000)))

print_answers(a1, a2, day=8)
