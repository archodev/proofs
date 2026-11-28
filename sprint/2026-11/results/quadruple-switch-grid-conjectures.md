# Three further explicit Kazazi dissertation conjectures on face switches

Primary source: [Albi Kazazi, *Reconfiguration of Hamiltonian Cycles and Paths in Rectangular Grid Graphs*, arXiv:2601.06749v1](https://arxiv.org/html/2601.06749v1), §6.5 Conjectures 6.12 and 6.13, §6.6 Conjecture 6.15. The separately printed 3D double-switch-only claim in arXiv:2601.06731 is addressed in another note; the dissertation's weaker 3D mixed single/double Conjecture 6.16 is not addressed here. Exact numbered conjecture, author/ID and Left To Solve/AI Proof Watch searches found no explicit public settlement of these three scopes, which are not the already-known frozen **double**-switch examples in §6.5. The broad algebraic mechanism is the standard invariance of mod-2 homology under adding face boundaries, but the exact witnesses below are independently supplied. No posting or outreach.

A switch changes the edge indicator by the mod-2 boundary of one unit face: exactly two opposite edges are removed and the other two inserted.

## Conjecture 6.12: polyominos, Hamiltonian cycles, quadruple moves: false

The thesis's §§1.1 and 6.5 define a polyomino graph as the box-induced edge union of edge-connected unit boxes, and explicitly distinguish polyominos from **simply connected** polyominos. The conjecture says polyomino, not simply connected. Take the \(5\times4\) rectangular grid with vertices \(0\le x\le4,0\le y\le3\), and omit the vertical edge \((2,1)-(2,2)\). This graph is the box-induced union of the \(4\times3\) rectangle of units except the two units at lower-left corners \((1,1)\) and \((2,1)\): their shared side is precisely the omitted edge, and every other side belongs to at least one present box. The resulting ten unit boxes are edge-connected (they are the outer ring). It is a valid polyomino, with one two-square hole.

Assign weight 1 to the vertical edges \((x,1)-(x,2)\) with \(x=3,4\), and 0 elsewhere. Every present unit square has either 0 or 2 weighted edges; the two squares whose individual boundary would obstruct this reasoning are absent. Thus mod-2 total weight is preserved by **every** switch. Here are two Hamiltonian cycles as cyclic strings of coordinate pairs:
\[
\begin{array}{l}
00,01,02,03,13,12,11,21,31,32,22,23,33,43,42,41,40,30,20,10,\\
00,01,02,03,13,12,22,23,33,43,42,32,31,41,40,30,20,21,11,10.
\end{array}
\]
The former uses both weighted edges, the latter only the one at \(x=3\). They are therefore not reconfigurable even by any sequence of face switches, in particular not under quadruple moves. This does not settle the restriction to simply connected polyominos.

## Conjecture 6.13: cylinder/torus, Hamiltonian cycles, quadruple moves: false on both surfaces

Use \(C_6\square P_6\) for the cylinder, and \(C_6\square C_6\) for the torus, with coordinates \(0,\ldots,5\) in both directions. For the torus the two coordinates are cyclic; for the cylinder only \(x\) is cyclic. A square face has either zero or two seam-crossing edges \((0,y)-(5,y)\). Consequently seam-crossing parity is preserved by every switch.

A Hamiltonian cycle of seam parity 0 lies in the planar subgrid: start at \((0,0)\), snake along columns 1 through 5 across the six rows (rightwards in rows with even \(y\), leftwards in odd ones), and return up column 0 from \((0,5)\) to \((0,0)\). For parity 1, start at \((0,0)\), go up column 0, down column 1, up column 2, and so on, joining successive columns at the corresponding top or bottom row. After column 5 ends at \((5,0)\), close across the seam, the only seam edge used. These same cycles work in both the cylinder and the torus. The direction lengths six also exclude any ambiguity about a noncontractible length-four circuit masquerading as a unit face.

## Conjecture 6.15: disjoint cycle covers, double/quadruple moves: both clauses false

Here disjoint cycle cover means an individual spanning 2-factor, by the source's explicit definition in §6.4 (not two covers pairwise edge-disjoint). In the ordinary \(4\times4\) grid partition the vertices into four disjoint 2-by-2 blocks and let one cover use their four perimeter 4-cycles. Apply the elementary square switch between the two horizontally neighboring blocks of the first block row: replace their facing vertical sides by two horizontal edges. This merges those two 4-cycles to one 8-cycle while leaving the other two 4-cycles untouched. It gives a second cover on the same grid. Both covers thus have multiple cycles even if a nonstandard convention insists on that.

Assign vertical edges weight \(x\bmod2\) and horizontal edges weight zero. Every unit square boundary has mod-2 total 1. Each individual switch flips the mod-2 total of a cover, so every double or quadruple switch leaves it unchanged. Our two covers differ by one switch and have opposite weights. This simultaneously refutes the rectangular/double part and the general polyomino/quadruple part, because the rectangle is itself a simply connected polyomino.

## Tiny exact replay for the listed Hamiltonian cycles

```python
from itertools import product

def verts(S):
    return [tuple(map(int,v)) for v in S.split()]

def verify(P, m, n, circx=False, circy=False, banned=set()):
    assert len(P) == m*n and set(P) == set(product(range(m),range(n)))
    E = {tuple(sorted((u,v))) for u,v in zip(P,P[1:]+P[:1])}
    assert len(E) == m*n and not (E & banned)
    for (x,y),(u,v) in E:
        dx,dy = abs(x-u),abs(y-v)
        assert (dx+dy == 1 or (circx and dy == 0 and dx == m-1)
                           or (circy and dx == 0 and dy == n-1))
    return E

A = verts("00 01 02 03 13 12 11 21 31 32 22 23 33 43 42 41 40 30 20 10")
B = verts("00 01 02 03 13 12 22 23 33 43 42 32 31 41 40 30 20 21 11 10")
banned = {((2,1),(2,2))}
p = lambda E:sum(x == u and x >= 3 and {y,v} == {1,2} for (x,y),(u,v) in E)%2
assert [p(verify(P,5,4,banned=banned)) for P in [A,B]] == [0,1]

m = n = 6
A = [(0,0)] + [(x,y) for y in range(n) for x in
               (range(1,m) if y%2==0 else range(m-1,0,-1))] + [(0,y) for y in range(n-1,0,-1)]
B = [(x,y) for x in range(m) for y in (range(n) if x%2==0 else range(n-1,-1,-1))]
p = lambda E:sum(x == 0 and u == m-1 for (x,y),(u,v) in E)%2
for circy in [False,True]:
    assert [p(verify(P,m,n,circx=True,circy=circy)) for P in [A,B]] == [0,1]
print("Verified both hole parities, and both seam parities on cylinder and torus.")
```
