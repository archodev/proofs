from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor

A = {1, 2, 3}
B = range(8, 13)
swaps = [(1, 4), (1, 5), (2, 6), (3, 7), (1, 6), (1, 7)]
def P(I):
    return tuple(4 * (k in I) - 1 for k in range(1, 13))
def dot(a, b):
    return sum(x*y for x, y in zip(a, b))
def add(*vecs):
    return tuple(map(sum, zip(*vecs)))
def scale(r, a):
    return tuple(r*x for x in a)

vectors = [P(A)] + [P((A - {i}) | {j}) for i, j in swaps]
vectors += [scale(-1, P(J)) for J in combinations(B, 3)]
assert all(sum(p) == 0 and dot(p, p) == 36
           and len({k % 4 for k in p}) == 1 and p[0] % 2 for p in vectors)
u0, *us = [scale(F(1, 6), p) for p in vectors]
a = [scale(F(1, 2), add(u0, scale(-1, u))) for u in us]
w = [-6, -6, -8, -8, 2, 2] + [1] * 10
n = len(w)
assert add(scale(2, u0), *(scale(k, ai) for k, ai in zip(w, a))) == (0,) * 12
x = [dot(ai, ai) for ai in a]
X = [[dot(ai, aj) for aj in a] for ai in a]
assert x == [F(2, 9)] * 6 + [F(1, 3)] * 10
assert all(dot(u0, ai) == xi for ai, xi in zip(a, x))
assert all(max(0, x[i]+x[j]-1) <= X[i][j] <= min(x[i],x[j])
           for i in range(n) for j in range(n))
v0 = F(199, 100)
value = (floor(v0*v0) + sum(ceil(w[i]**2 + 2*v0*w[i])*x[i] for i in range(n))
         + sum(ceil(2*w[i]*w[j])*X[i][j] for i, j in combinations(range(n), 2)))
assert value == F(-1, 9)
print('Exact E-CG value:', value)
