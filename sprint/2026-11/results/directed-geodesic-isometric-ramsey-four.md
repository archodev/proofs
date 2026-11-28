# A 24-vertex host for every orientation to contain a directed geodesic of length 3

2026-11-28. Taras Banakh's [2018 MO301400](https://mathoverflow.net/questions/301400/what-is-the-smallest-number-of-vertices-in-a-graph-whose-every-orientation-conta) asks explicitly to improve his upper bound 30, or better give the exact isometric Ramsey number of the directed four-vertex path. [Banakh–Idzik–Pikhurko–Protasov–Pszczoła, J. Graph Theory 94 (2020), 175–191](https://doi.org/10.1002/jgt.22513), Remark 3.8 and Question 3.9, retains the upper bound 30 and asks the exact value; a full copy is [available here](https://rose-kiwi.lnx.warwick.ac.uk/E/BanachIdzikPikhurkoProtasovPszczola20jgt.pdf). The MO primary currently shows no answer. Exact ID/title, author/title, isometric oriented Ramsey/geodesic, and LeftToSolve/TheoremDB/AI Proof Watch searches found no later smaller host. The exact minimum is not established here; the explicitly requested improving-upper-bound branch is settled by \(IR(\vec I_4)\le24\) (exact finite certificate), with a simple analytic proof of \(IR(\vec I_4)\le28\).

Let \(B\) have a hub \(r\), a triangle \(u_0u_1u_2u_0\), and three degree-two vertices \(x_0,x_1,x_2\) on the internally disjoint two-edge spokes \(r-x_i-u_i\). For each pair \(i,j\), the five vertices \(r,x_i,u_i,u_j,x_j\) induce a 5-cycle. Any orientation of an odd cycle has a directed two-edge subpath (otherwise source/sink types would alternate around the cycle). These two-edge paths are geodesics in \(B\) because the cycles are induced, so two-step endpoints are distinct and nonadjacent in \(B\).

**Key claim.** Every orientation of \(B\) has at least two distinct vertices that start a directed two-edge geodesic. Suppose there is just one such start. It must be in all three induced 5-cycles, so it is \(r\). In each two-spoke 5-cycle a directed two-edge path starting at \(r\) must have one fully forward spoke \(r\to x_i\to u_i\). Hence at least two of the three spokes are fully forward. For any fully forward spoke \(i\), an outward triangle edge \(u_i\to u_j\) would create \(x_i\to u_i\to u_j\), a directed two-edge geodesic because \(x_i\) is not adjacent to \(u_j\). Its start is not \(r\), a contradiction. Thus every fully forward spoke ends at a sink within the triangle, and a tournament triangle cannot have two sinks. This proves the claim.

Now take \(B\square K_4\). In each of the four \(B\)-fibers select two starts from the claim, giving eight distinct fiber-vertex marks among seven possible row coordinates. Two fibers share a start row. Their same-row vertices are adjacent by the \(K_4\) factor. That edge points toward one of the starts, so prepend it to the directed two-edge path beginning at that start. Its endpoint rows have \(B\)-distance two, and its endpoint fibers are different. Cartesian product distance is the sum of coordinate distances (each edge changes only one coordinate; concatenate shortest coordinate paths to attain the sum). Thus the resulting directed path is a geodesic of length \(2+1=3\) in the full host, not just an induced path.

The same argument works for any graph \(F\) in which every orientation has \(s\) distinct starts of an isometric \(\ell\)-edge directed path: \(F\square K_{\lfloor |V(F)|/s\rfloor+1}\) forces an isometric \((\ell+1)\)-edge directed path. The new feature here is \(F=B\), \(\ell=2\), \(s=2\). Using \(F=C_5,s=1\) recovers the original 30 bound.

Initial finite discovery confirmation encoded all geodesic length-three paths as signed NAE-3-SAT: each undirected edge chooses its direction, and each path whose endpoints have full-graph distance three yields two clauses excluding its two all-consistent orientations. On the host above the 78 variables and 864 clauses are inconsistent, in 1,931 recursive DPLL nodes with one global edge bit fixed by direction reversal. The argument above requires no computation.

### Why the obvious smaller \(C_5\square K_5\) does not work

In its five \(C_5\)-fibers orient each with exactly one mixed vertex (one incoming and one outgoing horizontal edge), with that two-edge path running in the same cyclic forward direction in every fiber and the mixed rows all distinct. This orientation exists by alternating the directions along the odd cycle except for the one forward pair. Each horizontal vertex is therefore a source, a sink, or the unique forward mixed vertex in its fiber; each row contains at most one mixed vertex, at most one marked source (start of a directed 2-path), and at most one marked sink (end of one). At each row orient its clique forward in a total order listing all horizontal sources first, then the mixed vertex if any, then all horizontal sinks; break ties by listing the marked source first and the marked sink last. A length-three geodesic would take two horizontal steps and one row-clique step, by the distance sum. If its clique step is first or last, the marked source/sink condition forbids it. If between the horizontal steps, the two horizontal steps traverse two consecutive cycle edges in the same cyclic direction. In the forward case the clique step would have to go from a horizontal sink or mixed vertex to a horizontal source or mixed vertex, impossible by the order and uniqueness of the mixed vertex. In the backward case it would go from a horizontal sink to a horizontal source, as there are no backward mixed vertices. Thus it is avoided.

