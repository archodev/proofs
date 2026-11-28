from fractions import Fraction
from itertools import combinations

def edge(u,v): return tuple(sorted((u,v)))

def maximum_matchings(vertices, edges):
    if not vertices: return (0,[frozenset()])
    u=min(vertices)
    r, fam=maximum_matchings(vertices-{u},edges)
    for v in sorted(vertices-{u}):
        e=edge(u,v)
        if e not in edges: continue
        k, sub=maximum_matchings(vertices-{u,v},edges)
        if k+1>r: r,fam=k+1,[]
        if k+1==r: fam.extend(m|{e} for m in sub)
    return r,fam

def odd_cycles(vertices,edges):
    ans=set()
    def visit(path):
        s,u=path[0],path[-1]
        if len(path)>=3 and len(path)%2 and edge(u,s) in edges:
            ans.add(min(path,(s,)+path[:0:-1]))
        for v in vertices-set(path):
            if v>s and edge(u,v) in edges: visit(path+(v,))
    for s in vertices: visit((s,))
    return ans

def reach(vertices,edges,cycle,matchings):
    C=set(cycle)
    CE={edge(u,v) for u,v in zip(cycle,cycle[1:]+cycle[:1])}
    R=set()
    for M in matchings:
        internal=CE&M
        if len(internal)!=(len(C)-1)//2: continue
        base,=C-{u for e in internal for u in e}
        covered={u for e in M for u in e}
        def visit(u,used,length):
            if length%2==0 and u not in covered: R.update(used)
            for v in vertices-used:
                e=edge(u,v)
                if e in edges and ((e in M)==(length%2==0)):
                    visit(v,used|{v},length+1)
        visit(base,C,0)
    return R

def adjacency_nullity(vertices,edges):
    W=sorted(vertices)
    A=[[Fraction(edge(u,v) in edges) for v in W] for u in W]
    r=0
    for j in range(len(W)):
        i=next((i for i in range(r,len(W)) if A[i][j]),None)
        if i is None: continue
        A[i],A[r]=A[r],A[i]
        for i in range(r+1,len(W)):
            if A[i][j]:
                a=A[i][j]/A[r][j]
                A[i]=[v-a*w for v,w in zip(A[i],A[r])]
        r+=1
    return len(W)-r

def graph6(vertices,E):
    n=len(vertices)
    bits=[int((u,v) in E) for v in range(n) for u in range(v)]
    bits += [0]*((-len(bits))%6)
    return chr(63+n)+''.join(chr(63+sum(bits[i+j]<<(5-j) for j in range(6)))
                             for i in range(0,len(bits),6))

c,p,q,a1,a2,d1,d2,b,e,f,g=range(11)
R=set(range(7))
RE={edge(c,p),edge(p,q),edge(q,c)}|{edge(a,d) for a in [a1,a2] for d in [c,d1,d2]}
for j,BE in [(2,{edge(b,e)}),(4,{edge(b,e),edge(e,f),edge(f,g),edge(g,b)})]:
    B=set(range(7,7+j)); V=R|B; E=RE|BE|{edge(a1,b)}
    nu,matchings=maximum_matchings(V,E)
    assert nu==3+j//2 and all(edge(a1,b) not in M for M in matchings)
    C,=odd_cycles(V,E)
    assert set(C)=={c,p,q} and reach(V,E,C,matchings)==R
    nulls=(adjacency_nullity(V,E),adjacency_nullity(R,RE),adjacency_nullity(B,BE))
    assert nulls==(2,2,0 if j==2 else 2)
    if j==2:
        x={a1:1,a2:-1,e:-1}
        def product(x):
            return [sum(x.get(v,0) for v in V if edge(u,v) in E) for u in sorted(V)]
        assert not any(product(x))
        assert any(product({u:x[u] for u in R if u in x}))
        assert any(product({u:x[u] for u in B if u in x}))
    print(len(V),graph6(V,E),nu,len(matchings),sorted(R),nulls)
