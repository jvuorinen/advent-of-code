from re import findall
from utils import read, print_answers

seed, a, b = findall(r": (.+)", read(2026, 8))
a = int(a)
b = int(b)


def get_batch_number(i):
    if i < len(seed):
        return 0
    return int(0.5 * (-1 + (1 - 8 * (len(seed) - i)) ** 0.5))


def triangle(i):
    return i * (i+1) / 2

def solve(i):
    if i < len(seed):
        return seed[i]
    batch = get_batch_number(i)
    start_idx = len(seed) + triangle(batch)
    relative = int(i - start_idx)
    
    return solve(batch + (batch - relative))

a1 = "".join(map(solve, range(a-1, a-1 +b)))
a2 = "".join(map(solve, range(a-1 + 100000000000000, a-1 + 100000000000000 +b)))

print_answers(a1, a2, day=8)

# pqrpnrkjpnhgkjpq
# rhgkkrnhgkjpqrhg