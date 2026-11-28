from itertools import product
from collections import Counter
K=(1,2,3,5,6,10,15,30)
def norm(a,b,c):
    return max(3**a*5**b,2**a*5**c,2**b*3**c)

def valid(a,b,c,d):
    D=7+2*a+4*b+8*c+8*d
    if norm(a,b,c)>15*D: return False
    E=(a+b+c-d-3,1-a-b+d,1-a-c+d,1-b-c+d,a-d,b-d,c-d,d)
    R=[[1]+[0]*(k-1) for k in K]
    h=1
    for n in range(1,D//2+1):
        v=-sum(e*k*r[n%k] for k,e,r in zip(K,E,R))
        f,rem=divmod(v,n)
        assert rem==0
        if f<0: return False
        h+=f
        if h>15: return False
        for k,r in zip(K,R): r[n%k]+=f
    return h==15

T=[]
tests=0
for a,b,c in product(range(30),repeat=3):
    if norm(a,b,c)>9675: continue
    for d in range(max(0,a+b+c-3),30):
        tests+=1
        if valid(a,b,c,d): T.append((a,b,c,d))
assert (tests,len(T))==(4141,44)
W={(0,0,0,0)}
least={}
for n in range(1,5):
    for t in T:
        if tuple(n-i for i in t) in W:
            least.setdefault(t,n)
    W={tuple(a+b for a,b in zip(s,t)) for s in W for t in T}
assert set(T)==set(least)
assert Counter(least.values())=={1:1,2:24,3:18,4:1}
assert [t for t in least if least[t]==4]==[(3,0,0,0)]
