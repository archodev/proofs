# Kazazi's three-dimensional double-switch conjecture is false

**Exact claim addressed:** In the introduction of [Albi Kazazi, Reconfiguration of Hamiltonian Cycles in Rectangular Grid Graphs, arXiv:2601.06731v1](https://arxiv.org/html/2601.06731v1), the paragraph beginning “Scope and extensions” expressly conjectures that the 2D double-switch move should also reconfigure Hamiltonian cycles in 3D rectangular grid graphs. Both the original definition and its natural 3D extension use a unit square with two present parallel opposite sides and two absent sides, swapping those two pairs. A double switch executes two such operations, with the requirement that the final state is a single Hamiltonian cycle. The argument below applies whether or not one also restricts intermediate cycles, allows repeating the identical face, or imposes any other condition on permissible pairs: it rules out every sequence with an even total number of face switches.

**Do not conflate with a weaker neighboring conjecture.** Kazazi's publicly posted dissertation, [arXiv:2601.06749v1 §6.6, Conjecture 6.16](https://arxiv.org/html/2601.06749v1#S6.SS6), allows **both single and double switches**; our counterexample does not settle that weaker formulation, as its two cycles are in fact one single switch apart. Both arXiv records were first submitted January 11, 2026; the thesis itself is dated September 2025. The exact stronger statement remains in the latest accessible arXiv:2601.06731 text. Focused exact-ID/title, author, phrase, Left To Solve and related searches produced no explicit counterexample in prior literature; this is a limited priority screen.

## Obstruction

Assign an undirected edge parallel to the \(x\)-axis weight \(0\), parallel to \(y\) weight \(x\bmod 2\), and parallel to \(z\) weight \(x+y\bmod 2\), using the unchanged coordinates of the two endpoints. All weights are in \(\mathbb F_2\). For each face in the \(xy\), \(xz\), or \(yz\) plane, the two edges in the earlier coordinate direction have equal weight, and those in the later direction have weights differing by 1. Thus the sum on every face boundary is 1. A face switch changes the edge set by symmetric difference with the boundary, so it changes the total weight by 1; any double switch preserves the total.

## Exact witness on a \(2\times3\times3\) cuboid

A three-digit word denotes \((x,y,z)\), the last entry closes back to the first, and every listed sequence uses all 18 grid vertices:
\[
\begin{aligned}
C:\;&000,001,002,012,011,010,020,120,121,021,022,122,112,102,101,111,110,100;\\
D:\;&000,001,002,012,011,111,101,102,112,122,022,021,121,120,020,010,110,100.
\end{aligned}
\]
The first has weight 0; the second is obtained by switching the \(xz\)-square in plane \(y=1\) with corners \(010,110,111,011\), hence has weight 1. The two removed edges are \(010\!-\!011\) and \(110\!-\!111\); the two inserted edges are \(010\!-\!110\) and \(011\!-\!111\). Their opposite total weights prevent double-switch reconfiguration. This is not merely a disconnected local cycle enumeration and does not rely on a computational search for all move sequences.

The following independent integer-only checker prints 18 18 0 1:

```python
from itertools import product
C = "000 001 002 012 011 010 020 120 121 021 022 122 112 102 101 111 110 100"
D = "000 001 002 012 011 111 101 102 112 122 022 021 121 120 020 010 110 100"
V = set(product(range(2), range(3), range(3)))
def graph(s):
    P = [tuple(map(int, w)) for w in s.split()]
    assert len(P) == len(V) and set(P) == V
    E = set()
    total = 0
    for u,v in zip(P,P[1:]+P[:1]):
        assert sum(abs(x-y) for x,y in zip(u,v)) == 1
        j = next(i for i in range(3) if u[i] != v[i])
        total += sum(u[:j])
        E.add(tuple(sorted((u,v))))
    return E,total%2
E,p = graph(C)
F,q = graph(D)
assert (p,q) == (0,1)
assert E^F == {((0,1,0),(0,1,1)), ((1,1,0),(1,1,1)),
               ((0,1,0),(1,1,0)), ((0,1,1),(1,1,1))}
print(len(E),len(F),p,q)
```


## Strengthening: the obstruction occurs on every Hamiltonian cuboid with at least two side lengths at least 3

For any intended cuboid with at least two side lengths at least 3 and even volume, choose an even first length \(X\) with the other two \(Y,Z\ge3\). (If one side has length 2, choose it first. If all side lengths are odd, bipartiteness already excludes Hamiltonian cycles.) There are two Hamiltonian cycles on each such cuboid differing by the same single face switch as in the witness.

Use the following elementary splicing operation. On neighboring disjoint slabs, select an edge of each Hamiltonian cycle on the two facing planes, with the same other coordinates. Remove those two edges and add the cross-plane edges joining their corresponding endpoints. The two opened cycles become a single cycle on both slabs. Performing the identical splice on two alternative cycles that agree on the splice site preserves every edge difference elsewhere.

1. **Grow the first dimension by twos.** Start with the witness \(2\times3\times3\), and add translated \(2\times3\times3\) copies of \(C\), on the two layers with next two \(x\)-coordinates. On each facing \(x\)-plane use the \(z\)-edge with \(y=0\) and \(z=1,2\): \(C,D\) both have this edge at \(x=1\), and the added \(C\)-copy has it on both \(x\)-sides. After each splice its far-side copy is unused, for the next splice.
2. **Grow \(y\) by ones.** Each new plane is a planar \(X\times3\) even-width vertex grid and admits a Hamiltonian cycle. At \(x=0\) it has both \(z\)-edges \(0\!-\!1\) and \(1\!-\!2\), as these edges meet grid corners. The first splice uses the old common edge \(021\!-\!022\) on \(y=2\) and its matching edge in the new plane. Alternate the two corner edges thereafter, so the next splice site in the newest layer has not been removed.
3. **Grow \(z\) by ones.** The common edge \(002\!-\!012\) is still present on the old \(z=2\) side. In each new \(X\times Y\) plane, alternate the two edges incident to corner \((x,y)=(0,0)\), starting with this edge's \(y\)-direction. Both edges are forced in any planar Hamiltonian cycle on the layer.

For completeness, these even-width planar layers have a Hamiltonian cycle by snaking along columns on all rows except the bottom row, and returning along the bottom row. All sites above are outside the original switched face; hence the new cycles still differ by exactly its four edges and have opposite weights.

The remaining thin cuboids \(2\times2\times q\) have **constant weight on all Hamiltonian cycles**, distinguishing this obstruction's exact range. Their graph lies entirely on the quadrangulated boundary sphere of the \(1\times1\times(q-1)\) geometric box. A Hamiltonian cycle bounds a disk of these elementary faces. All \(N=4q\) vertices are on its boundary; if there are \(e_i\) interior edges and \(f\) faces, Euler and face-edge counting give \(f=e_i+1\) and \(4f=N+2e_i\), hence \(f=N/2-1=2q-1\). The sum of face weights equals the cycle weight modulo two, so it is always odd. This is not a general double-switch connectivity theorem for thin cuboids.
