"""Verify the quadrature and interpolation nodes in ellipse-edge-constants.h.
Uses only Python's standard library and exact fractions."""
import re
from pathlib import Path
from fractions import Fraction as F
s = Path(__file__).with_name("ellipse-edge-constants.h").read_text()
D = 10**18

def row(name):
    return list(map(int, re.search(rf"{name}\[\] = \{{([^}}]+)\}}", s).group(1).split(",")))

def legendre(n,x):
    q,p = F(1),x
    for k in range(2,n+1): q,p = p,((2*k-1)*x*p-(k-1)*q)/k
    return p

def cheb(n,x):
    q,p = F(1),x
    for _ in range(2,n+1): q,p = p,2*x*p-q
    return p

def imul(a,b):
    t=[x*y for x in a for y in b]
    return min(t),max(t)

def isub(a,b):
    return a[0]-b[1],a[1]-b[0]

def iscale(a,k):
    return imul(a,(F(k),F(k)))

def ilegendre(n,x):
    q,p = (F(1),F(1)),x
    for k in range(2,n+1):
        q,p=p,iscale(isub(iscale(imul(x,p),2*k-1),iscale(q,k-1)),F(1,k))
    return p

nodes,weights=row('gau_x'),row('gau_w')
assert len(nodes)==len(weights)==12 and all(x+1<y for x,y in zip(nodes,nodes[1:]))
for x,w in zip(nodes,weights):
    lo,hi=2*F(x,D)-1,2*F(x+1,D)-1
    sign=legendre(12,lo)
    assert sign*legendre(12,hi)<0
    for k in range(90):
        m=(lo+hi)/2
        val=legendre(12,m)
        assert val!=0
        if sign*val>0:lo=m
        else:hi=m
    p=ilegendre(11,(lo,hi))
    q=iscale(imul(p,p),144)
    assert q[0]>0
    wlo,whi=imul(isub((F(1),F(1)),imul((lo,hi),(lo,hi))),(1/q[1],1/q[0]))
    assert F(w,D)<wlo<=whi<F(w+1,D)
nodes=row('cheb_n')
assert len(nodes)==16 and all(x+1<y for x,y in zip(nodes,nodes[1:]))
for x in nodes:
    assert cheb(16,2*F(x,D)-1)*cheb(16,2*F(x+1,D)-1)<0
print("PASS: exact Gauss-Legendre and near-Chebyshev enclosures")
