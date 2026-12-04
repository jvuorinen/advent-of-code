from utils import read, print_answers


def solve(code):
    return next(
        size for size in range(1, len(code) + 1)
        if all(
            len(
                {code[j] for j in range(i, len(code), size)} - {"?"}
            ) <= 1 for i in range(size)
        )
    )


raw = read(2026, 4).split("\n")

a1 = sum(map(solve, raw))
a2 = solve("".join(raw))

print_answers(a1, a2, day=4)
