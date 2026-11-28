# Put this script next to nadler-123-minimal-transfer.py.
from pathlib import Path
from runpy import run_path
system=run_path(str(Path(__file__).with_name('nadler-123-minimal-transfer.py')))['system']
def deadlines(S,m):
 r=-1;D=[]
 for q in S:
  r=max(r,q);D.append(m-r)
 return tuple(D+[0]*(m-len(D)))
def marked_word(D):
 w=[];f=0
 for i in range(len(D)-1,-1,-1):
  if D[i]==0 or (i+1<len(D) and D[i]==D[i+1]):continue
  t=D[i]-1
  assert len(w)<=t
  while len(w)<t:w.append(0);f+=1
  w.append(f+i)
 return tuple(w)
def verify(m):
 S,E,_=system(m);Ds=[deadlines(s,m) for s in S];Ws=[marked_word(d) for d in Ds]
 for eta,B in enumerate(Ds):
  for ome,(A,W) in enumerate(zip(Ds,Ws)):
   q=eta
   for j in W:
    if len(E[q])<=j:
     q=-1;break
    q=E[q][j]
   assert (q>=0)==all(a<=b for a,b in zip(A,B)),(m,S[eta],S[ome],W,q)
for m in range(1,9):
 verify(m);print(m,'OK',flush=True)
