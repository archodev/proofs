#!/usr/bin/env python3
"""Optional pure-Python exact audit of the odd-part-1-mod-4 lemma."""
from math import isqrt
from sys import argv
N=int(argv[1]) if len(argv)>1 else 100000
ds=[[] for _ in range(N+1)]
for d in range(1,N+1):
 for n in range(d,N+1,d):ds[n].append(d)
tau=list(map(len,ds))
def chi(a,p):
 b=pow(a%p,(p-1)//2,p)
 assert b in (1,p-1)
 return int(b!=1)
def f(x,y,z):
 if x<y-z:return (x+2*z,z,y-x-z),-1,((0,-1),(1,1))
 if x<2*y:return (2*y-x,y,x-y+z),1,((1,1),(0,-1))
 return (x-2*y,x-y+z,y),-1,((1,1),(-1,0))
def g(x,y,z):
 return (x,z,y),-1,((0,-1),(1,0))
def calcQ(v):
 x,y,z=v;return ((2*y,x),(x,-2*z))
def matmul(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def test_edge(v,t):
 w,eps,P=t(*v)
 C=matmul(matmul(tuple(zip(*P)),calcQ(v)),P)
 assert calcQ(w)==tuple(tuple(eps*x for x in r) for r in C)
 assert t(*w)[0]==v
 return w
nc=nt=ned=0
for n in range(5,N+1,4):
 ls=[d for d in ds[n] if d%8==7 and len(ds[d])==2 and n%(d*d)!=0]
 if not ls:continue
 result=sum(tau[n-x*x] for x in range(1,isqrt(n-1)+1))%4
 size=sum(tau[(n-x*x)//4] for x in range(1,isqrt(n-1)+1,2))
 assert size%4==result
 for p in ls:
  b=sum(((d-1)//2) + (chi(d,p) if d%p else 1+chi(n//d,p))
        for d in ds[n] if d*d<n)%2
  assert (2*b)==result,(n,p,result,b)
  nt+=1
 nc+=1
 if n<2500:
  for x in range(1,isqrt(n-1)+1,2):
   k=(n-x*x)//4
   for y in ds[k]:
    v=(x,y,k//y)
    test_edge(v,f);test_edge(v,g);ned+=2
print('M values:',nc,'(M, ell) checks:',nt,'checked GL2 edges:',ned)
