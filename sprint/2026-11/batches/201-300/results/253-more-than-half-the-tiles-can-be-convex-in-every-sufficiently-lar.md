# More than half the tiles can be convex in every sufficiently large triangular p-gon dissection

**Source:** [Original problem](https://mathoverflow.net/questions/382525/to-cut-a-triangle-into-n-p-sided-polygonal-regions/382727).

## Primary source and exact scopes

[Nandakumar, MathOverflow 382525](https://mathoverflow.net/questions/382525/to-cut-a-triangle-into-n-p-sided-polygonal-regions/382727) asks for the maximum number of convex pieces when cutting a given triangle into n genuine p-gons (p>4), and expressly asks whether its claimed floor(n/2) construction can be improved. Gerry Myerson's answer covers p≤6 and leaves p>6. We allow T-junctions and non-edge-to-edge tilings; count true corners only, with no artificial straight-angle labels. All pieces are simple positive-area polygonal disks. No congruence or equal-area claim is made. Invertible affine transformations preserve all our combinatorial, convexity and proper-corner conditions, so the maximum is the same for all nondegenerate triangles.

**Complete expressly posed improvement:** for every fixed p≥7 and every sufficiently large n, strictly more than floor(n/2) convex pieces can be obtained. More precisely the explicit strip gives (p−3)/(2p−7) times n minus a bounded p-dependent error. **Sharp asymptotic coefficient for every p≥7:** if C_p(n) is the maximum, then C_p(n)=p n/[2(p−3)]+O_p(√n), for all sufficiently large n. This does not give an exact finite-n maximum. Targeted searches found Myerson's p≤6 constructions, the separate MO483896 all-convex variable-side counting, and known all-convex impossibilities, but no exact prior of these mixed p≥7 statements; no absolute priority claim.

## 1. General Euler upper bound, including T-junctions

Use the planar graph of all piece boundaries, subdividing at true corners or junctions, and removing redundant non-bending interior degree-two labels. Every internal face is one tile. Write e for internal edges, b for boundary vertices other than the three host corners, v for interior vertices of degree at least three, w for interior degree-two bends, and f for the number of flat tile incidences at junctions that are not true corners. Euler gives e=n+v+w−1. Counting face corners gives pn=3+b+2e−f: at a non-corner boundary vertex with an incident internal edge every angle is strictly below π, and at an internal bend both tile corners are genuine. Each b has at least one internal incidence and each interior junction has degree at least three, so b+3v+2w≤2e and b+v≤2n−2. Therefore

pn≤2n+1+b+2v+2w≤6n−3−b+2w.

Each interior degree-two bend uses one reflex tile corner, since the two sectors sum to 2π, neither is a straight angle, and at most one can be reflex. A simple p-gon has at least three convex corners (its convex hull has at least three true extreme vertices), so if r is the number of nonconvex tiles, w≤r(p−3). Consequently
C_p(n)≤n−ceil(((p−6)n+3)/(2(p−3))).
Indeed the nonnegative b and any flat incidences only strengthen the underlying inequality.

## 2. Explicit strip improving one half for all p≥7

A useful local operation: replace a shared straight edge of two strictly convex base tiles by a very shallow polygonal arc with j internal bends, bowing into the tile we intend to be nonconvex. Give the other tile the extra convex cap. Choose its inner vertices on a shallow parabola, with negative or positive orientation as appropriate for convexity of the expanded tile. Interior turns are strictly convex on the expanded side and strictly reflex on the reduced side. For finitely many interfaces choose bows sufficiently shallow so their interiors do not cross and existing strict convex corners stay strict; near shared endpoints the arcs lie in disjoint sufficiently small angular sectors unless same edge, already counted once. Thus it makes both neighboring tiles gain exactly j genuine vertices.

Use noncrossing chords joining the two sides issuing from an apex of the host triangle. Prescribe nondecreasing (independently) endpoint distances along both sides. The band between two successive chords is a strictly convex quadrilateral if both endpoints advance, and a triangle if exactly one advances. The first region at the apex is a triangle; the final chord is the third host side. A requested word of bands can be implemented by monotonically allocating positive steps separately along the two sides and rescaling each side's sum to its whole length. In consecutive triangles alternate the advancing side; in any quadrilateral advance both. Start with two triangular cells at the apex and put p−3 bends on their shared edge, producing one convex and one nonconvex p-gon. Such a neutral pair of triangular bands can also be inserted later using alternating side advancements and leaving its two external interfaces straight.

The improving module has p−3 convex-target quadrilateral bands G₀,…,G_(p−4) alternating with p−4 nonconvex-target triangular bands B₁,…,B_(p−4). On B_i's left interface put p−3−i bends towards B_i, and on its right interface put i bends towards B_i. Both quantities are positive. Each B gets p−3 reflex corners and three original strict convex corners; each G receives p−4 genuine convex bends and retains its four corners. Outside the module leave interfaces unchanged. Therefore for n=2+2a+(2p−7)k, a,k≥0, we obtain (n+k)/2 convex p-gons. For every large n choose k maximal subject to k≤(n−2)/(2p−7) and the parity k≡n−2 mod 2, then a=(n−2−(2p−7)k)/2. This proves the asserted coefficient and guarantees strict improvement for every sufficiently large n. The basic two-piece operation can also fill any triangular boundary gap used below.

## 3. Sharp coefficient by finite periodic combinatorial certificates

Work in the combinatorial plane dual of a periodic triangulation: dual cells (“good base cells”) have degree d_v, where v is the corresponding triangulation vertex; every junction is trivalent. Mark selected primal triangular faces. At the corresponding dual trivalent junction, truncate its vertex by a small straight corner-cut in each of its three adjacent faces, thereby creating one new triangular base cell, the future bad piece. Each neighboring good adds one side. If each marked face supplies three positive integer weights w_v (in order along its three vertices) with sum p and each primal vertex v receives total p−d_v, now add w_v−1 shallow bends to the corresponding interface of the new triangular bad tile, bowing **into** the bad triangle. The good p-count is d_v+sum w_v=p, and the bad p-count is 3+sum(w_v−1)=p. The bad triangle has p−3 reflex corners, so is nonconvex; each good stays convex. Adjacent marked faces cause no problem: their trivalent dual vertices are distinct, and all sufficiently small corner cut neighborhoods are disjoint before bowing. Weights of 1 mean no bend on that side.

In a period with G primal vertices and B marked faces, the ambient mean primal degree is six; summing the equations gives pB=(p−6)G, and hence convex fraction G/(G+B)=p/[2(p−3)].

### Periodic certificates for p≥9

Use the triangular lattice with up-face vertices (i,j),(i+1,j),(i,j+1). Set s=i+2j modulo p; these vertices have indices s,s+1,s+2. All degrees are six; write D=p−6. Mark exactly faces with a_s=floor((s+1)D/p)−floor(sD/p)=1. The carry-balanced word of length p has D ones. Every vertex at index j has the three candidate incident up-faces at indices j,j−1,j−2, once each. Thus seek one cyclic table: each selected i sends p units to i,i+1,i+2, at least one to each; every destination gets D.

For p≥18 this follows from capacitated Hall, after reserving one per incidence. Let S be a subset of selected indices; let N(S) be the union of their three-destination windows. The residual Hall condition is p|S|+E(marked outside S,N(S))≤D|N(S)|. The equation holds for full destination coverage, since total weights from all marked indices are pD and each excluded selected source sends 3 reserved incidence units at most p: for N whole, LHS=p|S|+3(D−|S|)≤pD. Otherwise decompose the destination union into its cyclic interval components, and check each. A component N comes from selected starts spanning an interval of L indices, with length |N|=L+2. Replacing S locally by all marked starts in that span cannot hurt the inequality when proving it (it increases LHS by p−3 each). Outside that span only the two starts just before and two just after can touch N, with at most six incidences total. The balanced word has at most DL/p+1 marked starts in any such span. Therefore LHS≤DL+p+6≤D(L+2) for p≥18. All residual demands are nonnegative since D≥12; integral flow gives integral weights. This argument treats each component separately even when a single outside source touches two components, since incidences are the additive quantities counted on the left.

For the remaining periods the following lists specify selected indices, in order, and their triples of weights to i,i+1,i+2 modulo p. Verification is by simply summing each destination column:
- 9: 2,5,8; (3,3,3) throughout.
- 10: 2,4,7,9; (4,4,2),(2,4,4),(4,4,2),(2,4,4).
- 11: 2,4,6,8,10; (5,5,1),(4,5,2),(3,5,3),(2,5,4),(1,5,5).
- 12: 1,3,5,7,9,11; (5,6,1) throughout.
- 13: 1,3,5,7,9,11,12; (1,7,5),(2,7,4),(3,7,3),(4,7,2),(5,7,1),(6,6,1),(1,6,6).
- 14: 1,3,5,6,8,10,12,13; (3,8,3),(5,8,1),(7,6,1),(2,7,5), repeated twice.
- 15: 1,3,4,6,8,9,11,13,14; (5,9,1),(8,6,1),(3,8,4), repeated three times.
- 16: 1,3,4,6,7,9,11,12,14,15; (5,10,1),(9,6,1),(4,9,3),(7,8,1),(2,9,5), repeated twice.
- 17: 1,3,4,6,7,9,10,12,13,15,16; (5,11,1),(10,6,1),(5,10,2),(9,7,1),(4,10,3),(8,8,1),(3,10,4),(7,9,1),(2,10,5),(6,10,1),(1,10,6).

### Periodic certificate for p=8

Triangulate the square lattice with diagonals periodic modulo four in each coordinate. For each CCW square a=(i,j), b=(i+1,j), c=(i+1,j+1), d=(i,j+1), choose a–c if bit 1, b–d if 0. Its four possible faces, indexed 0,1,2,3, are (a,b,c),(a,c,d),(a,b,d),(b,c,d); use first two when bit 1 and last two when bit 0. List diagonal bits by j=0,1,2,3 in rows, i increasing: 0111 / 1110 / 1101 / 1011. Index each face by 4(i+4j)+its local index. Mark 9,21,33,61, each with weights (3,3,2) in the given vertex order. Each site degree is 4 plus the number of its incident square diagonals. The verification (desired total 8−degree) is just 16 integer additions, replayable as follows:

```python
bits = "0111111011011011"
V = lambda i,j:(i%4,j%4)
deg = {V(i,j):4 for i in range(4) for j in range(4)}
wt = {v:0 for v in deg}
for j in range(4):
 for i in range(4):
  s=i+4*j
  a,b,c,d=V(i,j),V(i+1,j),V(i+1,j+1),V(i,j+1)
  e=(a,c) if bits[s]=="1" else (b,d)
  for v in e:deg[v]+=1
  faces=((a,b,c),(a,c,d),(a,b,d),(b,c,d))
  for k,face in enumerate(faces):
   if 4*s+k in (9,21,33,61):
    assert (k<2)==(bits[s]=="1")
    for v,w in zip(face,(3,3,2)):wt[v]+=w
assert all(deg[v]+wt[v]==8 for v in deg)
```

### From each periodic pattern to any sufficiently large prescribed n

Take a large square patch of R×R periods of the triangulation, with a buffer of bounded combinatorial thickness so all but O_p(R) triangles/vertices are surrounded by their full prescribed neighborhoods. For the displayed triangular or square lattices this is just a rectangular patch of lattice sites with a simple polygonal outer circuit of O_p(R) vertices. Add one cap vertex outside, joined to the outer circuit, to obtain a finite simple sphere triangulation. The plane dual is 3-connected (a simple spherical triangulation's graph is polyhedral, and its dual is polyhedral) and its faces correspond to sites, with the cap face designated external. By [Tutte's convex drawing theorem](https://www.cs.jhu.edu/~misha/Fall07/Papers/Tutte63.pdf), draw the dual inside an arbitrary strictly convex polygon for that outer circuit. In particular choose a small such polygon inside the target triangle, and all its interior faces are strictly convex with the intended true corner counts.

Perform the marked-junction truncations and bends wherever their full original neighborhoods are present. Keep only the resulting good or bad tiles at sites with untouched original prescribed neighborhoods. A bounded number of lattice strips near the edge, with O_p(R) vertices/faces, account for all omitted or changed tiles. Boundary edges of the kept union therefore number O_p(R); the external dual polygon has O_p(R) sides as well. The remaining domain within the target triangle is polygonal with O_p(R) boundary complexity. Triangulate this domain (including its holes if any) with O_p(R) triangles, and give each such triangle a two-piece p-gon dissection from Section 2. It is enough that those pieces fit exactly; no alignment of the added boundary points with neighboring tiles is needed (these are allowed T-junctions). Starting with the target triangle large, or after scaling, makes no difference to the argument. Some filler triangles exist because the whole dual drawing is strictly inside the original host.

Thus the obtained tile count is n_R=A_p R²+O_p(R) with A_p>0, and among them C_p = (p/[2(p−3)]) n_R+O_p(R), since only O_p(R) are boundary repairs. To hit any sufficiently large target n choose R=floor(√(n/A_p)) minus a fixed sufficiently large p-dependent integer, ensuring n_R≤n−N₀(p) and n−n_R=O_p(√n). Replace the 2-piece dissection of one filler triangle by a strip of n−n_R+2 pieces, permitted for all large integers by Section 2. At most O_p(√n) convex pieces are lost relative to the target coefficient. Combining with the upper bound gives the sharp asymptotic statement. Exact finite-n equality and equal-area variants are not established. The p=7 certificate follows.


## Addendum: verified p=7 certificate completes the sharp coefficient for all p≥7

The 49-vertex triangulated torus below has seven marked faces with pairwise disjoint vertex sets. Each marked face's vertex degrees sum to 14, each is ≤6, and every unmarked vertex has degree seven. Thus marking a face with weights 7 minus the degrees of its three vertices supplies exactly seven units, each positive, saturating the same truncation/bowing recipe. The 49:7 good/bad count yields the sharp factor 7/8. This supersedes the earlier p=7 limitation.

Verified exact certificate, including link conditions and orientation:

```python
from collections import defaultdict, deque
from itertools import combinations
T=[tuple(map(int, row.split())) for row in """0 1 7
44 48 45
11 18 22
33 15 38
26 31 43
1 7 32
20 25 46
14 20 36
9 8 35
48 41 32
27 9 6
16 8 38
5 10 4
25 35 46
0 1 10
38 9 42
19 13 3
2 43 45
12 14 19
42 48 34
22 23 29
35 46 21
23 11 22
32 43 45
6 36 27
38 16 33
47 14 37
11 15 23
3 19 6
14 20 47
31 16 33
42 27 2
39 46 21
29 15 23
42 4 34
41 5 28
31 24 26
12 14 13
4 5 28
41 48 34
44 45 2
25 3 8
14 19 36
44 48 2
36 19 6
15 10 11
17 18 24
21 9 6
47 40 20
7 5 0
21 39 47
20 25 16
43 26 1
15 29 33
29 22 33
35 37 30
40 39 47
16 25 8
10 5 0
27 9 42
43 27 2
46 40 20
43 31 27
21 35 9
3 37 25
33 24 31
39 40 46
42 48 2
5 41 32
6 3 30
20 16 36
24 18 22
12 13 19
21 47 30
38 4 42
28 4 34
4 15 38
35 37 25
37 47 30
24 22 33
31 16 36
30 21 6
30 8 35
37 13 3
10 15 4
26 11 17
36 31 27
8 3 30
43 32 1
18 11 17
32 48 45
13 14 37
34 28 41
26 1 10
26 10 11
38 8 9
5 7 32
17 24 26""".splitlines()]
B=[(0,1,7),(22,23,29),(44,45,2),(17,18,24),(39,40,46),(12,13,19),(34,28,41)]
F={frozenset(t) for t in T}
assert len(F)==len(T)==98 and all(len(q)==3 for q in F)
V=set().union(*F)
assert V==set(range(49))
E=defaultdict(list)
L={v:defaultdict(set) for v in V}
for i,(a,b,c) in enumerate(T):
 for u,v in [(a,b),(b,c),(c,a)]:
  E[tuple(sorted((u,v)))].append((i,u<v))
 for u,v,z in [(a,b,c),(b,c,a),(c,a,b)]:
  L[u][v].add(z)
  L[u][z].add(v)
assert len(E)==147 and all(len(stack)==2 for stack in E.values())
def reach(G,v):
 seen={v}; q=[v]
 for u in q:
  for w in G[u]:
   if w not in seen: seen.add(w); q.append(w)
 return seen
for v,link in L.items():
 assert all(len(M)==2 for M in link.values())
 assert reach(link,next(iter(link)))==set(link)
adj=defaultdict(list)
for (i,s),(j,t) in E.values():
 z=(s==t)  # require orientation-flip bits of same listed edge directions to differ
 adj[i].append((j,z)); adj[j].append((i,z))
ori={0:0}; q=[0]
for i in q:
 for j,z in adj[i]:
  if j in ori: assert ori[j]==(ori[i]^z)
  else: ori[j]=ori[i]^z; q.append(j)
assert len(ori)==98  # connected and orientable
assert len(V)-len(E)+len(T)==0
sumw={v:0 for v in V}; seen=set()
for b in B:
 assert frozenset(b) in F and seen.isdisjoint(b)
 seen.update(b)
 W=[7-len(L[v]) for v in b]
 assert min(W)>=1 and sum(W)==7
 for v,w in zip(b,W): sumw[v]+=w
assert all(len(L[v])+sumw[v]==7 for v in V)
print(len(V),len(E),len(T),len(B),[[7-len(L[v]) for v in b] for b in B])
```

The printed line is `49 147 98 7 [[3,1,3],[1,3,3],[4,2,1],[3,3,1],[3,3,1],[4,2,1],[2,3,2]]` (with ordinary Python spaces). A finite 2-dimensional simplicial complex with every edge on two faces and every vertex link a connected simple circle is a closed surface. The orientation propagation and dual reachability checks verify orientability and connectedness. Euler characteristic 49−147+98=0 therefore makes it a torus by the classification of compact connected orientable surfaces. The exact check also confirms all seven marked faces are actual faces with the stated positive weights and all vertex equations.

To use the finite patch argument from Section 3 without requiring a Euclidean periodic embedding of this torus's original edges, choose a piecewise-linear homeomorphism to the standard torus ℝ²/ℤ². Lift its finite triangulation to a periodic topological triangulation of the plane with piecewise-linear edges and finitely many PL segments per period. Intersect with a generic R×R square (R a large integer, no vertices or collinear PL edge runs on its boundary). Each side of the square meets only O(R) translates of fixed compact cells, so only O(R) triangles/edges are clipped or within any fixed number of combinatorial layers from clip. Triangulate the clipped boundary pieces using O(R) extra complexity, keeping all original whole triangles not touched by the boundary combinatorially unchanged; this gives a finite simple triangulated disk with a simple outer boundary cycle. To be entirely explicit, a fixed PL subdivision of the original triangles can be used to clip and triangulate only the touched cells. If it subdivides a shared edge with an untouched neighboring original triangle, triangulate that neighboring triangle once using the added points on its boundary, without changing its other sides. This alters just one further bounded layer; the undisturbed interior remains the original triangulation. Cap, dualize and apply Tutte as above. There are 49R²+O(R) good sites and 7R²+O(R) marked faces, and the boundary completion and count adjustment from Section 3 apply verbatim. Consequently for every fixed p≥7 and every sufficiently large n,
`C_p(n) = (p / (2(p−3))) n + O_p(√n)`.
The finite exact maximum and equal-area restriction still remain outside the result.

## Final strengthening: the optimal additive error is bounded independently of n

One can replace the square patch by a long strip closed into a cylinder, removing the growing boundary overhead. For each fixed p≥7, use the finite marked triangulated torus supplying its period. Take the cylinder cover ℝ×(ℝ/ℤ) of its fixed PL model. Clip between two generic transverse circles at x=a and x=a+R, R a positive integer, well separated; both intersections have the same fixed combinatorics up to integer translations. Each transverse circle hits only O_p(1) cells since it is compact in the periodic cylinder, and all involved PL edge/face segments repeat among finitely many types. Triangulate the cut cells, only inserting labels or changing triangulations within a bounded number of layers of either end as in the square-patch argument. This gives a finite simple triangulated annulus; if necessary subdivide short boundary cycles locally. Cap each of its two boundary cycles by its own fresh cone vertex to produce a simple sphere triangulation. Both caps have O_p(1) degree. In the strictly convex Tutte drawing of its dual select either cap face as exterior and discard all O_p(1) affected cells near both caps; the other cap becomes one of those discarded cells. All remaining original prescribed good/bad cells are realized as above. Place the exterior cap polygon inside the target triangle and complete the complement by O_p(1) triangles, then into pairs of p-gons. If A_p is the total good-plus-bad count in one fundamental period, the obtained counts satisfy n_R=A_p R+O_p(1) and convex count =p n_R/[2(p−3)]+O_p(1). Pick R=floor(n/A_p)−K_p with fixed sufficiently large K_p to leave a bounded positive filler deficit above the strip threshold, and replace a filler pair by the required strip. Hence the full final estimate (stronger than the earlier square patch statement) is

**C_p(n) = p n/[2(p−3)] + O_p(1), for every fixed integer p≥7 and every sufficiently large n.**

Equivalently, the exact Euler upper bound and the realizable convex count differ by at most a constant depending only on p. No literal exact finite-n formula or optimal constant is claimed.
