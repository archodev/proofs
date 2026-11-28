# Outerplanar deletion thresholds for completely independent spanning trees

**Primary source:** [original statement](https://arxiv.org/html/2606.12827#S6).

**Scope:** Conj. 6.2: for every k≥4 constructs 3-connected triangulated discs whose minimum over embeddings is exactly k, with no two completely independent spanning trees.

**Replay:** [007-base.py](../replay/007-base.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Result:** complete proof of [Toru Araki, Conjecture 6.2](https://arxiv.org/html/2606.12827#S6). In fact our examples have minimum outerplanarity exactly \(k\) over *all* planar embeddings. They are spherical triangulations, so taking an appropriate face as the outer face makes them triangulated discs. The family is constructive: use the nested-face chain below until the first time the exact outerplanarity reaches \(k\).

## 1. Starred triangulations and the obstruction

For a simple 3-connected spherical triangulation \(T\), let \(S(T)\) be the result of inserting a new degree-three vertex in every triangular face and connecting it to the rim. Each insertion preserves 3-connectivity: after removing any at most two vertices, the surviving old graph remains connected and every surviving new vertex has a surviving old neighbor. This applies to all the insertions, sequentially or simultaneously. The resulting graph is again a simple spherical triangulation.

Péterfalvi's obstruction, used in [Araki, §5](https://arxiv.org/html/2606.12827#S5), is that \(S(T)\) has no pair of completely independent spanning trees (CISTs) whenever \(T^*\) is non-Hamiltonian. Here is a short reproduction using Araki's [CIST-partition characterization, Theorem 2.2](https://arxiv.org/html/2606.12827#S2). In a CIST-partition with two colors, both induced color classes are nonempty and connected, and the crossing graph has no tree components, so in particular no isolated vertices. Each triangular rim of \(T\) must be mixed: if monochromatic and the center shares its color, the center is isolated in the crossing graph; if the center is opposite-colored, its induced color class is a singleton by connectedness, and its crossing component is a star, a tree. Thus both colors occur on old vertices. Removing the centers leaves both induced color classes connected in \(T\), since every same-color walk through a center can shortcut directly across its triangular rim.

Each mixed face of \(T\) has exactly two crossing edges. Their dual edges form a spanning 2-regular graph of \(T^*\). It is a single cycle: in the usual dual drawing, pick any one cycle and an old edge crossing it. Its endpoints have opposite colors and lie on opposite sides. Since each induced color class of \(T\) is connected and has no edges crossing this dual cycle, the two color classes lie on opposite sides throughout. Every old crossing edge must therefore intersect the chosen dual cycle; by the dual drawing that means its own dual edge lies on the cycle. Thus the spanning 2-regular graph is a Hamiltonian cycle in \(T^*\), contradiction.

## 2. Iteration preserves the obstruction

Begin with \(T_0\) the spherical dual of the usual Tutte graph, a non-Hamiltonian cubic polyhedral graph. This is exactly Araki's base construction: [Theorem 5.1](https://arxiv.org/html/2606.12827#S5) gives an embedding of \(H_0=S(T_0)\) of depth 4. Section 5 below verifies that 4 is also the minimum, although only the theorem's upper bound is needed.

Stellating a face \(abc\) of \(T\) means inserting a vertex \(z\) in it and joining \(z\) to \(a,b,c\). In the cubic dual this replaces the vertex corresponding to \(abc\) by a triangle with one attachment per triangle vertex to the corresponding former neighbor. Any Hamiltonian cycle after this operation would cross the three-edge cut around the replacement triangle a positive even number of times, necessarily twice. It passes through all three triangle vertices in one path segment. Contracting that segment to the old vertex gives a Hamiltonian cycle before the operation. Hence stellating any face preserves non-Hamiltonicity of the dual. In particular all \(H_i=S(T_i)\) formed by repeated stellations are 3-connected and have no pair of CISTs.

At the level of \(H=S(T)\), stellating \(abc\) is especially simple: the old star center \(z\) of \(abc\) becomes the new vertex of \(T'\), and the only changes from \(H\) to \(H'=S(T')\) are three new degree-three vertices, one inserted in each of \(abz,bcz,caz\). In particular all three are adjacent to the old vertex \(z\), they are pairwise nonadjacent, and old distances are unchanged because a path through a new degree-three vertex can shortcut along the old triangular rim.

## 3. Minimum outerplanarity cannot skip an integer

Let \(F\) be the three vertices of a face chosen as the outer face of a spherical triangulation \(H\). Its peeling depth equals
\[
d(H,F)=1+\max_{v\in V(H)}\operatorname{dist}_H(v,F).
\]
Indeed, when the connected set \(U\) of already deleted vertices contains \(F\), each remaining neighbor of \(U\) is incident to the new outer face: a removed edge to \(U\) gives an approach to it from the connected void attached to the original outer face. Conversely, a remaining vertex with no neighbor in \(U\) has all its original incident triangles intact, so it is not exposed to the enlarged outer face. The first round removes exactly \(F\); thereafter the deletion rounds are the successive graph-distance levels. Denote by \(d(H)\) the minimum over facial triples. By Whitney uniqueness for 3-connected planar graphs, every planar embedding corresponds to a choice of outer face of the spherical embedding (reflection is irrelevant), so this is the minimum outerplanarity in the question.

For the update \(H\longmapsto H'\) above, we have
\[
d(H)\le d(H')\le d(H)+1.
\]

*Lower bound.* For any new facial triangle \(F'\), let \(F\) be its containing old facial triangle (or itself if unchanged). For any old vertex \(v\), distance to \(F'\) in \(H'\) is at least its old distance to \(F\) in \(H\): an old target is in \(F\), and a new target has only old neighbors in \(F\). Use also that no old distances change. Taking the maximum over old vertices and then the minimum over new faces proves the bound.

*Upper bound.* Fix a minimizing old face \(F\), and put \(r=d(H)-1\). If \(F\) remains a face, all old vertices are still within distance \(r\) of it, and every new vertex is within \(r+1\) via an old neighbor. If \(F\) is subdivided, it is one of \(abz,bcz,caz\), hence contains \(z\). Choose a replacement face \(F'\) that still contains \(z\). Every old vertex lies within \(r+1\) of \(z\) because \(F\) was a clique of diameter 1, and every new vertex is adjacent to \(z\). This proves the upper bound.

## 4. An explicit chain forces unbounded minimum depth

Choose any ordered face \((v_0,v_1,v_2)\) of \(T_0\). At step \(i\), stellate the currently selected face \(F_i=(v_i,v_{i+1},v_{i+2})\) by inserting \(v_{i+3}\), and select \(F_{i+1}=(v_{i+1},v_{i+2},v_{i+3})\) for the next step. Then \(F_{i+3}\) is vertex-disjoint from and strictly inside \(F_i\). After \(3r\) steps the original face and each of \(F_3,F_6,\ldots,F_{3r-3}\) are nested disjoint separating triangles in \(T_{3r}\), and they stay separating in \(H_{3r}=S(T_{3r})\). An old vertex outside \(F_0\) and the inside vertex \(v_{3r}\) are separated by all \(r\) triangles. Any path between them must meet a vertex of every triangle, so their distance is at least \(r+1\). For any facial triangle \(F\) in \(H_{3r}\), the diameter is at most \(2\max_v \operatorname{dist}(v,F)+1\), by routing between two closest vertices of the three-vertex clique. Therefore \(d(H_{3r})\ge1+r/2\), in particular the minimum tends to infinity.

Since \(d(H_0)\le4\), and the integer sequence of minimum depths is nondecreasing, never increases by more than one, and is unbounded, it takes every integer value \(k\ge4\). The first such index is at most \(6(k-1)\). Choose an outer face attaining the minimum for that index. This proves the conjecture.

## 5. Independent finite check of the exact base, optional

The included Python script uses only the standard library. The Tutte adjacency comes from the [NetworkX Tutte-graph source data](https://networkx.org/documentation/stable/_modules/networkx/generators/small.html#tutte_graph). It finds the 25 facial cycles by enumerating induced cycles whose deletion leaves a connected graph. Each such cycle is facial in the known spherical embedding: vertices cannot exist on both sides if deletion leaves a connected graph, while the empty side contains no chord because the cycle was induced. Finding exactly 25 then exhausts the faces by Euler (46 vertices, 69 edges). The graph dual is assembled from the face incidences and starred. BFS from every one of the 138 possible outer faces yields depth 4 for 66 faces and depth 5 for 72 faces, in agreement with Araki; hence the abstract minimum is exactly 4. With argument \(k\), the script then generates the first graph in the explicit chain of minimum depth \(k\).

Run `python3 replay/007-base.py` for the base or e.g. `python3 replay/007-base.py 12` for the replay.

## Executable replay

```python
#!/usr/bin/env python3
from collections import Counter, defaultdict
from itertools import combinations

# Tutte graph data, one row of upper-triangular adjacency per vertex.
ROWS='''1 2 3;4 26;10 11;18 19;5 33;6 29;7 27;8 14;9 38;10 37;39;12 39;13 35;14 15;34;16 22;17 44;18 43;45;20 45;21 41;22 23;40;24 27;25 32;26 31;33;28;29 32;30;31 33;32;;;35 38;36;37 39;38;;;41 44;42;43 45;44;;'''

def graph(edges,n):
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v); adj[v].add(u)
    return adj

def bfs(adj,src,excluded=frozenset()):
    d={u:0 for u in src}
    todo=list(src)
    for u in todo:
        for v in adj[u]-excluded:
            if v not in d:
                d[v]=d[u]+1
                todo.append(v)
    return d

def tutti():
    out=[[int(v) for v in row.split()] for row in ROWS.split(';')]
    assert len(out)==46
    return graph(((u,v) for u,row in enumerate(out) for v in row),46)

def peripheral(adj):
    V=set(range(len(adj)))
    cycles=[]
    def visit(start,path):
        for v in adj[path[-1]]:
            if v<=start or v in path or any(v in adj[u] for u in path[1:-1]):
                continue
            if len(path)>1 and v in adj[start]:
                if path[1]<v:
                    cyc=tuple((*path,v))
                    outside=V-set(cyc)
                    if outside and len(bfs(adj,[min(outside)],set(cyc)))==len(outside):
                        cycles.append(cyc)
            else:
                visit(start,(*path,v))
    for v in V:
        visit(v,(v,))
    return sorted(cycles)

def dual_from_faces(Pfaces,n):
    edge2face=defaultdict(list)
    for i,C in enumerate(Pfaces):
        for u,v in zip(C,C[1:]+C[:1]):
            edge2face[tuple(sorted((u,v)))].append(i)
    assert len(edge2face)==69
    assert all(len(pair)==2 for pair in edge2face.values())
    assert len({tuple(sorted(a)) for a in edge2face.values()})==69
    adj=graph(edge2face.values(),len(Pfaces))
    triangles=tuple(tuple(i for i,C in enumerate(Pfaces) if v in C) for v in range(n))
    assert all(len(F)==3 for F in triangles)
    return adj,triangles

def star(T,facial):
    e={(u,v) for u,N in enumerate(T) for v in N if u<v}
    outer=[]
    for z,C in enumerate(facial,len(T)):
        e.update((v,z) for v in C)
        outer.extend((u,v,z) for u,v in combinations(C,2))
    return graph(e,len(T)+len(facial)),outer

def depth_hist(H,faces):
    return Counter(1+max(bfs(H,F).values()) for F in faces)

def stars_depth():
    P=tutti()
    assert all(len(N)==3 for N in P)
    assert all(len(bfs(P,[next(i for i in range(46) if i not in S)],set(S)))==46-len(S)
               for size in range(3) for S in combinations(range(46),size))
    faces=peripheral(P)
    assert len(faces)==25 # 69 - 46 + 2
    T,triangles=dual_from_faces(faces,len(P))
    H,outer=star(T,triangles)
    depths=depth_hist(H,outer)
    print('faces of Tutte graph:', Counter(map(len,faces)))
    print('starred dual depth distribution:', sorted(depths.items()))
    print('first face attaining 4:', next(F for F in outer if max(bfs(H,F).values())==3))
    assert min(depths)==4
    return triangles

if __name__=='__main__':
    stars_depth()

def sequence():
    # Set up the triangular faces of T_0, the dual of the Tutte graph.
    P=tutti()
    _,facial=dual_from_faces(peripheral(P),len(P))
    triangles=set(facial)
    active=facial[0]
    nT=25
    while True:
        tri=sorted(triangles)
        T=graph((e for C in tri for e in combinations(C,2)),nT)
        H,faces=star(T,tri)
        depth,opt=min((1+max(bfs(H,F).values()),F) for F in faces)
        yield depth,opt,H,faces
        triangles.remove(tuple(sorted(active)))
        triangles.update(tuple(sorted((u,v,nT))) for u,v in combinations(active,2))
        active=active[1],active[2],nT
        nT+=1

def exact_example(k):
    assert k>=4
    for i,(depth,opt,H,faces) in enumerate(sequence()):
        if depth==k:
            assert i<=6*(k-1)
            return i,opt,H,faces

if __name__=='__main__':
    from sys import argv
    if len(argv)>1:
        k=int(argv[1])
        i,F,H,_=exact_example(k)
        print('k, steps, vertices, edges, optimum outer triangle:',
              k,i,len(H),sum(map(len,H))//2,F)

```
