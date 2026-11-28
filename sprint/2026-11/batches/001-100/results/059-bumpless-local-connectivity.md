# An isolated reduced bumpless pipe dream under physical 2-by-2 flips

**Primary source:** [original statement](https://arxiv.org/html/2603.20104v1#S4.SS2).

**Scope:** Conj. 4.2 in arXiv v1: 10×10 isolated reduced board under exactly the physical 2×2 flips. No claim about enlarging the move set to droops/undroops.

**Replay:** [059-verify-local-flips.py](../replay/059-verify-local-flips.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Complete disproof of Anderson–Panova–Petrov Conjecture 4.2** in [arXiv:2603.20104v1, §4.2](https://arxiv.org/html/2603.20104v1#S4.SS2): the state space of all order-\(n\) reduced bumpless pipe dreams is not connected under reducedness-preserving \(2\times2\) flips. An order-10 vertex is isolated even allowing all Figure 6 types, both directions, and changes of boundary permutation. This does not contradict the paper's larger-move connectivity theorem.

## The certificate

The grid has rows from north to south, columns from west to east, and pipes enter at every south edge and leave at every east edge. The alphabet is \(O\) empty, \(H\) horizontal, \(V\) vertical, \(R\) south-to-east elbow, \(J\) west-to-north elbow, and \(X\) crossing (both straights present, without connecting or swapping within the tile).

```
OOOOOOORHH
OOOOOOOVRH
OOOORHHXXH
OOOOVRHXXH
OORHXXHXXH
OOVRXJRXJR
OOVVVRXXHX
RHXXXXXXHX
VRXXXJVVRX
VVVVVRXXXX
```

Label input pipes \(1,\ldots,10\) from west to east. Adjacent tile edges match; north and west boundaries are empty; south and east boundaries have the required ten entrances and exits. Tracing each pipe yields the exit row vector
\[
 (8,7,5,4,3,10,2,1,9,6)
\]
in input-column order. The grid has 28 crossings, all involving distinct unordered pairs; the exit row vector also has 28 inversions (the independent equivalent check). Thus it is reduced. For comparison, the identity Rothe grid is another reduced order-ten state: its diagonal consists of \(R\), above the diagonal \(H\), and below \(V\).

For any move affecting four tiles only, the new \(2\times2\) pattern must have the same eight outer edge occupations as the old pattern and all four shared inner edges must match. Conversely this is exactly the source's local flip criterion before testing reducedness. Enumerating the \(6^4\) four-tuples yields exactly 16 pairs of alternatives and no outer edge signature with more than two tilings. The pairs below are in row-major tile order:

```
OVHX ↔ RJJR      OVHJ ↔ RJJO      OVRX ↔ RJVR      OVRJ ↔ RJVO
ORHX ↔ RHJR      ORHJ ↔ RHJO      ORRX ↔ RHVR      ORRJ ↔ RHVO
XHVO ↔ JRRJ      XHVR ↔ JRRX      XHJO ↔ JRHJ      XHJR ↔ JRHX
XJVO ↔ JVRJ      XJVR ↔ JVRX      XJJO ↔ JVHJ      XJJR ↔ JVHX
```

Among the grid's 81 windows, only the following 15 have an alternative in this list. Every alternative repeats a pair of pipes. The table gives a repeated pair and two locations where it crosses in the modified grid. Coordinates are one-based from the northwest; “window” gives the top-left corner.

| Window | Old → new | Repeated pair | Two crossing cells |
|---|---|---|---|
| \((1,8)\) | RHVR → ORRX | \(7,8\) | \((2,9),(6,8)\) |
| \((2,7)\) | OVHX → RJJR | \(7,8\) | \((3,9),(6,8)\) |
| \((3,5)\) | RHVR → ORRX | \(4,5\) | \((4,6),(6,5)\) |
| \((4,4)\) | OVHX → RJJR | \(4,5\) | \((5,6),(6,5)\) |
| \((5,3)\) | RHVR → ORRX | \(3,4\) | \((5,6),(6,4)\) |
| \((5,6)\) | XHJR → JRHX | \(4,5\) | \((3,9),(6,5)\) |
| \((5,9)\) | XHJR → JRHX | \(3,5\) | \((3,9),(5,5)\) |
| \((6,5)\) | XJVR → JVRX | \(2,3\) | \((5,6),(9,3)\) |
| \((6,6)\) | JRRX → XHVR | \(4,5\) | \((3,9),(6,5)\) |
| \((6,9)\) | JRHX → XHJR | \(2,5\) | \((3,9),(9,5)\) |
| \((7,2)\) | OVHX → RJJR | \(2,3\) | \((8,6),(9,3)\) |
| \((8,1)\) | RHVR → ORRX | \(1,2\) | \((8,6),(9,2)\) |
| \((8,8)\) | XHVR → JRRX | \(1,5\) | \((3,8),(8,5)\) |
| \((9,5)\) | XJVR → JVRX | \(2,3\) | \((5,5),(9,3)\) |
| \((9,6)\) | JVRX → XJVR | \(2,5\) | \((3,9),(9,5)\) |

Therefore the reduced local flip graph has an isolated vertex and at least one other vertex. In particular the permitted local move set is insufficient. All claims can be checked from the tile alphabet itself; there is no unverified search result in the argument.

## Independent standard-library replay

The discovery search swept tile inputs from south and west with labeled paths, pruning any ordinary drip and any annihilation of a crossing between consecutive input labels (the latter always preserves reducedness because it swaps adjacent input indices and removes exactly one inversion). The replay below does not trust the discovery conditions, search, or flip list. It enumerates boundary-preserving local replacements from scratch, then traces every pipe separately from its input and checks all 15 alternative grids for repeated pairs. It completed with exit code 0.

```python
from itertools import combinations, product
from collections import defaultdict

GRID = (
 "OOOOOOORHH",
 "OOOOOOOVRH",
 "OOOORHHXXH",
 "OOOOVRHXXH",
 "OORHXXHXXH",
 "OOVRXJRXJR",
 "OOVVVRXXHX",
 "RHXXXXXXHX",
 "VRXXXJVVRX",
 "VVVVVRXXXX",
)
EDGES = {
    'O': frozenset(),
    'H': frozenset('WE'),
    'V': frozenset('SN'),
    'R': frozenset('SE'),
    'J': frozenset('WN'),
    'X': frozenset('NSWE'),
}
def valid(G):
    n=len(G)
    assert all(len(r)==n for r in G)
    E=lambda i,j,e:e in EDGES[G[i][j]]
    for i,j in product(range(n),repeat=2):
        assert E(i,j,'N') == (i>0 and E(i-1,j,'S'))
        assert E(i,j,'W') == (j>0 and E(i,j-1,'E'))
        if i==n-1: assert E(i,j,'S')
        if j==n-1: assert E(i,j,'E')
def trace(G):
    n=len(G); visits=defaultdict(list); sink=[]
    for p in range(n):
        i,j,k=n-1,p,'S'
        while 0<=i<n and 0<=j<n:
            tile=G[i][j]
            assert k in EDGES[tile]
            if tile=='X':
                visits[i+1,j+1].append(p+1)
                out='N' if k=='S' else 'E'
            else:
                out=next(iter(EDGES[tile]-{k}))
                assert out in 'NE'
            if out=='N': i,k=i-1,'S'
            else: j,k=j+1,'W'
        assert j==n and 0<=i<n
        sink.append(i+1)
    assert sorted(sink)==list(range(1,n+1))
    crossings=defaultdict(list)
    for pos,labels in sorted(visits.items()):
        assert len(labels)==2 and len(set(labels))==2
        crossings[tuple(sorted(labels))].append(pos)
    assert len(visits)==sum(r.count('X') for r in G)
    return sink,crossings

# No reliance on the flip list or the discovery program. Derive all equal-boundary replacements.
def local_signature(a,b,c,d):
    A,B,C,D=map(EDGES.__getitem__,(a,b,c,d))
    if ('E' in A)!=('W' in B) or ('S' in A)!=('N' in C):return None
    if ('S' in B)!=('N' in D) or ('E' in C)!=('W' in D):return None
    return tuple(e in seg for seg,e in [(A,'N'),(B,'N'),(B,'E'),(D,'E'),
                                         (D,'S'),(C,'S'),(C,'W'),(A,'W')])
groups=defaultdict(list)
for t in product(EDGES,repeat=4):
    k=local_signature(*t)
    if k is not None: groups[k].append(t)
assert sorted(map(len,groups.values())).count(2)==16
assert max(map(len,groups.values()))==2

valid(GRID)
w,crossings=trace(GRID)
assert all(len(x)==1 for x in crossings.values())
print('Original boundary permutation (exit row per source col):',w)
print('Original crossings',len(crossings),'inversions',
      sum(a>b for a,b in combinations(w,2)))
rows=[]
for i,j in product(range(len(GRID)-1),repeat=2):
    cur=(GRID[i][j],GRID[i][j+1],GRID[i+1][j],GRID[i+1][j+1])
    for alt in groups[local_signature(*cur)]:
        if alt==cur:continue
        G=list(map(list,GRID))
        for (x,y),tile in zip([(i,j),(i,j+1),(i+1,j),(i+1,j+1)],alt):
            G[x][y]=tile
        valid(G)
        neww,newcross=trace(G)
        bad=[(pair,places) for pair,places in newcross.items() if len(places)>1]
        assert bad, (i,j,cur,alt)
        rows.append((i+1,j+1))
        print((i+1,j+1),''.join(cur),'->',''.join(alt),neww,'bad',bad)
assert len(rows)==15
```

## Scope, related observations, and priority

- The exact target is Conjecture 4.2 in arXiv v1 (the companion README labels it 4.1). The preprint proved only that local flips **plus large droops and undroops** connect all reduced states. Its known \(n=8,9\) traps concerned height-monotone escape and are not this isolation certificate.
- The October 29, 2026 [PNAS article e2615757123](https://doi.org/10.1073/pnas.2615757123) is verified bibliographically and its [official indexed abstract](https://pubmed.ncbi.nlm.nih.gov/42956026/) still describes connectivity using macroscopic droops, not a resolution for local flips alone. The author [research page](https://lpetrov.cc/research/) reports the same. The publisher full text and PMC full text were not directly retrievable in the available search surface; do not infer from the abstract what any unpublished or unindexed supplement states. Exact-topic and exact-order/isolated searches found only the original conjecture, the \(n\le8\) check, and related results. This is a limited priority check.
- Separate exact search found no isolated vertices at \(n=9\), by pruning only indisputably legal moves and exhaustively tracing all remaining candidate tilings. That is not a proof of order-9 connectivity, because a component can contain more than one vertex; no assertion that order 10 is minimal for disconnection is made here.
- A sharper path property is false already at \(n=9\): the discovery search found four nonidentity vertices with legal flips, but only moves that create a crossing. Reversed breadth-first search independently verified the stronger property “reach identity without creating a crossing” at \(n\le8\), reaching all 5,903,710 known reduced states at \(n=8\). These observations are separate from the order-10 certificate.