The original optimal integer, and the companion question for all oriented trees on four vertices, remain separate.


## Stronger computer-assisted bound: 24

There is a 24-vertex witness \(F\square K_3\). The base graph \(F\) has vertices \(0,\ldots,7\) and the following fifteen undirected edges:

    12 03 23 04 14 45 06 16 26 36 56 27 37 47 57

This improves the best previously located upper 30 by six; it is the same requested branch as the analytic upper 28, not an additional separate claim. It does not establish optimality.

The full host has 69 edges. Here is a self-contained exact standard-library verifier, independent of the C++ discovery search. For every undirected three-edge walk whose endpoints have distance exactly three in the full host, make a Boolean variable for each edge orientation and add the two clauses excluding uniform direction along that walk in either sense. The distance test also ensures the walk is a simple isometric path. It suffices to use one direction of each walk, picked by the endpoint index. These constraints are satisfiable exactly when some orientation avoids the forbidden directed geodesic. The 1,008 clauses are inconsistent. The verifier processes all clauses at every node, applies any forced literals simultaneously, and branches both ways on one unassigned literal otherwise. Fixing the first orientation bit uses global reversal symmetry. The check gives no avoiding orientation after 2,113 recursive calls.

```python
from collections import deque

# F square K3; the first coordinate ranges over the base's eight vertices.
base=[(2,1),(3,0),(3,2),(4,0),(4,1),(5,4),(6,0),(6,1),
      (6,2),(6,3),(6,5),(7,2),(7,3),(7,4),(7,5)]
n=24
edges=[(3*i+t,3*j+t) for i,j in base for t in range(3)]
edges += [(3*i+t,3*i+u) for t in range(3) for u in range(t+1,3)
          for i in range(8)]
adj=[[] for _ in range(n)]
literal={}
for k,(i,j) in enumerate(edges):
    adj[i].append(j); adj[j].append(i)
    literal[i,j]=(1<<k,0)
    literal[j,i]=(0,1<<k)

dist=[]
for s in range(n):
    d=[-1]*n;d[s]=0
    Q=deque([s])
    while Q:
        u=Q.popleft()
        for v in adj[u]:
            if d[v]<0:d[v]=1+d[u];Q.append(v)
    dist.append(d)
clauses=[]
for i in range(n):
    for j in adj[i]:
        for k in adj[j]:
            for l in adj[k]:
                if i>=l or dist[i][l]!=3:continue
                # A set bit means the corresponding edge follows the
                # orientation in the edges list. The two clauses forbid
                # all three following or all three opposing this walk.
                P,N=0,0
                for e in ((i,j),(j,k),(k,l)):
                    p,q=literal[e]
                    P|=p;N|=q
                clauses.extend(((P,N),(N,P)))
assert len(edges)==69 and len(clauses)==1008

visits=0
def possible(true,false):
    global visits
    visits += 1
    while True:
        pt=pf=choose=0;m=len(edges)+1
        freq=[0]*len(edges)
        for p,q in clauses:
            if (true&p) or (false&q):continue
            R=(p|q)&~(true|false)
            if R==0:return False
            t=R.bit_count()
            if t<m:m=t;choose=R
            if t==1:pt|=R&p;pf|=R&q
            while R:
                u=R&-R; R^=u
                freq[u.bit_length()-1]+=1
        if pt&pf:return False
        if pt|pf:
            true|=pt;false|=pf
            continue
        if not choose:return True
        z=1<<max((i for i in range(len(edges)) if (choose>>i)&1),
                 key=lambda i:freq[i])
        return possible(true|z,false) or possible(true,false|z)

# Simultaneous reversal preserves whether an orientation avoids geodesics.
assert not possible(1,0)
print(f"{n} vertices, {len(edges)} edges, {len(clauses)} clauses, "
      f"no avoiding orientation after {visits} exact search calls.")
```


### Faster independent 24-vertex verifier using only the eight-vertex base

The base \(F\) has diameter two. An oriented product \(F\square K_3\) can only have a geodesic of length three that takes two steps in \(F\) and one clique step. For two oriented fibers \(A,B\), at row \(y\) the edge pointing from \(A\) to \(B\) is forbidden exactly when one of:

1. \(y\) starts a directed two-edge \(F\)-geodesic in \(B\) (clique edge first);
2. \(y\) ends such a geodesic in \(A\) (clique edge last);
3. \(A\) has \(x\to y\) and \(B\) has \(y\to z\), with \(x,z\) distinct and nonadjacent in \(F\) (clique edge in the middle).

