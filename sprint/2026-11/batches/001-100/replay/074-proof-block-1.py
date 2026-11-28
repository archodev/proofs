from itertools import product, permutations

rows = (1, 2, 4, 8)
masks = tuple(m for m in range(1, 16) if m.bit_count() >= 2)
splits = (3, 5, 9)
sig = {m: tuple(int(bool(m & r)) for r in rows)
          + tuple(int(bool(m & r) and bool(m & (15 ^ r))) for r in splits)
       for m in masks}
relab = [{m: sum(1 << p[i] for i in range(4) if m >> i & 1)
          for m in masks} for p in permutations(range(4))]
patterns = set()
for counts in product(range(3), repeat=len(masks)):
    w = tuple(m for m, c in zip(masks, counts) for _ in range(c))
    d = [sum(sig[m][j] for m in w) for j in range(7)]
    if min(d) < 2:
        continue
    if any(all(d[j] > 2 or not sig[m][j] for j in range(7)) for m in w):
        continue
    patterns.add(min(tuple(sorted(p[m] for m in w)) for p in relab))

F = {
(3, 13, 14): (4, -4, -4, 2, 2, 4, -2, -2),
(3, 13, 15): (2, -2, 1, 1, -2, -3, 2, -1, 2),
(7, 11, 13): (2, -1, -1, 1, 1, -2, -3, 1, 2),
(7, 11, 15): (4, -3, -1, -1, 2, -1, -3, 1, 1, 1),
(3, 3, 13, 13): (-2, 2, 2, -2, -1, -1, 2, 1, 1, -2),
(3, 5, 9, 14): (-1, 1, 2, -2, -1, 1, -1, 2, -1),
(3, 5, 9, 15): (2, -2, 1, -1, -1, 1, -2, 2, 1, -1),
(3, 5, 10, 12): (-1, 1, 1, -1, -1, 1, 1, -1),
(3, 5, 10, 13): (-1, 1, -1, 1, -1, 1, 2, -1, -1),
(3, 5, 10, 15): (3, -3, -2, 2, 1, -1, -1, 2, -2, 1),
(3, 5, 11, 13): (2, -2, 2, -2, -1, 2, -1, -3, 2, 1),
(3, 5, 14, 14): (-3, 3, 3, -3, -1, 2, -1, -2, 1, 1),
(3, 7, 12, 13): (1, -1, -3, 1, 2, -1, 1, 2, -1, -1),
(3, 7, 13, 13): (1, -1, -2, 1, 1, 4, -2, -2, -3, 1, 2),
(7, 7, 11, 11): (4, -2, -2, -1, -1, 2, -4, 2, 2, 1, 1, -2),
(3, 3, 5, 9, 12): (-1, 1, 1, -1, -1, 1, 1, -1, -1, 1),
(3, 3, 5, 9, 13): (-1, 1, 1, -1, 1, -1, -2, 2, 1, 1, -2),
(3, 3, 5, 12, 13): (1, -1, -1, 1, 3, -3, 1, -1, -3, 2, 1),
(3, 3, 5, 5, 9, 9): (2, -2, -2, 2, -1, 1, 1, -1, -1, 1, 1, -1),
(3, 3, 5, 5, 10, 10): (-2, 2, 2, -2, 2, -2, -2, 2, 2, -2, -2, 2),
}
assert patterns == {(15,15)} | F.keys()
for ms, ws in F.items():
    k = 0
    rs = [0]*4
    for m in ms:
        cs = 0
        for i in range(4):
            if m >> i & 1:
                t = ws[k]
                k += 1
                assert 1 <= abs(t) <= 4
                rs[i] += t
                cs += t
        assert cs == 0
    assert k == len(ws) and rs == [0]*4
print(len(patterns), len(F))
