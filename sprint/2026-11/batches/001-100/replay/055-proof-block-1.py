from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from math import comb

# Each entry (constant, coefficient of y).
O=(0,0); I=(1,0); Y=(0,1); S=(1,1)
T=[
    [I,I,O,O,I,O,O,I],
    [I,I,O,O,O,I,O,I],
    [Y,O,I,Y,O,O,Y,O],
    [Y,O,I,S,O,O,S,O],
    [O,O,I,O,I,O,O,I],
    [O,O,I,I,O,O,I,O],
    [Y,O,I,O,O,O,S,O],
    [O,O,I,O,O,O,I,O],
]
def mul(p,q):
    out=Counter()
    for (a,b),u in p.items():
        for (c,d),v in q.items():
            out[a+c,b+d]+=u*v
    return {k:v for k,v in out.items() if v}
Z=8
M=[[{(e,f):u for e,f,u in [(1,0,int(i==j)),(0,0,-T[i][j][0]),
                           (0,1,-T[i][j][1])] if u} for j in range(Z)] for i in range(Z)]
d=Counter()
for p in permutations(range(Z)):
    if not all(M[i][p[i]] for i in range(Z)): continue
    sign=(-1)**sum(p[i]>p[j] for i in range(Z) for j in range(i+1,Z))
    prod={(0,0):sign}
    for i in range(Z): prod=mul(prod,M[i][p[i]])
    d.update(prod)
F={(6,0):1,(5,1):-2,(5,0):-5,(4,2):1,(4,1):6,(4,0):9,
   (3,2):-2,(3,1):-8,(3,0):-7,(2,2):1,(2,1):2,(2,0):2,
   (1,1):4,(0,2):-2,(0,1):-2}
assert {k:v for k,v in d.items() if v} == mul({(2,0):1,(1,0):-1},F)
f=[sum(v for (e,b),v in F.items() if e==a) for a in range(7)]
fy=[sum(b*v for (e,b),v in F.items() if e==a) for a in range(7)]
q=[3*a*f[a]+8*fy[a] for a in range(7)]
def evalpoly(p,x):
    return sum(c*x**a for a,c in enumerate(p))
def shift(p,x):
    return [sum(p[k]*comb(k,j)*x**(k-j) for k in range(j,len(p)))
            for j in range(len(p))]
a=Q(3940129,10**6); b=Q(3940130,10**6)
g=shift(f,Q(39,10))
assert g[0]<0 and all(c>0 for c in g[1:])
assert evalpoly(f,a)<0<evalpoly(f,b)
assert all(c>0 for c in shift(q,a))
print('Characteristic polynomial and strict slope sign verified.')

def boolean(p):
    mx=-1; support=0
    for i,x in enumerate(p[:-1]):
        mx=max(mx,x)
        support+=mx>i
    leng=sum(x>y for i,x in enumerate(p) for y in p[i+1:])
    return leng==support
def levi(p):
    n=len(p); pos=[0]*n
    for i,x in enumerate(p): pos[x]=i
    r=[0]*n; j=0
    while j<n:
        k=j
        while k+1<n and pos[k]>pos[k+1]: k+=1
        for i in range(j,k+1): r[i]=j+k-i
        j=k+1
    return boolean(tuple(r[x] for x in p))

state=[Counter({0:1}) if i in [0,6] else Counter() for i in range(Z)]
for n in range(1,9):
    machine={r+1:v for r,v in state[6].items()}
    raw=Counter()
    for p in permutations(range(n)):
        if levi(p):
            top=-1; rec=0
            for x in p:
                if x>top: rec+=1; top=x
            raw[rec]+=1
    assert machine==raw
    new=[Counter() for i in range(Z)]
    for i in range(Z):
        for j in range(Z):
            for weight,mult in enumerate(T[i][j]):
                if mult:
                    for r,v in state[i].items(): new[j][r+weight]+=mult*v
    state=new
print('Complete record histograms agree with raw class enumeration for n=1..8.')
