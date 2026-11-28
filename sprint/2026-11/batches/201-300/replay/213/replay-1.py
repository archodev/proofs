from itertools import product
K = (1, 3, 5, 7, 15, 21, 35, 105)
Dmax = 12 + 104*(8+12+24+48)
ceiling = 105*Dmax//2

def norm_bound(a,b,c):
    return max(5**a*7**b, 3**a*7**c, 3**b*5**c)

def accept(a,b,c,d):
    D = 12+8*a+12*b+24*c+48*d
    if norm_bound(a,b,c) > 105*D//2:
        return False
    e = (a+b+c-d-3, 1-a-b+d, 1-a-c+d, 1-b-c+d,
         a-d, b-d, c-d, d)
    accum = [[1]+[0]*(k-1) for k in K]
    half = 1
    for n in range(1,D//2+1):
        s = -sum(v*k*row[n%k] for k,v,row in zip(K,e,accum))
        f, rem = divmod(s,n)
        assert rem == 0
        if f < 0:
            return False
        if n == D//2:
            return 2*half+f == 105
        half += f
        if 2*half > 105:
            return False
        for k,row in zip(K,accum):
            row[n%k] += f
    raise AssertionError

tested = 0
solutions = []
for a,b,c in product(range(9),range(7),range(7)):
    if norm_bound(a,b,c)>ceiling:
        continue
    for d in range(max(0,a+b+c-3),105):
        tested += 1
        if accept(a,b,c,d):
            solutions.append((a,b,c,d))
assert tested == 19638
assert len(solutions) == 40
print(solutions)
