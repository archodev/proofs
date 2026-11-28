#!/usr/bin/env python3
"""Exact finite certificate for the Fibonacci closed-rich constant.
Only Python standard library; run with python3 proof.py.
"""
from fractions import Fraction as R
from functools import total_ordering

@total_ordering
class Q:
    """a+b*phi. Comparisons via a sign test in Q(sqrt(5))."""
    __slots__=('a','b')
    def __init__(self,a=0,b=0):
        self.a,self.b=R(a),R(b)
    @staticmethod
    def cast(x):
        return x if isinstance(x,Q) else Q(x)
    def __hash__(self):
        return hash(self.a) if not self.b else hash((self.a,self.b))
    def __eq__(self,t):
        t=Q.cast(t)
        return self.a==t.a and self.b==t.b
    def __lt__(self,t):
        t=Q.cast(t)
        x=2*(self.a-t.a)+(self.b-t.b)
        y=self.b-t.b
        if not y: return x<0
        if y>0: return x<0 and x*x>5*y*y
        return x<=0 or x*x<5*y*y
    def __add__(self,t):
        t=Q.cast(t)
        return Q(self.a+t.a,self.b+t.b)
    __radd__=__add__
    def __neg__(self):
        return Q(-self.a,-self.b)
    def __sub__(self,t):
        return self+-Q.cast(t)
    def __rsub__(self,t):
        return -self+t
    def __mul__(self,t):
        t=Q.cast(t)
        a,b,c,d=self.a,self.b,t.a,t.b
        return Q(a*c+b*d,a*d+b*c+b*d)
    __rmul__=__mul__
    def __truediv__(self,t):
        t=Q.cast(t)
        a,b=t.a,t.b
        norm=a*a+a*b-b*b
        return self*Q((a+b)/norm,-b/norm)
    def __rtruediv__(self,t):
        return Q.cast(t)/self
    def __repr__(self):
        return f'Q({self.a}, {self.b})'

PHI=Q(0,1)
D=2*PHI-3   # phi^(-3)
C=D/(1+2*D)/(1+2*D)
assert 10*C>1

def motifs():
    m=48
    w='L'
    while len(w)<8*m:
        w=''.join('LS' if c=='L' else 'L' for c in w)
    out=sorted({w[i:i+m] for i in range(len(w)-m+1)})
    assert len(out)==m+1
    return out

MOTIFS=motifs()

def geometry(w,p,q):
    t=[0]
    for c in w:
        t.append(t[-1]+(p if c=='S' else q))
    origin=t[10]
    t=[a-origin for a in t]
    g=t[11]
    out=[]
    for _ in range(4):
        ss=[]; ll=[]
        for a,b in zip(t,t[1:]):
            d=b-a
            assert d==p or d==q
            (ss if d==p else ll).append(a)
        out.extend([(p,2*p+q,ss),(p,p+2*q,ll)])
        t=ll
        p,q=q,p+q
    return g,out

def div(n,k):
    if isinstance(n,Q):
        return n/k
    return R(n,k)

def cells(w,p,q,lo,hi):
    g,scales=geometry(w,p,q)
    baseline=2*p*(q-p)
    # Rows outside this band contribute zero throughout the whole domain.
    scales=[(a,b,[t for t in ts if -a<=t<=g+hi-b+a]) for a,b,ts in scales]
    xs={0,g}; ys={lo,g+hi}
    for a,b,ts in scales:
        for t in ts:
            xs.update(v for v in (t,t+a) if 0<v<g)
            ys.update(v for v in (t+b-a,t+b) if lo<v<g+hi)
    xs=sorted(xs); ys=sorted(ys)
    for x0,x1 in zip(xs,xs[1:]):
        for y0,y1 in zip(ys,ys[1:]):
            if y1-x0<lo or y0-x1>hi:
                continue
            # Twice the midpoints, to avoid division.
            x=x0+x1; y=y0+y1
            A=B=E1=0; E0=baseline
            for a,b,ts in scales:
                s=r=0
                for t in ts:
                    if x>=2*(t+a) or y<=2*(t+b-a):
                        continue
                    v,u=(0,a) if x<=2*t else (-1,t+a)
                    z,h=(0,a) if y>=2*(t+b) else (1,a-t-b)
                    A+=(v-s)*z
                    B+=(v-s)*h
                    E1+=(u-r)*z
                    E0+=(u-r)*h
                    s,r=v,u
            yield (x0,x1,y0,y1),(A,B,E1,E0)

def extremal_points(rect,poly,lo,hi):
    x0,x1,y0,y1=rect
    A,B,E1,_=poly
    for x in (x0,x1):
        for y in (y0,y1):
            if lo<=y-x<=hi:
                yield x,y
    for n in (lo,hi):
        l=max(x0,y0-n); r=min(x1,y1-n)
        if l<=r:
            yield l,l+n
            yield r,r+n
            if A>0:
                x=div(-(A*n+B+E1),2*A)
                if l<=x<=r:
                    yield x,x+n

def prove_region(p,q,lo,hi,shift):
    seen=zeros=0
    for w in MOTIFS:
        for rect,poly in cells(w,p,q,lo,hi):
            A,B,E1,E0=poly
            for x,y in extremal_points(rect,poly,lo,hi):
                z=A*x*y+B*x+E1*y+E0
                d=y-x-shift
                deficit=z-C*d*d
                assert deficit>=0, (w,p,q,x,y,poly,rect,deficit)
                seen+=1
                zeros+=deficit==0
    return seen,zeros

def short_lengths():
    w='0'
    while len(w)<100:
        w=''.join('01' if c=='0' else '0' for c in w)
    def closed(v):
        if len(v)==1: return True
        for b in range(len(v)-1,0,-1):
            if v[:b]==v[-b:]:
                return all(v[i:i+b]!=v[:b] for i in range(1,len(v)-b))
        return False
    for n in range(1,8):
        W={w[i:i+n] for i in range(len(w)-n+1)}
        assert len(W)==n+1
        for u in W:
            z=len({u[i:j] for i in range(n) for j in range(i+1,n+1)
                   if closed(u[i:j])})
            assert z>=C*n*n

def check_upper_witness():
    motif='LLSLSLLSLSLLSLLSLSLLSLLSLSLLSLSLLSLLSLSLLSLLSLSL'
    assert motif in MOTIFS
    x=0
    y=2+5*PHI
    _,scales=geometry(motif,1,PHI)
    total=2*(PHI-1)
    for a,b,ts in scales:
        prev=0
        for t in ts:
            left=max(0,a-max(0,x-t))
            right=max(0,a-max(0,t+b-y))
            total+=(left-prev)*right
            prev=left
    assert total==PHI*(2+3*PHI)==C*y*y

if __name__=='__main__':
    result=prove_region(1,PHI,2+3*PHI,4+5*PHI,0)
    assert result[1]>0
    print('Reference (checks, equality):', result, flush=True)
    p,q=1,2
    total=scales=0
    while p<100000:
        a,b=prove_region(p,q,2*p+3*q+2,3*p+5*q+1,2)
        total+=a
        scales+=1
        assert b==0
        p,q=q,p+q
    short_lengths()
    check_upper_witness()
    print('Finite scales, checks, first p beyond threshold:',scales,total,p)
    print('Lengths 1 to 7 verified.')
