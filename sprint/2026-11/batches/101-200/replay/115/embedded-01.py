from collections import deque
from itertools import combinations, combinations_with_replacement

def theta(lengths, attachment=None):
    paths=[]; adj=[[],[]]
    def add(a,b):adj[a].append(b); adj[b].append(a)
    for L in lengths:
        P=[0]
        for _ in range(L-1):
            P.append(len(adj));adj.append([])
        P.append(1)
        for a,b in zip(P,P[1:]): add(a,b)
        paths.append(P)
    if attachment is not None:
        w=len(adj);adj.append([])
        add(attachment,w)
    return paths,adj

def distances(adj,source):
    d=[-1]*len(adj); d[source]=0; Q=deque([source])
    while Q:
        v=Q.popleft()
        for z in adj[v]:
            if d[z]<0:d[z]=d[v]+1;Q.append(z)
    return d

def resolves(adj, W, ds=None):
    D=[distances(adj,w) for w in W] if ds is None else [ds[w] for w in W]
    sig=[tuple(sorted(x)) for x in zip(*D)]
    return all(sig[a]!=sig[b] for a,nei in enumerate(adj) for b in nei if a<b)

def predicted_choice(L,P,adj,attachment=None):
    s,q,r=L; mixed=len({x%2 for x in L})>1
    if not mixed:return (0,),1
    for l,path in zip(L,P):
        if l>s and l%2==s%2:return (0,path[l-s]),2
    if q%2!=s%2 and r%2!=s%2 and not(q==r==s+1):
        return (P[1][1],P[2][1]),2
    if attachment is not None:
        return (len(adj)-1,next(z for z in adj[attachment] if z!=len(adj)-1)),2
    if L==(1,2,2) or L==(2,3,3):return (0,P[1][1],P[2][1]),3
    if L==(2,2,3):return (0,P[0][1],P[1][1]),3
    if r>=s+2:return (0,1,P[2][1]),3
    return (0,1,P[0][1]),3

def audit():
    cases=nopair=treecases=0
    for L in combinations_with_replacement(range(1,13),3):
        if L[1]==1: continue
        P,adj=theta(L)
        W,k=predicted_choice(L,P,adj)
        assert resolves(adj,W), (L,W)
        cases+=1
        if k==3:
            D=[distances(adj,w) for w in range(len(adj))]
            assert not any(resolves(adj,pair,D) for pair in combinations(range(len(adj)),2)), L
            nopair+=1
            for x in range(len(adj)):
                P1,adj1=theta(L,x)
                W1,k1=predicted_choice(L,P1,adj1,x)
                assert k1==2 and resolves(adj1,W1), (L,x,W1)
                treecases+=1
    print(cases,nopair,treecases)
if __name__=="__main__":audit()
