from sympy import Poly, expand, gcd, symbols
P = [(0,0), (3,0), (3,1), (1,3), (0,2)]
t = symbols('t')
def area(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def w(Q):
    return [expand(area(Q[(i+1)%4],Q[(i+2)%4],Q[(i+3)%4]))
            for i in range(4)]
# Positive determinant for each cyclically ordered triple proves strict convexity.
from itertools import combinations
assert all(area(P[i],P[j],P[k]) > 0
           for i,j,k in combinations(range(5),3))
count=0
for i in range(5):
    A,B,C,D,E=P[i:]+P[:i]
    X=tuple(c+(d-c)*t for c,d in zip(C,D))
    a,b=w([A,B,C,X]),w([A,X,D,E])
    for sign in (1,-1):
        for j in range(4):
            f=[Poly(a[0]*b[(j+sign*k)%4]-a[k]*b[j],t)
               for k in (1,2,3)]
            assert gcd(gcd(f[0],f[1]),f[2]).monic().as_expr() == 1
            count += 1
print(count) # 40
