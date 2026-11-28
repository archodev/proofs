from math import comb
n, k, p = 68, 34, 17
d = comb(n, 2)
N = comb(n - 1, k - 1)
U = sum(comb(n - 1, j) for j in range(p))
assert (d, N, U) == (2278, 14226520737620288370, 1600383346290116)
assert N // U == 8889 and N >= 2*d*U
