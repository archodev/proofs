from fractions import Fraction as F
from itertools import permutations

# Sparse bivariate polynomials, keys are (lambda exponent,w exponent).
def mul(P,Q):
    R={}
    for (i,j),a in P.items():
        for (k,l),b in Q.items():
            key=(i+k,j+l)
            R[key]=R.get(key,0)+a*b
    return {k:v for k,v in R.items() if v}

a=list(map(F,(0,2,3,F(61,65),1,-1,F(47,51))))
c=list(map(F,(2,3,F(427,65),F(-94,455),F(54,7),F(-427,51))))
assert len(set(a))==7 and all(c)

M={}
for i in range(7):
    M[i,i]={(1,0):F(1),(0,0):a[i]}
for i in range(6):
    M[i,i+1]={(0,1):F(1)}
    M[i+1,i]={(0,1):c[i]}
det={}
for perm in permutations(range(7)):
    if not all((i,j) in M for i,j in enumerate(perm)):
        continue
    inversions=sum(perm[i]>perm[j] for i in range(7) for j in range(i+1,7))
    term={(0,0):(-1)**inversions}
    for i,j in enumerate(perm):
        term=mul(term,M[i,j])
    for key,q in term.items():
        det[key]=det.get(key,0)+q
det={k:v for k,v in det.items() if v}

S={0,4,5}
assert S!={6-j for j in S}
first={(0,2):F(1),(3,0):F(1),(1,0):F(-1)}
second={(0,0):F(1)}
for i in set(range(7))-S:
    second=mul(second,{(1,0):F(1),(0,0):a[i]})
second.update({(2,2):F(-7097,663),(1,2):F(-97141,3315),
               (0,2):F(-59932,3315),(0,4):F(1586,255)})
assert det==mul(first,second)
print('Exact Leibniz determinant proves the nonreversal factor.')
