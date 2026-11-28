from itertools import combinations
from math import isqrt
P = 1_000_003
assert all(P % d for d in range(2, isqrt(P)+1))
r = 7
points = range(1, 1 << r)
coordinates = list(combinations(range(r), 2))
components = {a: [i for i in range(r) if (a >> i) & 1] for a in points}
table = {(i,j): (-1 if i > j else 1) * (1 << k)
         for k,(a,b) in enumerate(coordinates) for i,j in ((a,b),(b,a))}
pairs = [(a,b) for a,b in combinations(points,2) if not (a & b)]
triples = [(a,b,c) for a,b,c in combinations(points,3)
           if not ((a & b) | (a & c) | (b & c))]
counts = {a: [0, 0] for a in points}
for a,b in pairs:
    counts[a | b][0] += 1
for a,b,c in triples:
    counts[a | b | c][1] += 1
assert len(pairs) == 966 and len(triples) == 1701
assert sum(a-b>1 for a,b in counts.values()) == 35
assert sum(b-a>1 for a,b in counts.values()) == 29
assert sum(abs(a-b)>1 for a,b in counts.values()) == 64
index = {pair:j for j,pair in enumerate(pairs)}
def omega(a,b):
    return sum(table[i,j] for i in components[a] for j in components[b])
def rank(rows):
    pivots = {}
    for values in rows:
        row = [v % P for v in values]
        for j, v in enumerate(row):
            if not v: continue
            if j in pivots:
                ref = pivots[j]
                for k in range(j,len(row)):
                    row[k] = (row[k] - v*ref[k]) % P
            else:
                u = pow(v,-1,P)
                pivots[j] = [x*u % P for x in row]
                break
    return len(pivots)
def d2_rows():
    for a,b,c in triples:
        row = [0]*len(pairs)
        def add(x,y,v):
            if x>y: x,y,v=y,x,-v
            row[index[x,y]] += v
        add(b,c,omega(a,b|c))
        add(a,c,-omega(b,a|c))
        add(a,b,omega(c,a|b))
        add(a|b,c,-omega(a,b))
        add(a|c,b,omega(a,c))
        add(b|c,a,-omega(b,c))
        yield row
def aug_rows():
    for a,b in pairs:
        v = omega(a,b)
        assert v
        row = [0]*len(points)
        row[a-1] = row[b-1] = v
        row[(a|b)-1] = -v
        for i,j in coordinates:
            row.append(((a>>i)&1)*((b>>j)&1) - ((b>>i)&1)*((a>>j)&1))
        row.append(v**3)
        yield row
assert rank(d2_rows()) == 825
assert rank(row[:127] for row in aug_rows()) == 120
assert rank(row[:-1] for row in aug_rows()) == 140
assert rank(aug_rows()) == 141
print('invariant H2 dimension 21; both possible p counts 35 and 29 exceed it')
