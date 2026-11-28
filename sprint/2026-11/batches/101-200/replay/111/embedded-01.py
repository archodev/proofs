from collections import Counter
from itertools import combinations, permutations, product
import sys

def exact_signature(edgeword):
    "Independent literal extraction: sum indegrees/outdegrees inside each piece."
    n=len(edgeword)+1
    deg=[0]*n
    for i,s in enumerate(edgeword):
        deg[i]+=s
        deg[i+1]-=s
    table=Counter()
    for k in [1,2]:
        for cuts in combinations(range(1,n),k):
            ends=(0,)+cuts+(n,)
            components=[(sum(deg[l:r]),r-l) for l,r in zip(ends,ends[1:])]
            parts=tuple(length for _,length in sorted(components,reverse=True))
            table[parts]+=1
    return table

def reconstruct(n, observed):
    # Index edges by 1 through n-1, padding at 0 and n.
    base=[0]*(n+1)
    unknown=[]
    for i in range(1,n//2+1):
        d=0 if i==n-i else observed[i,n-i]-1
        if d:
            base[i],base[n-i]=d,-d
        else:
            unknown.append(i)
            base[i]=base[n-i]=1
    answer=base[:]
    if not unknown:
        return tuple(answer[1:n])
    i=unknown[0]

    for j in unknown[1:]:
        x,y,z=sorted((i,j,n-i-j))
        candidates=Counter()
        for a,b,c in set(permutations((x,y,z))):
            u,v=base[a],base[n-c]
            out=tuple(l for _,l in sorted(((u,a),(v-u,b),(-v,c)),reverse=True))
            candidates[out]+=1
        d=lambda shape:candidates[shape]-observed[shape]
        if x==y:
            h=d((x,x,z))
        elif y==z:
            h=d((x,y,y))
        else:
            hxz=d((x,y,z))
            hxy=d((y,z,x))+hxz
            hyz=d((z,x,y))+hxz
            h={(x,y):hxy,(x,z):hxz,(y,z):hyz}[i,j]
        assert h in (0,1), (n,i,j,h)
        answer[j]=answer[n-j]=1-2*h
    return tuple(answer[1:n])

def audit(N=14):
    total=0
    for n in range(1,N+1):
        for w in product([-1,1],repeat=n-1):
            reconstructed=reconstruct(n,exact_signature(w))
            assert reconstructed in (w,tuple(-x for x in reversed(w)))
            total+=1
    print(f"Exactly reconstructed all {total} labeled orientations through n={N}.")

if __name__=="__main__":
    audit(int(sys.argv[1]) if len(sys.argv)>1 else 14)
