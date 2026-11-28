from itertools import combinations, permutations
from math import comb
from collections import Counter
from fractions import Fraction

P4 = []
for p in permutations(range(4)):
    parity = sum(p[i] > p[j] for i,j in combinations(range(4),2)) % 2
    P4.append((1 - 2*parity,p))

def exact_counts(n):
    N = n-1
    C = comb(2*n,n)//(n+1)
    K = lambda d: comb(N,d) if 0 <= d <= N else 0
    def cdf(h):
        H = h+2
        starts = (H+1,H,1,0)
        total = 0
        for x in range(H,H+N+1):
            for y in range(N+1):
                if x-y < 2:
                    continue
                ends = (x+1,x,y+1,y)
                v = [[K(b-a) for b in ends] for a in starts]
                total += sum(s*v[0][p[0]]*v[1][p[1]]*v[2][p[2]]*v[3][p[3]] for s,p in P4)
        return total
    f = [cdf(h) for h in range(N+1)]
    assert f[-1] == C*C
    return [f[0]]+[b-a for a,b in zip(f,f[1:])]

def classical_counts(n):
    records = Counter()
    for p in permutations(range(1,n+1)):
        if any(p[i]>p[j]>p[k] for i,j,k in combinations(range(n),3)):
            continue
        top=0; rec=[]
        for a in p:
            rec.append(int(a>top))
            top=max(a,top)
        records[tuple(rec)] += 1
    result = [0]*n
    for a,A in records.items():
        for b,B in records.items():
            cur=mx=0
            for aa,bb in zip(reversed(a),reversed(b)):
                cur += 1-aa-bb
                mx = max(mx,cur)
            result[mx] += A*B
    return result

for n in range(2,8):
    d=exact_counts(n)
    assert d==classical_counts(n)
    print(n,d)
for n in (10,20,30,40):
    d=exact_counts(n)
    mean=Fraction(sum(i*a for i,a in enumerate(d)),sum(d))
    print(n, float(mean), float(mean)/(n**.5))
