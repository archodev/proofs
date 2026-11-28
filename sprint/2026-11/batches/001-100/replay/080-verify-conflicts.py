from collections import Counter
from itertools import product

rows = """
01 0000; 01 0001; 01 0110; 01 0111; 12 1220; 12 1221;
12 2220; 12 2221; 13 2012; 13 2102; 13 2122; 23 0022;
23 0122; 23 0222; 23 1012; 23 1102; 23 1222.
"""
forbidden = []
for row in rows.strip().rstrip(".").split(";"):
    ij, digits = row.split()
    pair = set(map(int, ij))
    others = iter((1, 2))
    a = tuple(map(int, digits))
    b = tuple(0 if i in pair else next(others) for i in range(4))
    forbidden.append((a, b))

levels = Counter()
load_per_right = [0] * len(forbidden)
for word in product(range(3), repeat=4):
    count = 0
    for j, (a, b) in enumerate(forbidden):
        if {b[i] for i in range(4) if a[i] == word[i]} == {0, 1, 2}:
            count += 1
            load_per_right[j] += 1
    levels[count] += 1
assert len(forbidden) == 17 and load_per_right == [5] * 17
assert levels == Counter({1: 77, 2: 4})
print("17 right vertices cover all 81 words:", sorted(levels.items()))
