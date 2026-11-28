import sys
from fractions import Fraction as F
J=32; G=56; D=10**42; E=10**80
def orth(n,x,cheb=False):
 p,q=1,x
 for k in range(2,n+1):
  p,q=q,(2*x*q-p if cheb else ((2*k-1)*x*q-(k-1)*p)/k)
 return q
def product(a,b):
 s=[x*y for x in a for y in b]; return min(s),max(s)
def pinterval(n,x):
 p,q=(F(1),F(1)),x
 for k in range(2,n+1):
  a,b=product(x,q)
  p,q=q,(((2*k-1)*a-(k-1)*p[1])/k,((2*k-1)*b-(k-1)*p[0])/k)
 return q
def txt(k): return "0."+str(k).zfill(42)
def replay(incols):
 rows=list(incols); assert len(rows)==G+J
 last=F(-1)
 for i,row in enumerate(rows[:G]):
  k,j,w=map(int,row.split()); l,r=F(k,E),F(k+1,E)
  assert last<l<r<1 and orth(G,l)*orth(G,r)<0; last=r
  assert F(j,D)<(1+l)/2<(1+r)/2<F(j+1,D)
  a,b=product((l,r),(l,r)); p,q=pinterval(G-1,(l,r))
  assert p*q>0
  v,z=product((p,q),(p,q))
  assert F(w,D)<(1-b)/(G*G*z)<=(1-a)/(G*G*v)<F(w+1,D)
 last=F(0)
 for i,row in enumerate(rows[G:]):
  k=int(row); l,r=F(k,D),F(k+1,D)
  assert last<l<r<1 and orth(J,2*l-1,True)*orth(J,2*r-1,True)<0; last=r
 print("exact quadrature and interpolation constants pass")
if len(sys.argv)>1 and sys.argv[1]=="generate":
 import mpmath as m
 m.mp.dps=95
 xs,ws=m.gauss_quadrature(G,'legendre')
 for x,w in zip(xs,ws):
  print(int(m.floor(x*E)),int(m.floor((x+1)/2*D)),int(m.floor(w/2*D)))
 for j in range(J): print(int(m.floor((1-m.cos((2*j+1)*m.pi/(2*J)))/2*D)))
else: replay(sys.stdin)
