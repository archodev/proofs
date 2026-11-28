from itertools import combinations,combinations_with_replacement
from math import isqrt
P=[(2,0,1),(1,-2,-1),(-2,-1,1),(1,0,2),(-2,-2,0)]
def sub(u,v):return tuple(a-b for a,b in zip(u,v))
def dot(u,v):return sum(a*b for a,b in zip(u,v))
def cross(u,v):
 a,b,c=u;d,e,f=v;return (b*f-c*e,c*d-a*f,a*e-b*d)
def norm2(u):return dot(u,u)
def scores(s):
 A,B,C,D=map(P.__getitem__,s)
 vol=abs(dot(sub(B,A),cross(sub(C,A),sub(D,A))))
 area=tuple(norm2(cross(sub(Y,X),sub(Z,X))) for X,Y,Z in combinations([A,B,C,D],3))
 edge=tuple(norm2(sub(X,Y)) for X,Y in combinations([A,B,C,D],2))
 return vol,area,edge
M=10**6
def bounds(u):
 floors=[isqrt(M*M*x) for x in u]
 return sum(floors), sum(a+(a*a!=M*M*x) for a,x in zip(floors,u))
def compare(j,winner):
 data={s:scores(s)[j] for s in combinations_with_replacement(range(len(P)),4)}
 if j==0:print('volume', data[winner],max(v for s,v in data.items() if s!=winner));assert data[winner]>max(v for s,v in data.items() if s!=winner)
 else:
  q=bounds(data[winner])[0]
  r=max(bounds(v)[1] for s,v in data.items() if s!=winner)
  print('gap',j,q,r,'scale',M);assert q>r
for s in combinations(range(len(P)),4):print(s,scores(s))
compare(0,(0,1,2,3));compare(1,(1,2,3,4));compare(2,(0,1,2,4))
print('diameter-square',[(i,j,norm2(sub(P[i],P[j]))) for i,j in combinations(range(len(P)),2)])
