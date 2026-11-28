from itertools import combinations
from sympy import symbols, prod, Rational, Poly, expand

def e(X,k):
    return sum(prod(c) for c in combinations(X,k))

c=symbols("c0:4")
A,E,F,G=[e(c,k) for k in range(1,5)]
assert expand(prod(c[i]+c[j] for i,j in combinations(range(4),2))-
              (A*E*F-F**2-A**2*G))==0

B=symbols("B0:5")
w=B[-1]
h=(sum(B)/2-w)/2
c=[b-h for b in B[:-1]]
P=(w*(h-1)**2+w**2*(h-1)+w*e(c,2)-e(c,3))*prod(B[:-1])\
   -2*h*prod(c[i]+c[j] for i,j in combinations(range(4),2))
a,b,c,d,f=[e(B,k) for k in range(1,6)]
Ps=a**7/128-a**5*b/16+a**4*c/8+a**3*b**2/8-a**3*d/8-a**2*b*c/2\
   -a**2*f/4+a*b*d/2+a*c**2/2-a*f/2+b*f-c*d+f
assert Poly(P-Ps,*B,domain="QQ").is_zero
n=symbols("n")
assert expand(P.subs(dict.fromkeys(B,2*n))-n**5*(205*n**2-160*n+32))==0
