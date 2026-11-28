from itertools import combinations,permutations
from math import comb
import numpy as np
def system(m):
 P=[()]
 V=[1]
 for k in range(1,m+1):
  for s in combinations(range(m),k):
   P.append(s);V.append(1)
  if k>=2:
   for s in combinations(range(m),k-1):
    r=next(j for j in range(m) if j not in s)
    if r>s[-1]:continue
    P.append(s+(r,));N=m+1-k;h=s[-1]-k+1
    V.append((h+1)*comb(2*N-h,N)//(N+1))
 assert len(P)==2**(m+1)-m-1 and sum(V)==comb(2*m+2,m+1)//(m+2)
 I={s:i for i,s in enumerate(P)}
 def trim(s):
  return s if m not in s else s[:s.index(m)]
 E=[[] if not s else [I[trim((0,)+tuple(i+1 for i in s))]]+
       [I[trim(tuple(i+1 for i in s[:j])+(0,))] for j in range(1,len(s))] for s in P]
 return P,E,V
def seq(m,p,terms=None):
 S,E,V=system(m);n=len(S)
 I=np.array([i for i,out in enumerate(E) for j in out],dtype='int64')
 J=np.array([j for out in E for j in out],dtype='int64')
 starts=np.cumsum([0]+[len(e) for e in E[1:-1]])
 u=np.ones(n,dtype='int64');v=np.array([a%p for a in V],dtype='int64')
 ans=[]
 for _ in range(terms or 2*n+2):
  ans.append(int(v @ u % p) if n*(p-1)**2<2**63 else int(sum(int(a)*int(b) for a,b in zip(v,u))%p))
  w=np.zeros(n,dtype='int64')
  w[1:]=np.add.reduceat(u[J],starts)%p
  u=w
 return ans
def BM(s,p):
 C,B=[1],[1];L,m,b=0,1,1
 for i,si in enumerate(s):
  d=(si+sum(a*b for a,b in zip(C[1:],s[i-1::-1])))%p
  if d==0:m+=1;continue
  T=C[:]; coef=d*pow(b,-1,p)%p
  if len(C)<len(B)+m:C += [0]*(len(B)+m-len(C))
  for j,c in enumerate(B):C[j+m]=(C[j+m]-coef*c)%p
  if 2*L<=i:
   L=i+1-L;B=T;b=d;m=1
  else:m+=1
 return L,C
def moore(m):
 S,E,V=system(m);q=[0]*len(S)
 while True:
  lookup={};r=[]
  for e in E:
   k=tuple(sorted(q[i] for i in e))
   r.append(lookup.setdefault(k,len(lookup)))
  if max(r)==max(q):return r
  q=r
def verify_small(m):
 S,E,V=system(m);N=m+1
 I={s:i for i,s in enumerate(S)}
 got=[0]*len(S)
 for a in permutations(range(1,N+1)):
  if any(a[i]<a[j]<a[k] for i,j,k in combinations(range(N),3)):continue
  profile=[]
  for q,x in enumerate(a):
   if N-x>=m or any(a[i]<a[j] for i,j in combinations(range(q),2)):break
   profile.append(N-x)
  got[I[tuple(profile)]]+=1
 assert got==V,(m,got,V)
 # Structural certification of first m characteristic coefficients, optional sympy.
 from sympy import Matrix
 T=Matrix(len(S),len(S),lambda i,j:E[i].count(j))
 C=T.charpoly().all_coeffs()
 f,g=0,1
 for _ in range(m):f,g=g,f+g
 assert all(c==0 for c in C[-m:]) and abs(C[-m-1])==f

if __name__=='__main__':
 import sys,time
 for m in range(1,(int(sys.argv[1]) if len(sys.argv)>1 else 10)+1):
  z=time.monotonic()
  P,E,V=system(m);s=seq(m,1000003);L,C=BM(s,1000003)
  r=max(moore(m))+1
  assert r==len(P) and L==len(P)
  f,g=0,1
  for _ in range(m):f,g=g,f+g
  d=max(i for i,c in enumerate(C) if c)
  assert d==len(P)-m and C[d] in (f%1000003,(-f)%1000003)
  if m<=5:verify_small(m)
  print(m,len(P),r,L,len(C)-1,next(i for i in range(len(C)-1,-1,-1) if C[i]),'elapsed',time.monotonic()-z,flush=True)
  if m<=4:print(s[:12],C,flush=True)
