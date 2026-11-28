import sys,json,itertools as I,numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,csc_matrix
C,P,goal=json.loads("".join(x.strip() for x in sys.stdin))
blocks=C["blocks"]; m=len(C["cuts"]); N=4; A=tuple(range(N)); edges=list(I.combinations(A,2))
rc=[]; V=[]
for B in blocks:
 t,f=B["t"],B["f"]
 coeff=np.array(B["factor"], dtype=float)/B["denominator"]; d=coeff.shape[0]
 spec=[]
 for R in I.combinations(A,t):
  rem=tuple(i for i in A if i not in R)
  for E in I.combinations(rem,f-t):
   for F in I.combinations(tuple(i for i in rem if i not in E),f-t):
    L,RR=tuple(sorted(R+E)),tuple(sorted(R+F))
    spec.append((R,L,RR,list(I.combinations(L,t)).index(R),list(I.combinations(RR,t)).index(R)))
 rc.append((B["type"], {v:i for i,v in enumerate(B["flags"])},spec,len(list(I.combinations(range(f),t))),coeff,[],[]))
Y=[]
for i,p in enumerate(P):
 codes={}
 for h in range(4):
  for U in I.combinations(A,h):
   c,j=0,0
   for e in I.combinations(U,2):
    r=edges.index(e)
    for k in range(m):
     c|=(p[r*m+k]=="-")<<j; j+=1
   codes[U]=c
 Y.append(-p[-3:].count("-")/4)
 for t,ind,spec,k,F,ri,ci in rc:
  d=F.shape[0]
  for R,L,RR,j,h in spec:
   if codes[R]==t:
    a=ind.get(codes[L]*k+j);b=ind.get(codes[RR]*k+h)
    if a is not None and b is not None:ri.append(i);ci.append(a*d+b)
M=[coo_matrix((np.full(len(ri),1/len(spec)),(ri,ci)),shape=(len(P),F.shape[0]**2)).tocsr() for _,_,spec,_,F,ri,ci in rc]
d=[r[4].shape[0] for r in rc]; columns=[]; marks=[]
def add(b,v):
 if np.sum(v*v)==0:return
 v=v/np.linalg.norm(v)
 x=M[b]@np.outer(v,v).ravel(); a=np.max(np.abs(x))
 if a<1e-10:return
 marks.append((b,v,a))
 columns.append(x/a)
for b,r in enumerate(rc):
 coeff=r[4]
 for v in coeff.T:add(b,v)
print("begin",len(P),d,goal,flush=True)
for iteration in range(180):
 X=np.column_stack(columns+[np.full(len(P),-1.)])
 res=linprog(np.r_[np.zeros(len(columns)),1], A_ub=csc_matrix(X),b_ub=Y,bounds=[(0,None)]*len(columns)+[(None,None)],method="highs",options=dict(dual_feasibility_tolerance=2e-9,primal_feasibility_tolerance=2e-9))
 if not res.success: print(res.message,flush=True);break
 if iteration%3==0 or res.fun<goal:print("it",iteration,len(columns),res.fun,flush=True)
 if res.fun<goal:
  Q=[np.zeros((a,a)) for a in d]
  for w,(b,v,a) in zip(res.x[:-1],marks):
   if w:Q[b]+=(w/a)*np.outer(v,v)
  # Rounded integer Cartesian factors, exact moment score checks.
  F=[np.round(np.linalg.cholesky(q+np.eye(len(q))*1e-10)*1e10).astype(object) for q in Q]
  F=[[[int(z) for z in row] for row in f] for f in F]
  Gram=[np.array(f,dtype=object)@np.array(f,dtype=object).T for f in F]
  den=24*10**20
  org=[int(-y*4)*(den//4) for y in Y]
  for G,(_,_,spec,_,f,ri,ci) in zip(Gram,rc):
   G=G.ravel()
   for i,k in zip(ri,ci):org[i]+=int(G[k])*(24//len(spec))
  print("exact",max(org),den,max(org)/den,flush=True)
  if max(org)/den<goal:
   print("FACTOR_READY",flush=True)
   for line in sys.stdin:
    if line.strip()=="quit":break
    t=int(line.strip())
    print(json.dumps(F[t]),flush=True)
   break
 y=-res.ineqlin.marginals; num=0; mine=1
 for b in range(len(M)):
  a=(M[b].T@y).reshape(d[b],d[b]);a=(a+a.T)/2
  ev,W=np.linalg.eigh(a);mine=min(mine,ev[0])
  for j in range(min(len(ev),10)):
   if ev[j]<-1e-10:add(b,W[:,j]);num+=1
 if iteration%3==0:print("eig",mine,num,flush=True)
 if not num:break
