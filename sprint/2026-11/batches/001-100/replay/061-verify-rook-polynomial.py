from itertools import combinations

lam = (10,9,7,7,7,7,7,2,1,1)
mu  = (3,3,2,0,0,0,0,0,0,0)
B = [[mu[i] < j <= lam[i] for j in range(1,11)] for i in range(10)]
target = ((False,True,True),(True,True,True),(True,True,False))
triples = list(combinations(range(10),3))
assert all(tuple(tuple(B[i][j] for j in J) for i in I) != target
           for I in triples for J in triples)

# Direct subset-pair enumeration, independent of the recurrence.
a = []
for k in range(11):
    S = list(combinations(range(10),k))
    a.append(sum(all(B[i][j] for i,j in zip(I, reversed(J)))
                 for I in S for J in S))
assert a == [1,50,722,4237,11395,14566,8793,2428,256,6,0]

def at_minus_two(d):
    coeff = a[:]
    for _ in range(d):
        coeff = [i*coeff[i] for i in range(1,len(coeff))]
    return sum(c*(-2)**i for i,c in enumerate(coeff))
f,d,dd = (at_minus_two(k) for k in range(3))
assert (f,d,dd) == (-467,-186,-13384)
assert d*d-f*dd == -6215732
print(a,(f,d,dd),d*d-f*dd)
