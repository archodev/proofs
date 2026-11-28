from itertools import product
from functools import cache
from collections import Counter
def subs(s):
 return range(1,1<<s)
@cache
def ambient(sizes):
 verts=list(product(*(range(k) for k in sizes)))
 boxes=list(product(*(subs(k) for k in sizes)))
 bm={}
 for b in boxes:
  mask=0
  for j,v in enumerate(verts):
   if all((m>>x)&1 for m,x in zip(b,v)):mask|=1<<j
  bm[b]=mask
 return verts,bm
@cache
def parts(k):
 if k==0:return [()]
 out=[]
 for p in parts(k-1):
  v=1<<(k-1)
  out.append(p+(v,))
  for j,m in enumerate(p):
   out.append(p[:j]+(m|v,)+p[j+1:])
 return out
@cache
def shatterdata(sizes):
 _,bm=ambient(sizes)
 out=[]
 for part in product(*(parts(k) for k in sizes)):
  fs=[bm[x] for x in product(*part)]
  reps=[bm[b] for b in bm if all(all((b[i]&m).bit_count()==1 for m in p) for i,p in enumerate(part))]
  out.append((fs,reps))
 return out
def isample(sizes,S):
 return all(not all(S&f for f in fs) or any(S&r==r for r in rs) for fs,rs in shatterdata(sizes))
def less(a,b):
 return a!=b and all(x&y==x for x,y in zip(a,b))
cov=Counter()
def lift(sizes,S,v):
 vs,bm=ambient(sizes)
 K={b for b,x in bm.items() if S&x==x}
 assert tuple(1<<i for i in v) in K
 if len(K)==1:
  return []
 i=next(i for i,s in enumerate(sizes) if s>=2)
 t=sizes[:i]+(sizes[i]-1,)+sizes[i+1:]
 tv,tbm=ambient(t)
 def pp(v):
  return v[:i]+(max(0,v[i]-1),)+v[i+1:]
 def pb(b):
  return b[:i]+((b[i]>>1)| (b[i]&1),)+b[i+1:]
 S2=0;ind={vv:j for j,vv in enumerate(tv)}
 for j,x in enumerate(vs):
  if (S>>j)&1:S2|=1<<ind[pp(x)]
 moves=lift(t,S2,pp(v))
 P={}
 for b in K:P.setdefault(pb(b),[]).append(b)
 KK={b for b,x in tbm.items() if S2&x==x}
 assert set(P)==KK and all(len(x) in (1,3) for x in P.values())
 ans=[]
 def rm(p,q):
  assert {x for x in K if less(p,x)}=={q}
  assert p in K and q in K
  assert sum(y.bit_count()-x.bit_count() for x,y in zip(p,q))==1
  K.remove(p);K.remove(q);ans.append((p,q))
 def ids(arr):
  return {x[i]&3:x for x in arr}
 for a,b in moves:
  la,lb=P[a],P[b];u=len(la);w=len(lb)
  cov[(u,w)]+=1
  if (u,w)==(1,1):rm(la[0],lb[0])
  elif (u,w)==(3,1):
   A=ids(la);h=lb[0][i]&3
   rm(A[3-h],A[3]);rm(A[h],lb[0])
  elif (u,w)==(3,3):
   A,B=ids(la),ids(lb)
   for h in (3,1,2):rm(A[h],B[h])
  elif (u,w)==(1,3):
   B=ids(lb)
   rm(B[2],B[3]);rm(la[0],B[1])
  KK.remove(a);KK.remove(b)
  assert K=={x for q in KK for x in P[q]}
 goal=tuple(1<<a for a in v)
 if len(K)>1:
  e=next(x for x in K if sum(v.bit_count()-1 for v in x)==1)
  w=next(x for x in K if x not in (e,goal))
  rm(w,e)
 assert K=={goal}
 return ans
for s in [(3,3),(3,2,2),(4,3)]:
 pairs=0
 vv,_=ambient(s)
 for mask in range(1,1<<len(vv)):
  if not isample(s,mask):continue
  for j,v in enumerate(vv):
   if (mask>>j)&1:
    lift(s,mask,v);pairs+=1
 print(s,pairs,dict(cov),flush=True)
