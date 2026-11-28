#!/usr/bin/env python3
from collections import Counter, defaultdict
from itertools import combinations

# Face 0 is the outer face. Vertices 0,...,24; each triple is unordered.
raw = '''
0 1 2; 0 1 3; 0 2 4; 1 2 5; 0 3 6; 0 6 7; 0 7 8; 0 8 9;
0 9 10; 0 10 11; 0 4 11; 2 4 12; 2 12 13; 2 8 13;
8 9 13; 2 8 14; 2 14 15; 2 15 16; 2 5 16; 1 5 17;
1 17 18; 1 8 18; 8 14 18; 1 8 19; 1 19 20; 1 20 21;
1 3 21; 7 8 19; 7 19 22; 6 7 22; 6 21 22; 20 21 22;
19 20 22; 3 6 21; 9 13 23; 12 13 23; 11 12 23;
10 11 23; 9 10 23; 4 11 12; 14 18 24; 17 18 24;
16 17 24; 15 16 24; 14 15 24; 5 16 17
'''
F = [tuple(map(int,x.split())) for x in raw.split(';')]
def adj(n,edges):
    g=[set() for _ in range(n)]
    for a,b in edges:
        g[a].add(b)
        g[b].add(a)
    return g

def bfs(g,starts,blocked=frozenset()):
    d={u:0 for u in starts}
    todo=list(starts)
    for u in todo:
        for v in g[u]-blocked:
            if v not in d:
                d[v]=d[u]+1
                todo.append(v)
    return d

# Verify a sphere triangulation and construct its dual, whose vertices are
# the indices of the tuples in F.
assert len(F)==len(set(F))==46
I=defaultdict(list)
for i,f in enumerate(F):
    assert f==tuple(sorted(set(f))) and len(f)==3
    for e in combinations(f,2):
        I[e].append(i)
assert len(I)==69 and all(len(L)==2 for L in I.values())
T=adj(25,I)
assert len(bfs(T,[0]))==25
for u in range(25):
    edges=[tuple(v for v in f if v!=u) for f in F if u in f]
    L=adj(25,edges)
    assert all(len(L[v])==2 for v in T[u])
    assert set(bfs(L,[min(T[u])]))==T[u]
assert 25-69+46==2

P=adj(46,I.values())
assert all(len(N)==3 for N in P)
A={1,4,5,6,23,24,25,26,27,28,29,30,31,32,33}
B={2,7,8,9,10,11,12,13,14,34,35,36,37,38,39}
C={3,15,16,17,18,19,20,21,22,40,41,42,43,44,45}
assert set.union(A,B,C)==set(range(1,46))
assert len(A)==len(B)==len(C)==15

def max_path(S,a,b):
    # Exhaustively traverse all simple paths from a up to their first visit
    # to b. Only their vertex count is needed.
    def visit(cur,used):
        if cur==b:
            return len(used)
        return max((visit(v,used|{v}) for v in (P[cur]&S)-used),default=0)
    return visit(a,{a})

for S,mandatory,(a,b) in ((A,1,(6,23)),(B,2,(7,13)),(C,3,(15,21))):
    boundary={(u,v) for u in S for v in P[u]-S}
    assert len(boundary)==3 and (mandatory,0) in boundary
    assert {u for u,v in boundary if v!=0}=={a,b}
    m=max_path(S,a,b)
    assert m==14
    print(f'Fragment between {a} and {b}: at most {m} vertices.')

# Star exactly the nonouter triangular faces. Vertex 24+i is the
# star center of face i for i=1,...,45.
G=adj(70,list(I)+[(u,24+i) for i,f in enumerate(F) if i for u in f])
facial=[F[0]]+[(u,v,24+i) for i,f in enumerate(F) if i
                               for u,v in combinations(f,2)]
assert len(facial)==136
assert sum(map(len,G))==2*204
assert all(len(bfs(G,[next(u for u in range(70) if u not in S)],set(S)))
           ==70-len(S) for s in range(3) for S in combinations(range(70),s))
D=bfs(G,F[0])
assert sorted(Counter(D.values()).items())==[(0,3),(1,43),(2,24)]
hd=Counter(1+max(bfs(G,face).values()) for face in facial)
assert sorted(hd.items())==[(3,1),(4,63),(5,72)]
print('Vertex counts in successive layers:', sorted(Counter(D.values()).items()))
print('Peeling-depth counts across all faces:', sorted(hd.items()))
