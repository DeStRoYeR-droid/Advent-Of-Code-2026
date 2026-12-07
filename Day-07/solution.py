import re
import numpy as np

# Each line becomes a linear equation
equations = []
with open("./input.txt", "r") as f:
    for line in f:
        line = line.strip()
        if m := re.fullmatch(r"(\w+) is at ([-+\d]+),([-+\d]+)", line):
            n, x, y = m.groups()
            equations.append(([(n, 1)], (int(x), int(y))))
        elif m := re.fullmatch(r"(\w+) is ([-+\d]+),([-+\d]+) from (\w+)", line):
            n, dx, dy, s = m.groups()
            equations.append(([(n, 1), (s, -1)], (int(dx), int(dy))))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", line):
            n, a, b = m.groups()
            equations.append(([(n, 2), (a, -1), (b, -1)], (0, 0)))

names = {n: i for i, n in enumerate({n for terms, _ in equations for n, _ in terms})}
A = np.zeros((len(equations), len(names)))
B = np.array([value for _, value in equations], dtype=float)
for i, (terms, _) in enumerate(equations):
    for n, c in terms:
        A[i, names[n]] += c

# Solve the axes
sol, *_ = np.linalg.lstsq(A, B, rcond=None)
assert np.allclose(A @ sol, B), "The instructions contradict each other"

for part, target in ((1, "SHOVEL"), (2, "X")):
    x, y = sol[names[target]]
    print(f"Result for part {part} = {round(x)},{round(y)}")