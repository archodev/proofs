import sys,json,itertools as I,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
C,P=json.loads("".join(x.strip() for x in sys.stdin))
blocks=C["blocks"]; m=len(C["cuts"]); N=4; A=tuple(range(N)); edges=list(I.combinations(A,2))
rc=[]; offs=0
for B in blocks:
 t,f=B["t"],B["f"]
 coeff=np.array(B["factor"], dtype=float)/B["denominator"];d=coeff.shape[1]
 spec=[]
 for R in I.combinations(A,t):
  rem=tuple(i for i in A if i not in R)
  for E in I.combinations(rem,f-t):
   for F in I.combinations(tuple(i for i in rem if i not in E),f-t):
    L,RR=tuple(sorted(R+E)),tuple(sorted(R+F))
    spec.append((R,L,RR,list(I.combinations(L,t)).index(R),list(I.combinations(RR,t)).index(R)))
 rc.append((B["type"], {v:i for i,v in enumerate(B["flags"])},spec,len(list(I.combinations(range(f),t))), np.array(coeff),offs,offs+d))
 offs+=d
X=np.zeros((len(P),offs+1)); Y=[]
for i,p in enumerate(P):
 codes={}
 for h in range(4):
  for V in I.combinations(A,h):
   c,j=0,0
   for e in I.combinations(V,2):
    r=edges.index(e)
    for k in range(m):
     c|=(p[r*m+k]=="-")<<j; j+=1
   codes[V]=c
 Y.append(-p[-3:].count("-")/4)
 for t,ind,spec,k,F,a,b in rc:
  g=X[i,a:b]
  for R,L,RR,j,h in spec:
   if codes[R]==t:
    v=ind.get(codes[L]*k+j);w=ind.get(codes[RR]*k+h)
    if v is not None and w is not None:g+=F[v]*F[w]
  g/=len(spec)
 X[i,-1]=-1
c=np.r_[np.zeros(offs),1]
print("start",X.shape,np.max(X[:,:-1].sum(axis=1)-Y),flush=True)
R=linprog(c,A_ub=X,b_ub=Y,bounds=[(0,None)]*offs+[(None,None)],method="highs")
print(R.message,flush=True)
if R.success: print("OPT",R.fun, "W", json.dumps([list(map(int, np.round(R.x[a:b]*1e8))) for _,_,_,_,_,a,b in rc]),flush=True)
