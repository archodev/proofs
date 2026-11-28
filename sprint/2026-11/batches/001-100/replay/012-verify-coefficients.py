#!/usr/bin/env python3
from collections import Counter
from itertools import combinations, permutations, product
from sys import argv

def profile(s):
    """Direct Definition 2.1, only one or two cut edges."""
    n=len(s)+1
    degrees=(s[0],)+tuple(b-a for a,b in zip(s,s[1:]))+(-s[-1],) if s else (0,)
    p=[0]
    for d in degrees:
        p.append(p[-1]+d)
    C=Counter()
    for number in (1,2):
        for cut in combinations(range(1,n),number):
            cuts=(0,)+cut+(n,)
            ranked=sorted(((p[b]-p[a],b-a) for a,b in zip(cuts,cuts[1:])),reverse=True)
            C[tuple(b for _,b in ranked)]+=1
    return C

def local_baseline(S,level):
    n=len(S)+1
    C=Counter()
    for a,b,c in set(permutations(level)):
        u,v=S[a-1],S[n-c-1]
        C[tuple(sz for _,sz in sorted(((u,a),(v-u,b),(-v,c)),reverse=True))]+=1
    return C

def reconstruct(n,C):
    S=baseline(n,C)
    initial=S.copy()
    U=[i for i in range(1,n//2+1) if 2*i==n or C[i,n-i]==1]
    if not U:
        return tuple(S)
    i=U[0]
    for j in U[1:]:
        k=n-i-j
        triple=(i,j,k)
        base=local_baseline(initial,triple)
        D=lambda a,b,c: C[a,b,c]-base[a,b,c]
        if k in (i,j):
            r=k
            t=j if i==k else i
            d=D(r,t,r)
        else:
            a,b,c=sorted(triple)
            db=-D(a,b,c)
            d={a:db-D(c,a,b),b:db,c:db-D(b,c,a)}[k]
        assert d in (0,1)
        S[j-1]=S[n-j-1]=1-2*d
    return tuple(S)

def baseline(n,C):
    S=[1]*(n-1)
    for i in range(1,(n+1)//2):
        d=C[i,n-i]-1
        if d:
            S[i-1],S[n-i-1]=d,-d
    return S

def main(limit):
    total=0
    for n in range(1,limit+1):
        for s in product((-1,1),repeat=n-1):
            c=profile(s)
            recovered=reconstruct(n,c)
            assert recovered==s or recovered==tuple(-x for x in s[::-1]),(s,recovered)
            total+=1
    print(f'All {total} labeled orientations through n={limit} reconstructed.')

if __name__=='__main__':
    main(int(argv[1]) if len(argv)>1 else 15)
