from fractions import Fraction as F
from itertools import combinations
for q, answer in [([F(7,10),F(9,4)],F(43009,8100)),([F(1,2),F(11,9),F(7,2)],F(905,196))]:
    p=[(F(1),q[0])]
    p += [((1-a*b)/(1+a*b),(a+b)/(1+a*b))
          for a,b in zip(q,q[1:])]
    p += [(-F(1),1/q[-1])]
    p += [(x,-y) for x,y in reversed(p)]
    d2=max((x-u)**2+(y-v)**2 for ((x,y),(u,v)) in combinations(p,2))
    assert d2==answer
    print(d2)
