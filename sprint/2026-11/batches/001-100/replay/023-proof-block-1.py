from functools import cache
from itertools import product, groupby
from collections import Counter

def partition(word):
    cols=word.count('0')
    rows=[]
    for c in word:
        if c=='1':
            rows.append(cols)
        else:
            cols-=1
    return tuple(rows)

def word(lam):
    return ''.join('1'+'0'*(a-b) for a,b in zip(lam,lam[1:]+(0,)))

def direct_moves(lam):
    if not lam:
        return set()
    return ({lam[:i]+lam[i+1:] for i in range(len(lam))} |
            {tuple(n for z in lam if (n:=z-(z>=j)))
             for j in range(1,lam[0]+1)})

@cache
def losing(lam):
    return not any(losing(q) for q in direct_moves(lam))

def prediction(w):
    a=[len(list(g)) for _,g in groupby(w)]
    b=list(zip(a[::2],a[1::2]))
    L=next((i for i,(x,y) in enumerate(b) if x!=1 or y%2==0),len(b))
    R=next((i for i,(x,y) in enumerate(reversed(b)) if y!=1 or x%2==0),len(b))
    return len(w)%2==0 and min(len(b),L+R)%2==0

perimeters=16
count=0
S=[()]
for n in range(2,perimeters+1):
    for z in product('10',repeat=n-2):
        w='1'+''.join(z)+'0'
        lam=partition(w)
        assert word(lam)==w
        assert {word(q) for q in direct_moves(lam)}=={
          (w[:i]+w[i+1:]).lstrip('0').rstrip('1') for i in range(n)}
        assert prediction(w)==losing(lam),lam
        if losing(lam):
            S.append(lam)
        count+=1
nstack=0
for lam in S[1:]:
    m=len(lam)+lam[0]
    for a in range(perimeters-m-1):
        for b in range((a+m)%2,perimeters-m-a-1,2):
            r=len(lam)+b+1;c=lam[0]+a+1
            X=(c,)+tuple(x+1 for x in lam)+(1,)*b
            assert r%2==c%2 and losing((c,)+(1,)*(r-1))
            assert losing(X)
            nstack+=1
print(count,'positions; losing:',len(S)-1,';',nstack,'stacks')
