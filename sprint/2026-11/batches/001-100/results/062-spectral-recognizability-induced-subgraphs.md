# Exactly five graph patterns can be recognized from the host adjacency spectrum

**Primary source:** [original statement](https://digitalcommons.uri.edu/oa_diss/1678/).

**Scope:** Thesis Conj. 2.1.2: the only nonempty patterns whose induced occurrence in any finite simple host is determined by adjacency spectrum are K1, K2, K3, 2K1 and P3.

**Replay:** [062-verify-spectrum-witnesses.py](../replay/062-verify-spectrum-witnesses.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: proved in full.** Emily Barranca, [*Recognizing induced subgraph and tree structure from the adjacency spectrum of a graph*](https://digitalcommons.uri.edu/oa_diss/1678/), URI thesis (2024), Conjecture 2.1.2, printed p. 26. For a nonempty finite simple graph H, call H RS if whether an arbitrary finite simple host contains induced H is determined by the spectrum of its adjacency matrix. The only RS patterns are K1, K2, K3, 2K1, and P3. The empty pattern, if admitted, is separately vacuous and is not part of the listed nonempty classification.

## The positive direction

The order, edge count and triangle count are the number of eigenvalues, tr(A²)/2 and tr(A³)/6, respectively. These recognize K1, K2 and K3; 2K1 is recognized by comparing the edge count to the order's complete-graph value. P3-free graphs are disjoint unions of cliques: take the first three vertices of a shortest path between two nonadjacent vertices of a noncomplete component. A union of cliques has least eigenvalue at least −1 when nonempty; an induced P3 forces least eigenvalue at most −sqrt(2) by interlacing. Hosts with fewer than three vertices contain no P3.

## All patterns of minimum degree at least two, except K3

The following elementary switching proof works whether H is connected or disconnected. Fix a vertex v, keep F=H−v unchanged, and add an independent four-set X={v,a,b,c}. Each vertex of F is assigned either zero or two neighbors in X in the constructions below, with incidence to v exactly as in H, so the first host contains H. Replace every two-neighbor set by its complement in X to form the second host. This preserves the adjacency spectrum by orthogonal conjugation: use Q=J4/2−I4 on X and the identity elsewhere. Q is symmetric, Q²=I, and sends each binary column with two ones to its complement; a zero column stays zero, and the X×X block is zero.

* If minimum degree δ≥3, choose v of degree δ and partition its neighbors into three nonempty classes. In the first host give each neighbor v and its class dummy in X, and give nonneighbors none. In the switched host, v is isolated and each dummy sees exactly two classes, so all four X vertices have degree <δ. An induced H cannot use any of them; F has one too few vertices.
* If minimum degree is two and H is not K3, then |H|≥4. Choose a degree-two v with neighbors u,w and some nonneighbor z. In the first host the X-neighbor sets of u,w,z are {v,a}, {v,b}, {a,b}, respectively; all other vertices of F have zero. In the switched host the sets are {b,c}, {a,c}, {v,c}. Thus the switched host is the graph H with its missing edge vz added (identifying c in the switched host with the pattern vertex v), and one new pendant at each of u,w,z. None of the three pendant vertices can be in an induced H. The remaining order-|H| graph has one edge too many, so no induced H exists.

## Two spectrum-preserving lifts

1. **Uniform leaf corona.** Given a graph G of order g, attach t new degree-one vertices to each old vertex, obtaining C_t(G). Schur complement of the tg×tg pendant block of xI−A gives the characteristic polynomial x^(tg) p_G(x−t/x); thus cospectral G and G' have cospectral coronas. Let H have no isolated vertices and at least one leaf. Define D(H) by deleting all vertices of degree one, except retain one endpoint of each K2 component. In a connected component with at least three vertices, every surviving vertex has degree at least two in H, so an induced copy in the corona sends it to old vertices. Every K2 component sends at least one endpoint to an old vertex; retain one such endpoint. It follows that induced H in C_t(G) implies induced D(H) in G. Conversely, given induced D(H) in G, use the available new leaves to extend at each retained parent of a deleted leaf, including the retained vertex of each K2 component. For t≥|H| there are enough leaves and no unwanted edges, proving the iff. Consequently a cospectral pair distinguishing D(H) lifts to one distinguishing H.
2. **Independent blowup.** G[s] replaces each old vertex by s independent twins and each old edge by all edges between the two corresponding parts. Its adjacency matrix A(G)⊗J_s has the old eigenvalues multiplied by s and g(s−1) additional zeros, so cospectrality is preserved. If a pattern B has no false twins (distinct nonadjacent vertices with identical neighborhoods), every induced B in G[s] uses different blowup parts: same-part vertices would be false twins in the induced pattern. Thus a B-free G remains B-free after blowup. In particular, if H is made from B by duplicating some vertices into independent false twins, an asymmetric cospectral pair for B lifts to one for H: its positive member contains H after large enough blowup and its negative member still lacks B, hence lacks H.

## Induction on |H|

The known RS patterns are excluded from the negative claim. For any other H of minimum degree at least two, use the switch above.

**Isolated vertices.** Write H=H0 disjoint-union rK1 with r≥1 and no isolates in H0. If H0 is nonempty and not any of K2,P3,K3, use a pair for H0 by induction and add r isolated vertices to both hosts. A nonisolated pattern vertex cannot use a new isolate, so the negative host stays H0-free. If H0 is one of K2,P3,K3, use the exact seed pair for H0+K1 below and add r−1 isolates to both hosts: any purported H in the negative host would have all of H0 and at least one of the r other vertices old, a contradiction. When H0 is empty, r≥3. Use the seed pair for 3K1 and add r−3 isolates. The positive host has an independent r-set and the negative host does not, because adding isolated vertices increases independence number by exactly the number added.

**No isolated vertices, but at least one leaf.** D(H) is smaller and nonempty; use the leaf-corona lift if it is not one of the five RS patterns. Each original component contributes precisely one connected nonempty component to D(H): the K2 case was specified, and otherwise paths connecting surviving vertices do not need leaf vertices. When D(H) is RS, the possibilities and constructions are these:

* D(H)=K1: H is a star K1,m (allow K2), with m≥3 if H is not already a listed exception. K1,4 and C4+K1 are both cospectral, with eigenvalues 2,−2,0,0,0. After independent blowup by s=floor((m−1)/2), the former contains an induced star with m leaves, and the latter has maximum induced star size 2s leaves; the inequalities are 2s<m≤4s. (The C4 component becomes complete bipartite with each side of size 2s.)
* D(H)=2K1: H is the disjoint union of two stars with positive leaf counts. It is made from 2K2 by duplicating leaves.
* D(H)=K2: H is formed by attaching at least one leaf at each endpoint of that edge. It is made from P4 by duplicating leaves.
* D(H)=P3: H is formed by attaching at least one leaf at each endpoint and possibly leaves at the middle. It is made from P5 or from T6=P5 with one leaf attached at its middle, respectively, by duplicating leaves.
* D(H)=K3: H is a triangle with leaves at one, two, or three of its vertices, with at least one leaf because H is in this branch. It is made from the paw, bull, or net, respectively, by duplicating leaves.

The seven seeds 2K2, P4, P5, T6, paw, bull and net have no false twins and all have the verified pairs below. The independent blowup lift covers the last four bullets. This completes induction for all nonempty graphs.

## Exact finite seed certificates

The code below is self-contained, no floating point. The mask is a compact, lossless edge-list convention: for a host on 0,…,n−1, edge ij with i<j is the bit at j(j−1)/2+i. The first host contains the pattern, the second forbids it. Adjacency power traces through n determine the characteristic polynomial by Newton's identities. For all pairs the code also checks all injective pattern embeddings, not just one labeling. The data appeared by finding pairs among unlabeled graphs of order through seven with identical exact trace vectors, but proof needs only the explicit pairs. The table and code were independently replayed in Python after the C++ search.

```python
from itertools import combinations, permutations

# Numbers code edges {i,j}, i<j, by the bit at j(j-1)//2+i.
# Every named row: (pattern order, its edges, host order, positive mask, negative mask).
data = {
    "3K1":   (3, "",                   7, 237567, 131070),
    "K2+K1": (3, "01",                 5,     30,     75),
    "P3+K1": (4, "01 12",              5,     30,     75),
    "K3+K1": (4, "01 02 12",           6,   1214,   1259),
    "2K2":   (4, "01 23",              6,   1456,   1109),
    "P4":    (4, "01 12 23",           6,     86,   1100),
    "P5":    (5, "01 12 23 34",        6,     86,   1100),
    "T6":    (6, "01 12 23 34 25",     7,  35128,   3440),
    "paw":   (4, "01 02 12 03",        6,    235,   1460),
    "bull":  (5, "01 02 12 03 14",     7,   1467,  33887),
    "net":   (6, "01 02 12 03 14 25",  7,  35129,   3441),
}
def adj(n, mask):
    A = [[0]*n for _ in range(n)]
    for j in range(1,n):
        for i in range(j):
            A[i][j] = A[j][i] = (mask >> (j*(j-1)//2+i)) & 1
    return A

def traces(A):
    n = len(A)
    P = [[int(i==j) for j in range(n)] for i in range(n)]
    out = []
    for _ in range(n):
        P = [[sum(P[i][k]*A[k][j] for k in range(n))
              for j in range(n)] for i in range(n)]
        out.append(sum(P[i][i] for i in range(n)))
    return tuple(out)

def find_induced(A, k, E):
    for q in permutations(range(len(A)),k):
        if all(bool(A[q[i]][q[j]]) == ((i,j) in E)
               for i,j in combinations(range(k),2)):
            return q
    return None

for name,(k,edges,n,a,b) in data.items():
    E = {tuple(map(int,e)) for e in edges.split()}
    A,B = adj(n,a),adj(n,b)
    tr = traces(A)
    q = find_induced(A,k,E)
    assert tr == traces(B) and q is not None and find_induced(B,k,E) is None
    if name in {"2K2","P4","P5","T6","paw","bull","net"}:
        N = [{j for j in range(k) if tuple(sorted((i,j))) in E}
             for i in range(k)]
        assert len(set(map(frozenset,N))) == k
    print(name, tr, q)
```

## Source and precedence scope

The official thesis abstract confirms exactly the five named graphs and records that the author established trees, unicyclic graphs, and some other cases. The repository download returned 403 to the web fetch; the printed page and conjecture number are from the independently provided catalogue locator. Exact wording search and search for the author's named work in preparation ("Spectrally recognizable induced subgraphs") found no earlier full classification. Barranca–Barrus arXiv:2506.06934 concerns determination of double stars by their own spectrum and is different. Wang–Tang arXiv:2607.06455 concerns generalized spectral closedness (graph plus complement spectra) of some forbidden-family classes, not this adjacency-only singleton classification. The large minimum-degree cases and induction here are self-contained; no reliance on thesis partial cases or undocumented search is needed.
