from collections import Counter
from itertools import combinations
R = [((x,y,u,v), sum(1 << (3*j+i) for i in range(x,u) for j in range(y,v)))
     for x in range(3) for u in range(x+1,4)
     for y in range(3) for v in range(y+1,4)]
FULL=511; masks={m for _,m in R}
def partitions(rem=FULL):
 if rem==0:
  yield ()
  return
 first=rem&-rem
 for z,m in R:
  if m&first and m&rem==m:
   for P in partitions(rem^m): yield ((z,m),)+P
def decomposable(P):
 for k in range(2,len(P)):
  for I in combinations(P,k):
   if sum(m for z,m in I) in masks:return True
 return False
total=Counter(); indecomp=Counter()
for P in partitions():
 n=len(P)
 if 2<=n<=6:
  total[n]+=1
  if not decomposable(P):
   indecomp[n]+=1
   if n>=3: print(n,[z for z,m in P])
print(dict(sorted(total.items())),dict(sorted(indecomp.items())))
assert indecomp[5]==2 and indecomp[6]==0

