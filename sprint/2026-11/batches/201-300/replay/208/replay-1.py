from itertools import combinations
from functools import lru_cache
from random import Random

def adjacency(n,edges):
    a=[set() for _ in range(n)]
    for u,v in edges: a[u].add(v); a[v].add(u)
    return a

def bipartite(A,U):
    x={}
    for s in U:
        if s in x: continue
        x[s]=False; q=[s]
        for u in q:
            for v in A[u]&U:
                if v in x:
                    if x[v]==x[u]: return None
                else: x[v]=not x[u]; q.append(v)
    return x

def mu_bip(A,U):
    x=bipartite(A,U)
    assert x is not None
    mt={}
    def aug(v,Z):
        for u in A[v]&U-Z:
            Z.add(u)
            if u not in mt or aug(mt[u],Z): mt[u]=v; return True
        return False
    return sum(aug(v,set()) for v in U if x[v])

def blocks(A):
    n=len(A); pre=[None]*n; low=[None]*n; stack=[]; B=[]; time=0
    def dfs(u,p):
        nonlocal time
        pre[u]=low[u]=time; time+=1
        for v in A[u]:
            if pre[v] is None:
                stack.append((u,v)); dfs(v,u); low[u]=min(low[u],low[v])
                if low[v]>=pre[u]:
                    S=set()
                    while True:
                        e=stack.pop(); S.update(e)
                        if e==(u,v): break
                    B.append(frozenset(S))
            elif v!=p and pre[v]<pre[u]:
                stack.append((u,v)); low[u]=min(low[u],pre[v])
    for u in range(n):
        if pre[u] is None: dfs(u,-1)
    return B

def matching_criterion(A, details=False):
    B=blocks(A); U=set()
    for K in B:
        if bipartite(A,K) is not None: continue
        if any(len(A[v]&K)!=2 for v in K) or U&K:
            return (False,None,None)
        U|=K
    J=[[] for _ in A]
    for k,K in enumerate(B):
        for v in K: J[v].append(k)

    @lru_cache(None)
    def F(v,k,t):
        return t+sum(D(j,v,t) for j in J[v] if j!=k)

    @lru_cache(None)
    def D(k,v,t):
        P=B[k]-{v}; baseline=sum(F(u,k,0) for u in P)
        Q={u for u in P if F(u,k,1)>F(u,k,0) and (not t or u not in A[v])}
        assert all(F(u,k,1)-F(u,k,0)<=1 for u in P)
        return baseline+len(Q)-mu_bip(A,Q)

    W={v for v in range(len(A)) if F(v,-1,0)==F(v,-1,1)}
    K=W-U
    return (U<=W and 2*mu_bip(A,K)==len(K),W,U)

def literal(A):
    n=len(A); allv=(1<<n)-1
    M=[sum(1<<v for v in N) for N in A]
    z=ix=un=0
    for s in range(1<<n):
        k=s.bit_count()
        if k>=z and all(not(s>>v&1 and s&M[v]) for v in range(n)):
            if k>z: ix=un=s; z=k
            else: ix&=s; un|=s
    S=set(); C=set()
    def go(t,P,b):
        u=P[-1]
        if len(P)>=3 and len(P)%2 and t in A[u]:
            S.add(b); C.add(min(tuple(P),tuple([t]+P[:0:-1])))
        for v in A[u]:
            if v>t and not (b>>v&1): go(t,P+[v],b|1<<v)
    for t in range(n): go(t,[t],1<<t)
    excess=ix.bit_count()+un.bit_count()-2*z
    W={v for v in range(n) if (un^ix)>>v&1}
    return (excess==len(S),excess==len(C),W)

if __name__=='__main__':
    a=b=0
    rng=Random(78313)
    for n in range(11):
        E=list(combinations(range(n),2))
        X=range(1<<len(E)) if n<=6 else [rng.getrandbits(len(E)) for _ in range(1250)]
        for m in X:
            A=adjacency(n,[e for j,e in enumerate(E) if m>>j&1])
            c,W,U=matching_criterion(A)
            d,e,Z=literal(A)
            assert c==d==e and (W is None or W==Z), (n,m,c,d,e,W,Z)
            a+=1; b+=c
        print('PASS',n,a,b,flush=True)
