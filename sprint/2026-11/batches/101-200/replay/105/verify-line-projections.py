from collections import Counter
from itertools import combinations, permutations, product
from math import gcd

seeds = [
    (-4,-4,3), (-4,-4,-1), (-4,-3,-2), (-4,-3,2), (-4,-3,0),
    (-4,-2,-1), (-4,-2,1), (-4,-1,0), (-3,-3,3), (-3,-3,2),
    (-3,-3,-1), (-3,-3,0), (-3,-2,-1), (-3,-1,1), (-3,-1,0),
    (-2,-2,-1), (-2,-1,1), (-2,-1,0),
]
signs = [s for s in product((-1, 1), repeat=3) if s[0]*s[1]*s[2] == 1]
S = {tuple(s[i]*u[i] for i in range(3))
     for v in seeds for u in permutations(v) for s in signs}
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def direction(v):
    g = gcd(*v)
    if next(x for x in v if x != 0) < 0:
        g = -g
    return tuple(x//g for x in v)
p0,p1,p2,p3 = (-4,-4,3),(-4,-4,-1),(-4,-3,-2),(-3,-4,-2)
assert {p0,p1,p2,p3} <= S
assert dot(sub(p1,p0), cross(sub(p2,p0),sub(p3,p0))) == 4
D = {direction(sub(a,b)) for a,b in combinations(S,2)}
h = Counter(len({cross(a,d) for a in S}) for d in D)
assert len(S) == 316 and len(D) == 1597
assert not any(i % 2 for i in h)
assert set(a[0] for a in S) == set(range(-4,5))
print(sorted(h.items()))

from collections import defaultdict
A = sorted(S)
bydir = defaultdict(list)
for i,j in combinations(range(len(A)),2):
    diff = sub(A[j],A[i])
    d = direction(diff)
    k = next(t for t in range(3) if d[t])
    bydir[d].append((i,j,diff[k]//d[k]))
prime, piv = 1009, {}
for pairs in sorted(bydir.values(),key=len,reverse=True):
    i0,j0,g0 = pairs[0]
    for i,j,g in pairs[1:]:
        v = [0]*len(A)
        v[i] -= g0
        v[j] += g0
        v[i0] += g
        v[j0] -= g
        for t in range(len(A)):
            x = v[t] % prime
            if x == 0:
                continue
            if t not in piv:
                inv = pow(x,-1,prime)
                piv[t] = [(y*inv) % prime for y in v]
                break
            w = piv[t]
            for u in range(t,len(A)):
                v[u] = (v[u]-x*w[u]) % prime
        if len(piv)==312: break
    if len(piv)==312: break
assert len(piv)==312
