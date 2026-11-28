# Minimum seven equal-perimeter, different-area rectangular tiles

**Source:** [Original problem](https://mathoverflow.net/questions/376870/a-variant-of-the-mondrian-problem).

2026-11-28. **Seven is the sharp nontrivial minimum, even with arbitrary real side lengths and outer aspect ratio.** This resolves the lower clause of [Nandakumar, MathOverflow 376870 (2020)](https://mathoverflow.net/questions/376870/a-variant-of-the-mondrian-problem), and the lower conjecture in [arXiv:1307.3472 §3.1, pp. 4–5](https://arxiv.org/pdf/1307.3472#page=5). Here “nontrivial” means at least two nondegenerate tiles. The known seven-piece upper bound is exactly Nandakumar’s example. The corresponding square-only result in [jvvk, MathOverflow 515772 (2026)](https://mathoverflow.net/questions/300255/dividing-a-square-into-unique-rectangles-with-the-same-perimeter/515772) concerns a different, restricted problem (minimum nine for a square). Michael Brand's [2012 linked argument](https://brand.site.co.il/riddles/201203a.html) establishes the same small nondecomposable floorplan types for the **dual** objective, equal *area* and distinct *perimeters*, not the present equal-perimeter problem. Proper credit: the coordinate-level counting reduction below adapts Brand’s argument; the equal-perimeter obstruction follows separately from the pinwheel equations. The exact-priority search (the two Nandakumar question threads, paper and square answer, and targeted exact searches) did not find the present lower-bound proof as an explicit previous result. It is an elementary consequence of Brand’s structural classification, not a new floorplan classification.

## Hand proof

**1. Minimality and grid reduction.** In a finite tiling by rectangles, all tiles align with the outside rectangle. To see this, join points in the interiors of any two tiles by a generic path in the outer interior, crossing boundaries away from tile vertices and transversally. Each crossing gives a common side segment of positive length, so their pairs of edge directions agree. This propagates to all tiles; an outside side has a positive-length tile side on it.

Suppose a solution with two to six tiles exists and take the least possible tile count \(n\ge2\) among all real rectangles. A two-tile dissection splits along a full line, and equal perimeter then forces congruence. Hence \(n>2\). No proper subcollection of two or more tiles can have a rectangular union, since it would be a smaller nontrivial solution. Every outside side meets at least two tiles in positive-length sides, or the one tile along it can be removed and leaves a rectangle tiled by the other \(n-1\) tiles.

Let \(E_y\) count distinct internal horizontal coordinate levels of tile edges. At every occurring level at least one tile ends below and one starts above. In fact the union of horizontal edge intervals of below-ending tiles agrees with that of above-starting tiles: away from vertical tile-edge coordinates, only tiles spanning both sides of the level are unchanged across it. If there were only two edges at that level, the two intervals must agree, yielding a forbidden two-tile rectangular union. Thus \(2n\ge4+3E_y\), counting all horizontal tile sides. The same holds for internal vertical levels \(E_x\).

When \(n=3\) the bound gives no internal levels, impossible. For \(n\ge4\) no single tile can span the full width or height: its complement consists of at most two rectangular bands, one with at least two of the \(n-1\ge3\) remaining tiles. An axis with no internal levels would force spanning tiles; with just one, all tiles must lie on one side or the other of the unique level, so one band is a proper rectangular union of at least two. Thus \(E_x,E_y\ge2\). This excludes \(n=4\), and for \(n=5\) or \(6\) the inequality forces \(E_x=E_y=2\). The resulting three-by-three grid has possibly unequal row heights and column widths, which is immaterial to the geometry of which tile unions are rectangles.

**2. Classify the remaining nine-cell grids.** Since no tile spans a full dimension, the allowed atomic shapes are single cells (monomers), adjacent pairs (dominoes), and \(2\times2\) blocks. Label the cells
\[
\begin{matrix}
 A&B&C\\D&E&F\\G&H&I.
\end{matrix}
\]
Adjacent monomers are forbidden because their union is rectangular.

* Six tiles are either one \(2\times2\) block and five monomers, or three dominoes and three monomers. The former leaves adjacent monomers. In the latter, suppose an edge midpoint such as \(B\) is a monomer. Then \(A\) and \(C\) must pair with \(D\) and \(F\), respectively, and \(E\) must pair with \(H\); the \(B\) monomer plus \(EH\) domino is a rectangular union. If no edge midpoint is a monomer, the three monomers are chosen from the four corners and \(E\). When three corners are chosen, two lie on one side, say \(A,C\); \(BE\) is forced, then \(DG\) is forced, and \(A\) plus \(DG\) is a rectangular union. If \(E\) and two adjacent corners are chosen, the midpoint between those corners has no available partner. If \(E\) and opposite corners \(A,I\) are chosen, both \(B\) and \(F\) would need to pair with \(C\). These cases rule out six.
* Five tiles are either one \(2\times2\) block, one domino and three monomers, or four dominoes and one monomer. In the former, the five uncovered cells form a five-vertex path in cell adjacency. Removing any adjacent pair leaves two adjacent monomers, impossible. In the latter, the checkerboard colors force the unique monomer onto the majority color, hence a corner or the center. If a corner \(A\) is the monomer, \(B\) has partners \(C,E\) and \(D\) has partners \(G,E\). At least one pairs away from \(E\); the resulting domino plus \(A\) makes a rectangular union. Thus \(E\) is the monomer. The remaining eight cells make a cycle, whose two perfect matchings are the mirror-image five-tile pinwheels.

**3. Equal-perimeter pinwheels have repeated areas.** Use internal vertical coordinates \(a<b\), horizontal \(p<q\), and outer width \(W\), height \(H\), with lower-left corner \((0,0)\). For one chirality the four corner half-perimeters, in cyclic order, are
\[
b+p,\qquad (W-b)+q,\qquad (W-a)+(H-q),\qquad a+(H-p).
\]
Equality of the first and third implies \(a+b-W+p+q-H=0\); equality of the second and fourth implies \(W-a-b+p+q-H=0\). Thus \(a+b=W\) and \(p+q=H\). Opposite corner tiles are congruent, a contradiction. This does not require the center’s perimeter condition. The other chirality is a reflection.

**4. Sharpness with integer sides.** Nandakumar's given \(24\times18\) example, doubled, admits the following opposite-corner coordinate encoding (all tiles of perimeter \(78\)):
\[
 (0,0;31,8),\ (31,0;43,27),\ (43,0;48,34),\
 (0,8;11,36),\ (11,8;31,27),\ (11,27;43,34),\ (11,34;48,36).
\]
The successive horizontal bands split at \(x=(31,43)\), \(x=(11,31,43)\), \(x=(11,43)\), and \(x=11\); the areas are \(248,324,170,308,380,224,74\). Exactly seven integer pieces therefore attain the real lower bound.

## Independent atomic-grid replay

The proof above requires no computation. The following exact checker enumerates all partitions of the nine cells (not just guessed pinwheels), then rejects every proper rectangular union of two or more tiles. An integer mask membership test is valid independently of atomic widths/heights, since a union is rectangular iff it occupies a contiguous product of cell intervals.


```python
from collections import Counter
from itertools import combinations
R = [((x,y,u,v), sum(1 << (3*j+i) for i in range(x,u) for j in range(y,v)))
     for x in range(3) for u in range(x+1,4)
     for y in range(3) for v in range(y+1,4)]
FULL=511; masks={m for _,m in R}
def partitions(rem=FULL):
 if rem==0:
  yield ()
  return
 first=rem&-rem
 for z,m in R:
  if m&first and m&rem==m:
   for P in partitions(rem^m): yield ((z,m),)+P
def decomposable(P):
 for k in range(2,len(P)):
  for I in combinations(P,k):
   if sum(m for z,m in I) in masks:return True
 return False
total=Counter(); indecomp=Counter()
for P in partitions():
 n=len(P)
 if 2<=n<=6:
  total[n]+=1
  if not decomposable(P):
   indecomp[n]+=1
   if n>=3: print(n,[z for z,m in P])
print(dict(sorted(total.items())),dict(sorted(indecomp.items())))
assert indecomp[5]==2 and indecomp[6]==0

```