These are exact since each listed sequence has endpoints in different fibers and at base distance two. If both directions are forbidden in some row, the pair of fiber orientations is incompatible; otherwise choose a permissible direction independently in each row, as no geodesic uses more than one clique edge. In particular compatible fibers have disjoint starts, and also disjoint ends. There are 32,768 orientations of \(F\), each having at least two starts and at least two ends as the exact script checks. Thus in a hypothetical triple each orientation would have at most four starts and four ends. Among the 856 such orientations, the compatibility graph has 3,892 edges and no triangle. The following independent verifier runs in well under one second. It does not inspect any orientation of the larger graph directly.

```python
base=[(2,1),(3,0),(3,2),(4,0),(4,1),(5,4),(6,0),(6,1),
      (6,2),(6,3),(6,5),(7,2),(7,3),(7,4),(7,5)]
B=[0]*8
for x,y in base:
    B[x]|=1<<y; B[y]|=1<<x
N=[255^(B[x]|(1<<x)) for x in range(8)]
assert all(B[x]&B[y] for x in range(8) for y in range(8) if (N[x]>>y)&1)

def bits(n):
    while n:
        b=n&-n;n^=b;yield b.bit_length()-1

candidates=[]
for s in range(1<<len(base)):
    out=[0]*8; ins=[0]*8
    for i,(x,y) in enumerate(base):
        if (s>>i)&1:x,y=y,x
        out[x]|=1<<y;ins[y]|=1<<x
    start=end=0
    for x in range(8):
        reach=0
        for y in bits(out[x]):reach|=out[y]&N[x]
        if reach:start|=1<<x;end|=reach
    k,l=start.bit_count(),end.bit_count()
    assert k>=2 and l>=2
    if k>4 or l>4:continue
    blocked=[0]*8
    for y in range(8):
        for x in bits(ins[y]):blocked[y]|=N[x]
    candidates.append((start,end,out,blocked))

P=len(candidates)
G=[set() for _ in range(P)]
for i,(sa,ea,oa,ma) in enumerate(candidates):
    for j in range(i+1,P):
        sb,eb,ob,mb=candidates[j]
        if sa&sb or ea&eb:continue
        for y in range(8):
            ab=((sb|ea)>>y)&1 or ma[y]&ob[y]
            ba=((sa|eb)>>y)&1 or mb[y]&oa[y]
            if ab and ba:break
        else:G[i].add(j)
assert P==856 and sum(map(len,G))==3892
assert not any(G[i]&G[j] for i in range(P) for j in G[i])
print("diameter 2; 856 candidates, 3892 compatible pairs, no triangles")
```

Further search scoped only to candidate models, not an unrestricted lower bound: all 12,346 unlabeled eight-vertex base graphs are generated by successive neighborhood extension and canonical labeling. Among the 6,322 with chromatic number at least four, seven produce a forcing product with K3. None of their vertex-deleted subgraphs, none of 14,168 such vertex deletions followed by a further single edge toggle (using fiber symmetry), and none of 1,932 pair identifications provided a 23-vertex host. These negative searches do not determine the exact number.


### Related four-vertex oriented-tree upper bound (not an exact value or separate tally)

The same 24-vertex host forces every isometric orientation of the four-vertex path and both mixed orientations of the four-vertex star, but does not force the pure in/out star. For reproducibility, in the first Python verifier retain `literal`, `adj`, `dist`, and `possible`, but replace the call fixing the first bit by each following test (no reversal bit is fixed because a general target need not be self-converse). For a nonmonotone path target, orient a 3-edge walk using bits \(s\in\{5,3\}\) (binary 101 or 011, low bit first), and add the clause excluding those directions; also exclude the bitwise complement of the reversal of the three target bits, since the isomorphic path may be embedded with either endpoint leading. For the mixed star, enumerate centers \(y\) and all triples of independent neighbors. Exclude each of the three combinations with exactly one outward arc from \(y\). For each clause, add to its negative mask any edge variable required by the copy to be true, and to its positive mask any edge variable required to be false. Test the feasibility of avoiding the given target with `possible(0,0)`. The two nonmonotone path tests each have 1,008 clauses and no solution (87 and 19 recursion nodes in the exact C++ implementation); the mixed star test has 549 clauses and no solution (193 nodes). Global reversal gives the opposite mixed star. The path cases listed are all its orientation types up to path isomorphism and global reversal.

The disjoint union of this host and \(K_{4,5}\) therefore forces all oriented trees of order four on 33 vertices. In any orientation of \(K_{4,5}\), because \(20>2\cdot9\), some vertex has outdegree at least three and some vertex has indegree at least three. Each produces the corresponding pure star isometrically, as all its leaves are pairwise nonadjacent. One bridge between the two components may be added without changing distances inside either piece if connectivity is desired. This only improves the 42-vertex upper bound of JGT Remark 3.8; it does not determine either exact value or show whether the two exact numbers are distinct.
