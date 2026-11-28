#!/usr/bin/env python3
"""Exact 8-face existence certificate; standard Python only."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
S=1<<140
def ceil(a,b): return -((-a)//b)
class IV:
    # endpoints are integers in units of 2**-140.
    def __init__(self,a,b): self.a,self.b=a,b
    @staticmethod
    def box(a,b):
        a,b=Q(a)*S,Q(b)*S
        return IV(a.numerator//a.denominator,ceil(b.numerator,b.denominator))
    @staticmethod
    def exact(a): return a if isinstance(a,IV) else IV.box(a,a)
    def __neg__(self): return IV(-self.b,-self.a)
    def __add__(self,z):
        z=IV.exact(z); return IV(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __sub__(self,z): return self+-IV.exact(z)
    def __rsub__(self,z): return -self+z
    def __mul__(self,z):
        z=IV.exact(z); q=[a*b for a in (self.a,self.b) for b in (z.a,z.b)]
        return IV(min(q)//S,ceil(max(q),S))
    __rmul__=__mul__
    def recip(self):
        assert self.a*self.b>0
        return IV(S*S//self.b,ceil(S*S,self.a))
    def __truediv__(self,z): return self*IV.exact(z).recip()
    def __pow__(self,p):
        assert p==2
        return IV((min(self.a*self.a,self.b*self.b) if self.a*self.b>0 else 0)//S,
                  ceil(max(self.a*self.a,self.b*self.b),S))
    def sqrt(self):
        assert self.a>=0
        a,b=isqrt(self.a*S),isqrt(self.b*S)
        return IV(a,b+(b*b<self.b*S))
    def mag(self): return Q(max(-self.a,self.b),S)
    def mid(self): return Q(self.a+self.b,2*S)
    def info(self): return float(Q(self.a,S)),float(Q(self.b,S))
data=json.loads(Path(__file__).with_name('witness.json').read_text())
C=[Q(x) for x in data['planes']]
J=data['active']
N=len(J)
r=Q(1,10**15)
Z=IV.exact(0); O=IV.exact(1)
class AD:
    def __init__(self,v,d=None):
        self.v=IV.exact(v); self.d=[Z]*N if d is None else d
    @staticmethod
    def of(x): return x if isinstance(x,AD) else AD(x)
    def __neg__(self): return AD(-self.v,[-x for x in self.d])
    def __add__(self,z):
        z=AD.of(z); return AD(self.v+z.v,[a+b for a,b in zip(self.d,z.d)])
    __radd__=__add__
    def __sub__(self,z): return self+-AD.of(z)
    def __rsub__(self,z): return -self+z
    def __mul__(self,z):
        z=AD.of(z); return AD(self.v*z.v,[a*z.v+self.v*b for a,b in zip(self.d,z.d)])
    __rmul__=__mul__
    def __truediv__(self,z):
        z=AD.of(z); q=z.v.recip(); v=self.v*q
        return AD(v,[(a-v*b)*q for a,b in zip(self.d,z.d)])
    def __pow__(self,p):
        assert p==2
        return AD(self.v**2,[2*self.v*d for d in self.d])
    def sqrt(self):
        v=self.v.sqrt(); return AD(v,[d/(2*v) for d in self.d])
def cross(a,b):
    return [a[(k+1)%3]*b[(k+2)%3]-a[(k+2)%3]*b[(k+1)%3] for k in range(3)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sub(a,b): return [x-y for x,y in zip(a,b)]
n=6
F=[list(range(n)),list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]
I=[[j,2+(i-1)%n,2+i] for j in range(2) for i in range(n)]
def calc(g):
    P=[g[i:i+3] for i in range(0,len(g),3)]
    V=[]
    for i in I:
        a,b,c=[P[k] for k in i]
        X,Y,Z=cross(b,c),cross(c,a),cross(a,b)
        det=dot(a,X)
        V.append([(x+y+z)/det for x,y,z in zip(X,Y,Z)])
    L=[]; A=[]
    for f in F:
        W=[V[i] for i in f]
        T=list(zip(W,W[1:]+W[:1]))
        L.append([sum((x-y)**2 for x,y in zip(a,b)).sqrt() for a,b in T])
        A.append(sum(sum(c)**2 for c in zip(*(cross(a,b) for a,b in T))).sqrt()/2)
    E=list(map(sum,L))
    return [e-E[0] for e in E[1:]]+[a-A[0] for a in A[1:]],P,V,L,A,E
def inverse(a):
    a=[list(row)+[Q(i==j) for j in range(N)] for i,row in enumerate(a)]
    for i in range(N):
        k=max(range(i,N),key=lambda k:abs(a[k][i]))
        a[i],a[k]=a[k],a[i]
        q=a[i][i]; assert q
        a[i]=[v/q for v in a[i]]
        for j in range(N):
            if j!=i:
                q=a[j][i]; a[j]=[b-q*c for b,c in zip(a[j],a[i])]
    return [row[N:] for row in a]
def X(r):
    g=[AD(q) for q in C]
    for k,i in enumerate(J):
        g[i]=AD(IV.box(C[i]-r,C[i]+r),[O if j==k else Z for j in range(N)])
    return g
f0,*_=calc(X(0))
f,P,V,L,A,E=calc(X(r))
M=[[IV.exact(q) for q in row]
   for row in inverse([[q.mid() for q in h.d] for h in f0])]
# M encloses the exact inverse of the midpoint Jacobian.
l1=max(sum((IV.exact(i==j)-sum(M[i][k]*f[k].d[j] for k in range(N))).mag()
           for j in range(N)) for i in range(N))
l0=max(sum(M[i][k]*f0[k].v for k in range(N)).mag() for i in range(N))
assert l1<Q(1,10**9)
assert l0<Q(1,10**22)
assert l0+l1*r<r
print("contraction norm <",float(l1),"center shift <",float(l0))
# nonincident halfplanes strictly exclude equality; each listed vertex is
# intersection of three nonparallel planes, otherwise AD division failed.
mx=max(dot(x,p).v.b for i,x in enumerate(V) for j,p in enumerate(P) if j not in I[i])
assert mx*3<2*S
print("maximum nonincident p.v <",float(Q(mx,S)))
for k,f in enumerate(F):
    W=[V[i] for i in f]
    turns=[dot(cross(sub(b,a),sub(c,b)),P[k]).v for a,b,c in zip(W,W[1:]+W[:1],W[2:]+W[:2])]
    assert all(t.a>0 for t in turns) or all(t.b<0 for t in turns)
mins=[IV(min(l.v.a for l in ls),min(l.v.b for l in ls)) for ls in L]
for i,f in enumerate(F):
    for j in range(i):
        if len(f)==len(F[j]):
            assert (mins[i]-mins[j]).a>0 or (mins[i]-mins[j]).b<0
print("common area",A[0].v.info(),"common perimeter",E[0].v.info())
print("shortest sides",*[q.info() for q in mins])
print("PASS")

