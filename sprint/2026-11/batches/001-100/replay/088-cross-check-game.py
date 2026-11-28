from functools import lru_cache
from itertools import combinations

names = {(): 0}
min_n = {}
for n in range(3, 7):
    base = list(combinations(range(n), 2))
    for mask in range(1, 1 << len(base)):
        E = [edge for i, edge in enumerate(base) if mask >> i & 1]
        nbr = [1 << v for v in range(n)]
        for u,v in E:
            nbr[u] |= 1 << v
            nbr[v] |= 1 << u
        seen = 1
        while True:
            new = seen
            for v in range(n):
                if seen >> v & 1:
                    new |= nbr[v]
            if new == seen:
                break
            seen = new
        if seen != (1 << n)-1:
            continue
        hit = [sum(1 << j for j,(u,v) in enumerate(E)
                   if nbr[w] & ((1 << u) | (1 << v))) for w in range(n)]
        @lru_cache(None)
        def signature(X):
            opt = tuple(sorted({signature(X & ~h) for h in hit if X & h}))
            return names.setdefault(opt, len(names))
        t = signature((1 << len(E))-1)
        min_n.setdefault(t, n)
assert names == {():0, (0,):1, (0,1):2, (0,1,2):3,
                 (1,):4, (0,2):5, (1,2,3):6, (1,2):7, (2,):8}
assert min_n == {1:3,2:4,3:5,4:5,5:6,6:6,7:6,8:6}
