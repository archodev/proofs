# At least ten equal-perimeter rectangles with different areas

**Source:** [Original problem](https://mathoverflow.net/questions/452591/which-rectangles-can-be-cut-into-finitely-many-rectangles-all-with-same-perimete).

2026-11-28. **Complete constructive answer to the exact ≥10 clause, even over the integers.** An integer (195\times120) rectangle admits 14 tiles of perimeter 204 and pairwise distinct areas. Other instances have 15 and 22 tiles. These are one result bundle; the aspect-ratio characterization and arbitrary counts are separate stronger questions.

Primary exact statements: [MathOverflow 452591 (2023)](https://mathoverflow.net/questions/452591/which-rectangles-can-be-cut-into-finitely-many-rectangles-all-with-same-perimete) explicitly asks about ten or more and then a broader characterization. [MathOverflow 376870 (2020)](https://mathoverflow.net/questions/376870/a-variant-of-the-mondrian-problem) explicitly asks about more than nine integer tiles. Neither thread showed an answer in the priority screen. [Nandakumar arXiv:1307.3472 §3.1](https://arxiv.org/pdf/1307.3472#page=5) lists the example with 7 tiles, mentions 8 and 9 and says no known construction with more than ten; that wording does not certify a known ten-tile construction. [jvvk's 2026 MathOverflow answer 515772](https://mathoverflow.net/questions/300255/dividing-a-square-into-unique-rectangles-with-the-same-perimeter/515772) gives five nine-tile squares, so that square-existence question is not new. Exact public searches for ≥10 and the coordinates/outer size below did not reveal a prior comparable construction. This is a scoped search, not an absolute priority guarantee.

## Flexible seven-tile template and gluing

Fix tile half-perimeter (s) and outer height (H). Set
[
a=(25s-9H)/21, p=s-a, c=s-H+p, q=s-a+c+p, b=s+a-q, W=(16s-8H)/7, r=s-W+b.
]
The seven closed rectangles, represented as pairs of opposite corners, are
[
(0,0;a,p), (a,0;b,q), (b,0;W,r), (0,p;c,H), (c,p;a,q), (c,q;b,r), (c,r;W,H).
]
For (5s/6<H<11s/9), all dimensions are positive: the seven widths, with common denominator 21, are (25s-9H,12s-6H,11s-9H,17s-12H,8s+3H,20s-3H,31s-12H); each is below (21s). The stated template has (0<c<a<b<W) and (0<p<q<r<H); checking the four successive horizontal bands proves it partitions the rectangle. Each height is (s) minus its width. Two such tile areas coincide precisely if their widths are equal or complementary about (s). There are finitely many individual exceptional values of (H/s), since the relevant affine width functions have no identical/complementary pairs. At (s=39,H=36), the seven dimensions are those in Nandakumar's example after doubling.

Let (f(H)=(16s-8H)/7). A transposed seven-template of outer height (H) has width (f^{-1}(H)=(16s-7H)/8), so one can glue the direct and transposed templates horizontally when (8/9 < H/s < 11/9) except finitely many coincidences. The seven affine width slopes are integer multiples of (1/7), nonzero with absolute values in ({1,2,3,4}/7); after transposition and parameter change the absolute slopes are in ({1,2,3,4}/8), disjoint. Thus a cross-pair cannot be identically equal or complementary. This alone gives infinitely many aspect ratios for the 14-tile construction; the strip width (f(H)+f^{-1}(H)) divided by (H) ranges over ((131/88,157/56)) after the finite exclusions. At (s=102,H=120), compute the direct template width 96 and the transposed one width 99, for the compact witness 195×120.

Two extensions give stronger finite examples. If (H<s), append one spanning ((s-H)\times H) tile to obtain 15; its width slope has absolute value 1 and therefore gives no identically repeated pair. Alternatively, starting from a seven-template of height (h<s), append a spanning ((s-h)\times h) tile to obtain an 8-template of width ((23s-15h)/7). Transpose this and glue it to the 14-template when they have common height (H), using (h=(23s-7H)/15); e.g. (s=363,H=432). The latter gluing yields 22. The Python verification below includes all coordinates and checks the strict interior nonoverlap, exact perimeter, distinct areas and exact rectangular total. A finite union of closed rectangles inside a closed rectangle that has full area covers it because any missing point would give a relative neighborhood of positive area.

```python
from itertools import combinations
def verify(W,H,S,T):
 def overlap(A,B):
  x,y,u,v=A; xx,yy,uu,vv=B
  return min(u,uu)>max(x,xx) and min(v,vv)>max(y,yy)
 assert all(0<=x<u<=W and 0<=y<v<=H and u-x+v-y==S for x,y,u,v in T)
 assert not any(overlap(A,B) for A,B in combinations(T,2))
 areas = [(u-x)*(v-y) for x,y,u,v in T]
 assert len(areas)==len(set(areas)) and sum(areas)==W*H
 print(len(T),W,H,2*S,sum(areas),sorted(areas))
verify(195,120,102,[(0,0,70,32),(70,0,94,78),(94,0,96,100),(0,32,14,120),(14,32,70,78),(14,78,94,100),(14,100,96,120),(96,0,119,79),(96,79,168,109),(96,109,187,120),(119,0,195,26),(119,26,168,79),(168,26,187,109),(187,26,195,120)])
verify(288,120,123,[(0,0,95,28),(95,0,131,87),(131,0,144,110),(0,28,31,120),(31,28,95,87),(31,87,131,110),(31,110,144,120),(144,0,181,86),(144,86,237,116),(144,116,263,120),(181,0,285,19),(181,19,237,86),(237,19,263,116),(263,19,285,120),(285,0,288,120)])
verify(1039,432,363,[(0,0,247,116),(247,0,331,279),(331,0,336,358),(0,116,47,432),(47,116,247,279),(47,279,331,358),(47,358,336,432),(336,0,416,283),(336,283,591,391),(336,391,658,432),(416,0,684,95),(416,95,591,283),(591,95,658,391),(658,95,684,432),(684,0,767,280),(684,280,941,386),(684,386,1009,424),(767,0,1039,91),(767,91,941,280),(941,91,1009,386),(1009,91,1039,424),(684,424,1039,432)])

```


## Broader questions, still open here

The underlying vertical-wall network is useful. Collapse each maximal vertical cut into one vertex, and orient each rectangular tile as an edge from its left wall to its right wall. Its width is the potential drop, and its height equals the affine branch current the common half-perimeter minus the width. At each interior wall the heights on either side add to the same wall length, so Kirchhoff holds. Consequently a fixed vertical-wall graph with fixed half-perimeter and outer width has a unique horizontal-coordinate solution: equal differences of two solutions satisfy the ordinary positive-conductance Dirichlet problem on the connected graph. The geometry must still be checked for a valid realization; this is not a completed aspect-ratio classification.

For an unbounded-size attempt, start with many squares of side (16s/15), each admitting both the direct and the transposed seven-template. Use a (3 × m) macro-grid and alternate its internal vertical-wall continuation: at layer (i), merge the top two segments for odd (i), the bottom two for even (i), leaving isolated segment (v_i) and merged wall (u_i). Interior layer edges are (u_i u_{i+1},u_i v_{i+1},v_i u_{i+1}). Their local width–height slopes have conductance (7/8) for direct and (8/7) for transposed. If all interior edges use the direct type, the harmonic perturbation for (u_i) has characteristic ((r-1)^2(r^2+4r+1)), but this assignment fails: at each isolated degree-two wall, a pair of identical conductance gives identical widths in adjacent modules. To remove those forced duplicates, one of the two edges at every isolated wall must use the other orientation, and each pair of parallel terminal modules must likewise use opposite orientations. The resulting periodic ladder may still admit a proof, but no solution of all duplicate constraints is claimed. No unbounded or all-aspect theorem follows from the finite 14/15/22 constructions.
