# Counterexamples to adjacency nullspace factorization for R-disjoint flower blocks

**Source:** [Original problem](https://arxiv.org/html/2603.09797).

**Complete disproof.** Two explicit connected R-disjoint simple graphs refute both natural readings of Problem 5.8. The nine-vertex example has a genuinely mixed null-vector, so the global kernel is not even a direct sum of its intersections with the two block coordinate subspaces. The eleven-vertex example also refutes equality of global nullity and the sum of the induced-block nullities.

## Exact source and scope

Kevin Pereyra, [arXiv:2603.09797v1, §5, Problem 5.8](https://arxiv.org/html/2603.09797v1#S5), asserts that the nullspace of the adjacency matrix of an R-disjoint graph decomposes orthogonally according to the flower decomposition. The source's wording does not give an explicit equation. The following witnesses distinguish and disprove (i) orthogonal splitting into subspaces supported on the flower blocks without requiring that the whole local kernels occur, and (ii) equality with the zero-extended induced-block kernels, even weakened to additivity of their dimensions. We use real adjacency nullspaces; this is not the source's combinatorial invariant denoted ker(G).

By [§3](https://arxiv.org/html/2603.09797v1#S3), for each odd cycle C, its reach R(C) is the union over all maximum matchings M of the vertices of the M-flowers whose blossom is C. The blossom base is the unique cycle vertex unmatched within the cycle. A positive stem is a simple M-alternating even path from this base to an M-unsaturated root, only the base meeting C. From the base, its first edge is matched and its last edge is unmatched (equivalently reverse these conventions from the root). A zero-length stem is allowed. R-disjoint means at least one odd cycle, every reach nonempty and the reaches pairwise disjoint. The flower partition consists of those reaches and the remainder B(G).

## Common flower block R and two graphs

On vertices {c,p,q,a1,a2,d1,d2}, let R consist of the triangle c-p-q-c and the complete bipartite graph K(2,3) with parts {a1,a2} and {c,d1,d2}. There are no other R-edges. The two subgraphs share only c, so the only odd cycle is the triangle, call it C.

For j=2 or 4, use a disjoint graph B_j on j vertices and add the sole interblock edge a1-b. Take B_2 to be the edge b-e, and B_4 to be the cycle b-e-f-g-b. Call the resulting graphs G_j. These are simple and connected, and C remains their unique odd cycle because the interblock edge is a bridge.

### The claimed blocks are the actual flower partition

The matching number of G_j is 3+j/2: the order 7+j gives an upper bound of 3+j/2, and the three edges pq,a1d1,a2d2 plus a perfect matching of B_j attain it. No maximum matching can use a1-b. Indeed, deleting a1 leaves a triangle and two leaves at a2, with matching number 2 (at most one edge at a2 and at most one internal triangle edge); deleting b from B_j leaves matching number j/2-1. A matching containing the bridge therefore has size at most 1+2+(j/2-1)=2+j/2, one below optimum.

Every a_i and d_j is reached: choose the internal blossom edge pq, the matched edge c a_i, and match the other a vertex to the other d vertex, along with a perfect matching of the bipartite block. This maximum matching leaves d_j exposed, and c–a_i–d_j is the even alternating stem (matched, then unmatched from c; unmatched, then matched from root d_j). Therefore every a_i and d_j belongs to R(C).

No flower can reach B_j. Every maximum matching is entirely internal to the two blocks, and any such matching saturates every vertex of B_j. The unique bridge cannot be crossed twice by a simple stem, so a stem entering B_j must end at a vertex of B_j, where none is exposed. This is impossible. Therefore the actual reach is exactly R, and the actual remainder is B_j. With only one odd cycle and nonempty reach, each G_j is R-disjoint.

## Exact kernel calculations

In all three graphs R, G_2 and G_4, let a symbol also denote the corresponding coordinate of a null-vector. Rows d1,d2 yield a1+a2=0; rows p,q yield p=q=-c; the c-row then forces c=p=q=0. The a2-row gives d1+d2=0. Within R these are all constraints. Thus
\[
\ker A(R)=\operatorname{span}\{e_{a1}-e_{a2},e_{d1}-e_{d2}\},
\]
of dimension 2.

**G_2: no splitting even into the block-supported parts of the actual kernel.** The e-row yields b=0 and the b-row yields e=-a1. The a1-row then adds nothing. In particular
\[
x=e_{a1}-e_{a2}-e_e\in\ker A(G_2).
\]
Both its coordinates in R and in B_2 are nonzero. Its restriction to R extended by zero is not a kernel vector of G_2: its b-row is 1. Its restriction to B_2 extended by zero is not a kernel vector either: its b-row is −1. Any decomposition into an R-supported and a B_2-supported vector must take exactly these two coordinate restrictions, by disjoint supports. Hence not even the weakest genuine partition-support orthogonal-splitting claim holds. The local nullities do happen to add in this example (2+0=2).

**G_4: even nullity additivity fails.** Subtracting the a2-row from the a1-row gives b=0. Row e or g gives b+f=0, so f=0. The f-row implies e+g=0; subtracting it from the b-row yields a1=0, whence a2=0. The independent free differences are d1−d2 and e−g. Consequently
\[
\dim\ker A(G_4)=2,\qquad
\dim\ker A(R)+\dim\ker A(B_4)=2+2=4.
\]
Thus the induced-block kernels cannot give a direct sum even as abstract vector spaces, let alone under the canonical orthogonal embeddings.

## Priority check

[The arXiv record](https://arxiv.org/abs/2603.09797) has only v1. The next-day paper by the same author, [arXiv:2603.10315v1](https://arxiv.org/html/2603.10315v1), explicitly proves the *determinant* factorization (adjacent Conjecture 5.4) as a special case for BAB-graphs; it does not settle Problem 5.8. The named combinatorial ker(G) in that paper is an intersection of critical independent sets, not adjacency nullspace. Focused exact-title/problem-number/wording searches and MathDB, Diderot, TruReTuring, Crab, aiXiv, and Zenodo searches found no public exact 5.8 settlement. The MathDB #373533 entry concerns only the known determinant problem. This is a limited absence-of-prior finding, not an absolute priority assertion. No publication or outreach occurred.

## Independent exact replay

This standard-library Python script enumerates all maximum matchings, all odd cycles, and all legitimate alternating stems, and computes ranks over the rationals. It also checks the nine-vertex mixed null-vector and both failed block restrictions. Output columns are order, graph6 string, matching number, number of maximum matchings, reach, and (global nullity, R nullity, B nullity).

```
9 H{_Wo_@ 4 10 [0, 1, 2, 3, 4, 5, 6] (2, 2, 0)
11 J{_Wo_@?GA_ 5 20 [0, 1, 2, 3, 4, 5, 6] (2, 2, 2)
```

```python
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
```
