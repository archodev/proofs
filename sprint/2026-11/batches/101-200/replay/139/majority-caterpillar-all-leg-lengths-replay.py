from random import Random
R=Random(621)
def verify(lengths, trials=30):
    n=len(lengths)
    root=list(range(n)); adj=[[] for _ in root]
    def edge(x,y): adj[x].append(y); adj[y].append(x)
    for i in range(n-1): edge(i,i+1)
    for u,row in enumerate(lengths):
        for L in row:
            last=u
            for j in range(L):
                v=len(adj); adj.append([]); root.append(u if j==0 else None)
                edge(last,v); last=v
    def same(p,x): return sum(p[y]==p[x] for y in adj[x])
    M=[len(a)//2 for a in adj]
    def sat(p,x): return p[x]>=0 and same(p,x)==M[x]
    def legal(p,x,c):
        assert p[x]<0
        nb=[y for y in adj[x] if p[y]==c]
        return len(nb)<=M[x] and all(not sat(p,y) for y in nb)
    def flaws(p):
        f1={root[v] for v in range(n,len(adj)) if p[v]>=0 and root[v] is not None and p[root[v]]<0}
        f2={i+1 for i in range(n-1) if p[i+1]<0 and sat(p,i)}
        return f1,f2
    for _ in range(trials):
        p=[-1]*len(adj); p[R.randrange(n)]=0
        while -1 in p:
            assert flaws(p)==(set(),set())
            b=[(x,c) for x,q in enumerate(p) if q<0 for c in range(3) if legal(p,x,c)]
            assert b
            x,c=R.choice(b); p[x]=c
            if -1 not in p: break
            assert all(any(legal(p,x,c) for c in range(3)) for x,q in enumerate(p) if q<0)
            f1,f2=flaws(p)
            assert len(f1)+len(f2)<=1
            x=next(iter(f1|f2)) if f1|f2 else p.index(-1)
            options=set(range(3))-{p[y] for y in adj[x]}
            c=min(options) if options else p[x-1]
            assert legal(p,x,c)
            p[x]=c
            assert flaws(p)==(set(),set())
if __name__=='__main__':
    for _ in range(12):
        n=R.randint(1,10)
        lengths=[[R.randint(1,8) for _ in range(R.randrange(5))] for _ in range(n)]
        lengths[0]+=[1,1]
        if n>1:lengths[-1]+=[1,1]
        else:lengths[0]+=[1]
        verify(lengths,4)
    print('48 randomized adversarial legal transcripts checked')
