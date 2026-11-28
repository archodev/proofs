# Volume, surface area and edge length can choose different inscribed tetrahedra

Full exact resolution of Nandakumar's separate three-dimensional clause in MO387507, https://mathoverflow.net/questions/387507/on-n-gons-inscribed-in-convex-closed-curves . It asks whether the maximizing point-distribution sets for volume, surface area and edge length can be pairwise disjoint. They can, already with n=4 and a five-vertex convex body. The same example works for edge length interpreted either as total edge length or longest single edge (these are separate readings, not four mutually disjoint optima). The two-dimensional clause was already addressed in the thread's comments, from Keikha et al.'s polygon, and is not counted here. Exact title/ID+LeftToSolve, private ID and literal 3D priority queries found no prior matching example. Work on simultaneous maximizers in the sphere is a different special host. No claim about the separate planar ratio supremum.

## Five small points; three different omissions

Take K to be the convex hull of
```
A=( 2, 0, 1)    B=( 1,−2,−1)    C=(−2,−1, 1)
D=( 1, 0, 2)    E=(−2,−2, 0).
```
All are exposed vertices: respectively maximize the linear forms x, −z, −x+z, z, and −x−y, uniquely. The following table is exact. Each face or edge entry lists squared radicands to sum after taking square roots; the listed face sum is twice the usual surface area.

| Tetrahedron | 6×volume | Four doubled-face-area squares | Six edge-length squares |
|---|---:|---|---|
| ABCD | 5 | 117, 17, 18, 118 | 9, 17, 2, 14, 13, 11 |
| ABCE | 1 | 117, 89, 33, 19 | 9, 17, 21, 14, 10, 2 |
| ABDE | 4 | 17, 89, 33, 121 | 9, 2, 21, 13, 10, 17 |
| ACDE | 3 | 18, 33, 33, 18 | 17, 2, 21, 11, 2, 17 |
| BCDE | 3 | 118, 19, 121, 18 | 14, 13, 10, 11, 2, 17 |

Thus volume uniquely chooses ABCD. Exact certificate for the two root scores: for each integer radicand r, use floor(10^6√r)=isqrt(10^12 r), and raise the upper bound one unit only when ℤ-square equality fails. Among all 70 vertex multisets of size four (repetitions included), the BCDE lower bound for twice surface area is 30,464,318 divided by 10^6, runner-up upper bound 30,354,098 divided by 10^6. The ABCE lower bound for total edge length is 20,023,827 divided by 10^6, runner-up upper bound 19,887,726 divided by 10^6. Hence all three maxima are strictly distinct vertex multisets. For longest single edge, the squared pair distances are AB=9, AC=17, AD=2, AE=21, BC=14, BD=13, BE=10, CD=11, CE=2, DE=17. The unique diameter pair AE is in neither ABCD nor BCDE together, so the diameter criterion also gives an answer set disjoint from both of those.

Replay: [exact Python certificate](../replay/disjoint-inscribed-tetrahedron-optimizers-replay.py).

## Why the table certifies optimization over the full boundary

For four points in the body, use the continuous four-point objectives: the absolute affine determinant for six times volume, the sum of the four cross-product norms for twice tetrahedral surface area, and the sum of six distances for total length. These are separately convex in each point: the oriented determinant is separately affine; each triangle's cross-product area vector is affine in each one of its three input coordinates (expand to cancel the apparent quadratic term); and norm is convex. The longest pair-distance maximum is separately convex as well. For a coplanar quadruple, the sum of the four triangle areas equals twice the area of its planar hull (for four convex-position points use the two diagonal triangulations; if one point is inside the other three use the three-triangle fan plus the outer triangle; all lower degeneracies follow by continuity). This upper-bounds 2D surface conventions and provides the natural twice-area limit of the 3D surface area. The sum of all pair distances upper-bounds the true hull's edge sum if the hull degenerates; no degenerate competitor can evade the bounds.

Express each of the four arbitrary body points as a convex combination of the five original vertices. Apply the separate convexities successively to bound the score by the average of product vertex tuples. The table and the repeat check give the global upper limits, achieved at genuine tetrahedra on the boundary. Moreover if the arbitrary tuple achieves one of the first three maxima, every product vertex tuple of positive coefficient must give the same winning multiset, by strict inequality for every other multiset. If some original point had two vertices of positive coefficient, keeping choices for the other three coordinates fixed would give two different vertex multisets. Thus each maximizing point is itself an original vertex and the indicated tetrahedron is the unique maximizer up to ordering. Similarly convexity in the two endpoints and the strict vertex-pair diameter gap imply that every diameter-realizing pair of points in K is the original AE. This proves the disjointness claim for both readings of edge length over the actual continuum of allowed boundary points.

## Smooth strictly convex hosts also work

The clause says a closed convex surface, for which the polyhedral boundary already suffices. A real-analytic strictly convex example exists too. Write K={x:n_i·x≤b_i for all i} with true facet normals and define K_t by Σ_i exp(t(n_i·x−b_i))≤1. For sufficiently large t this contains a fixed interior center, is compact and inside K, and increases to a set dense in K. Its defining function is real analytic with positive definite Hessian (facet normals span R³), so the regular level 1 has real-analytic boundary and strict positive curvature. This level is regular because any critical point of the strictly convex function is its unique minimum, below 1. Hence Hausdorff K_t→K. Their boundaries approach each boundary point of K too: follow rays from a fixed common interior center, use convergence of radial distances from the inside, and compactness. For all four continuous four-point objectives the optima over ∂K_t therefore converge to the respective optima over ∂K. If a sequence of these smooth K_t had a common optimum for any pair in either three-objective interpretation, take an ordering of those tuples and a convergent subsequence. The limit would simultaneously maximize both on ∂K, contrary to their disjoint compact maximizing sets. The first three smooth-body maxima are genuine nondegenerate tetrahedra for t sufficiently large because their limit maximizers are, and a diameter pair can also be supplemented to a tetrahedron. This argument preserves disjointness, not necessarily uniqueness under smoothing.
