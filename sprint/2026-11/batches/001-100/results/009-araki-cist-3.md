# Three-layer counterexample for completely independent spanning trees

**Primary source:** [original statement](https://arxiv.org/html/2606.12827#S6).

**Scope:** Conj. 6.1: 70 vertices, 204 edges, exact outerplanarity 3, with no pair of completely independent spanning trees.

**Replay:** [009-verify-counterexample.py](../replay/009-verify-counterexample.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: complete exact counterexample.** [Araki, Conjecture 6.1](https://arxiv.org/html/2606.12827#S6) asserts that every 3-connected 3-outerplanar triangulated disc admits two completely independent spanning trees (CISTs). The counterexample has **70 vertices and 204 edges**, has layer sizes **3, 43, 24** in the exhibited embedding, and has minimum outerplanarity 3 over all embeddings. This is distinct from the previously proved all-\(k\) existence statement of Conjecture 6.2.

**Construction.** Take the dual \(T\) of Tutte’s 46-vertex cubic graph \(P\), with the face corresponding to Tutte’s central vertex chosen as the outer face. Add a degree-three face center in every triangular face **except the outer face**. Call the resulting plane triangulation \(G\). The 46 triangular faces of \(T\), labeled by their dual vertex numbers \(0,\ldots,45\), appear explicitly in the verifier below; face 0 is \((0,1,2)\). This is a one-center deletion from the starred dual that Araki constructs in §5. The triangle table was generated independently from the [standard Tutte adjacency data](https://networkx.org/documentation/stable/_modules/networkx/generators/small.html#tutte_graph), but the verifier works directly from that table and does not need to recognize the Tutte graph.

## Why this is a 3-connected triangulated disc of exact depth 3

The base table gives a connected triangulated sphere: it has 25 vertices, 69 edges, 46 triangles; every edge occurs twice; and every vertex link is a single cycle. These local facts certify a connected closed surface, and its Euler characteristic is 2, so the surface is a sphere. The operations inside the 45 faces leave a simple spherical triangulation and the outer face \((0,1,2)\) unchanged. Every simple planar triangulation with at least four vertices is 3-connected; alternatively the checker verifies 3-connectivity directly by deleting every set of at most two vertices.

For any triangulation and chosen outer facial triangle \(F\), peeling layers correspond to graph distances from \(F\), plus one. Indeed, after the first step the deleted set \(U\) is connected and touches the original outer face. Every remaining neighbor of \(U\) is exposed by the removed edge into that connected void. A remaining vertex with no neighbor in \(U\) has all its incident triangles intact, so it cannot be exposed to the enlarged outer face. The first layer is \(F\) itself, and induction gives the successive distance levels. In the base triangle table the distance-0 vertices from face 0 are \(0,1,2\), the distance-1 vertices are \(3,\ldots,21\), and the distance-2 vertices are \(22,23,24\). Every bounded face includes a vertex of distance at most 1, so each of its 45 centers is within distance 2. Indeed the layers of \(G\) have sizes 3, 43, and 24. Thus this is a 3-outerplanar embedding. For completeness, the checker tests all 136 choices of facial triangle as the outer face and finds depths distributed as 3 once, 4 sixty-three times, and 5 seventy-two times. Whitney’s uniqueness theorem applies since \(G\) is 3-connected; thus no other planar embedding gives smaller depth.

## Necessary dual-cycle condition for a partial star

Suppose two CISTs exist in a graph on at least three vertices. There is a red/blue vertex partition with both induced sides connected and with no tree component in the crossing graph (Araki’s Theorem 2.2). Only necessity is used; here is a direct verification. The two trees are edge-disjoint and share no vertex that is internal to both. The first statement follows by considering the endpoints of any putative shared edge. For the second, the components of each tree with a common internal vertex removed give two nontrivial partitions of the remaining vertices. Some pair is separated in both partitions: otherwise every pair lying in different parts of the first partition would lie in the same part of the second, forcing the latter to have only one part. The paths for this pair would share the removed vertex internally, a contradiction. Give the internal vertices of each tree its own color and assign vertices internal to neither arbitrarily. The internal vertices of each tree are connected, and an assigned leaf is adjacent in that tree to an internal vertex, so each color class induces a connected graph. A vertex has a unique incident edge in the opposite-color tree, since it is a leaf there. This edge joins it to an opposite-colored internal vertex. The chosen crossing edges are all distinct: within a tree, chosen edges have different leaf endpoints; and the trees have no common edges. Each component of the crossing graph consequently has at least as many edges as vertices, so none is a tree.

Now apply this partition to \(G\). Each of the 45 starred rims in \(T\) is mixed. If one is monochromatic and its center agrees in color, then the center is isolated in the crossing graph. If the center disagrees, then it is isolated in its own induced color class, hence that class is a singleton. Its crossing component is then a three-edge star. Both cases violate the necessary condition. Both colors occur on old vertices, and the two induced color classes remain connected upon restriction to \(T\): any same-color path through a center can shortcut across the adjacent vertices of the triangular rim.

Because any triangle has either zero or two crossing edges, the duals of the crossing edges of \(T\) form a disjoint union of cycles in \(P=T^*\), containing all 45 starred face-vertices. In fact there is just one cycle. Draw the dual in the usual way, crossing each primal edge only by its corresponding dual edge. Choose one component cycle, a Jordan curve. The two color classes of \(T\) are connected and no monochromatic edge crosses the curve, and a primal edge crossed by the curve has opposite-colored endpoints on opposite sides. Thus the two whole classes lie on opposite sides. Every crossing edge must therefore cross the curve, which says that its dual is on the chosen cycle. Consequently a pair of CISTs in \(G\) forces a single cycle of \(P\) through every vertex other than possibly 0.

## No such cycle exists

The vertices \(1,\ldots,45\) of \(P\) split into three 15-vertex Tutte fragments, given below in the code. Each has a three-edge boundary: one attachment to the central vertex 0, and two to other fragments. In these labels the respective **noncentral attachment endpoints inside** the fragments are \((6,23),(7,13),(15,21)\); the respective central attachment edges are \(1\!-!0,2\!-!0,3\!-!0\).

Suppose a simple cycle visits all 45 noncentral vertices. In each fragment it must use a positive even number of the three boundary edges, hence two. Its restriction to that fragment is therefore a single path visiting all 15 vertices. That path cannot join the two noncentral attachment endpoints. This is the classical compulsory-edge property of [Tutte’s fragment](https://academic.oup.com/jlms/article-abstract/s1-21/2/98/2194241), stated explicitly as [Sinna et al., Lemma 1(ii)](https://onlinelibrary.wiley.com/doi/10.1155/2021/1593006); the embedded verifier independently enumerates every simple path between those two endpoints in each labeled fragment and returns maximum vertex count **14** for all three. Therefore the cycle must use the central attachment edge of each fragment. It would use all three edges incident to vertex 0, impossible for a simple cycle. This simultaneously excludes both the cycle that visits vertex 0 and the cycle that omits it. Contradiction.

This proves the stated graph is a counterexample. Targeted public searches for a solution of Conjecture 6.1 and for this exact partial-star construction found Araki’s preprint and summaries, but no earlier disproof. This is not a claim of established priority.

## Self-contained exact replay

Run the following with Python 3, assertions enabled. It verifies the sphere, the 45-center graph, all single/double vertex deletions, all outer triangle depths, and the three fragment path obstructions. Only the standard library is needed.

Expected output:

```
Fragment between 6 and 23: at most 14 vertices.
Fragment between 7 and 13: at most 14 vertices.
Fragment between 15 and 21: at most 14 vertices.
Vertex counts in successive layers: [(0, 3), (1, 43), (2, 24)]
Peeling-depth counts across all faces: [(3, 1), (4, 63), (5, 72)]
```

```python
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
```
