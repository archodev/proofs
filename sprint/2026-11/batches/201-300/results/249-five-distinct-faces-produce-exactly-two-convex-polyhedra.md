# Five distinct faces produce exactly two convex polyhedra

**Source:** [Original problem](https://mathoverflow.net/questions/501461/the-smallest-set-of-polygonal-regions-that-can-all-together-form-2-different-con).

## Exact result and status
All minimum-face questions in [Nandakumar R, MathOverflow 501461](https://mathoverflow.net/questions/501461/the-smallest-set-of-polygonal-regions-that-can-all-together-form-2-different-con) have answer 5, even with pairwise noncongruence of the faces and with distinct volumes. The witness below has exactly two noncongruent assemblies, satisfying also the exact-two metaproblem in source Note 2. The primary page has a six-face upper for ordinary ambiguity (Speyer's five-vertex bipyramid built from six triangles), a distinct volume construction with a merged face among alternatives, and Kohonen's tetrahedron impossibility plus unresolved discussion at five. A related MO501414 asks face-set noncongruence generally, not minimal five; searches for five-face pairs, same side-labeled quadrangular base, the explicit coordinates, and source-specific references yielded no earlier matching exact minimum. No priority beyond this search is claimed.

## Witness
Take the base in z=0, in cyclic order
```
A=(0,0,0), B=(6,0,0), C=(6,5,0), D=(3,4,0).
```
Use either apex X=(0,10,8) or Y=(6,8,10). The signed turns of the base are 30,15,9,24, all positive; the polygon is strictly convex (and evidently simple). The convex hull with either positive-height apex is a genuine pyramid. Its five maximal facets are the base and the four apex triangles on the four base edges; a lateral supporting plane corresponds to a base supporting line via intersection with z=0, with no room for two lateral facets to be coplanar because their base edges are distinct and not collinear.

Base edge squared lengths in order AB,BC,CD,DA are 36,25,10,25. The squared distances from the successive base vertices to X are (164,200,125,109) and to Y are (200,164,109,125). The permutation σ=(A B)(C D) preserves the cyclic base side lengths, though not the actual quadrilateral shape (it exchanges diagonals of squared lengths 61 and 25). Each side triangle of one hull has a congruent side triangle of the other by SSS and this σ; the base itself is unchanged. The squared side triples on X are
```
AB: {36,164,200}
BC: {25,200,125}
CD: {10,125,109}
DA: {25,109,164}.
```
These distinct triples verify no two triangles congruent, and the base is the sole quadrilateral. Shoelace gives base area (30+9)/2=39/2. The volumes are (39/2)·8/3=52 and (39/2)·10/3=65, so the solid hulls are noncongruent.

## Exactly two assemblies for this face set
The face incidence count gives twice edges =4+4·3=16, so E=8 and Euler gives V=5. The quadrilateral uses four vertices, so the sole other vertex is the apex; any convex assembly is a pyramid. Rigidly identify its base with the stated A,B,C,D. Each triangular face has a unique edge length among {sqrt(10),5,6}, which must be its base edge. Consequently AB and CD get their respective unique triangles. The two lengths-5 base edges BC and DA can receive the other two triangles only in the original order or swapped. In either order each base vertex's slant edge is forced, since the adjacent pair of triangles has exactly one common slant length (all four distinct); these are just the two displayed apex vectors. Distances to any three noncollinear coplanar points determine the projection of the apex by pairwise subtraction, then its positive height by any one distance, uniquely. Identifying the halfspace via overall reflection adds no noncongruent assembly. Thus exactly the two hulls above.

## Four-face lower bound (known, independently replayed)
A full-dimensional convex polyhedron needs at least four facets; at four it is a tetrahedron. [Kohonen's answer](https://mathoverflow.net/questions/501461/the-smallest-set-of-polygonal-regions-that-can-all-together-form-2-different-con/#503648) establishes that four face shapes determine a tetrahedron up to congruence. The [standalone exhaustive checker](../replay/249/verify-tetrahedron.js) assigns each of six edges one of six labels, covering all equality patterns of arbitrary actual lengths. For all 46,656 assignments it computes the multiset of its four sorted face triples and the lexicographic orbit representative under the 24 vertex permutations. All 2,451 distinct signatures have a single representative. If multiple assemblies existed, their common actual edge lengths would give one shared consistent labeling; identical signature forces a vertex permutation matching all six distances, hence congruence. This lower bound is prior; the exact five-face ambiguity is the new part.

The design mechanism is to exploit an equal opposite side pair on a nonsymmetric base. Reversing one cycle labeling of the lateral triangles keeps the base edge lengths, not its diagonals. The two affine consistency equations for prescribed slant squared lengths are compatible because actual base coordinates need not share that permutation as a Euclidean symmetry. The chosen anchor gives integer apex coordinates and simple volumes.
Citation clarification: the four-face proof is the answer beginning “Four faces are not enough,” by Jukka Kohonen, November 8, 2025, on the [primary page](https://mathoverflow.net/questions/501461/the-smallest-set-of-polygonal-regions-that-can-all-together-form-2-different-con#:~:text=Four%20faces%20are%20not%20enough). The distinct-volume construction that merges square faces is Peter Taylor's answer; it does not satisfy the no-merger requirement. The preceding draft's numbered fragment #503648 is not relied upon for the lower-bound citation.
