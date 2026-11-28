# Improved width guarantee for 2d-vertex centrally symmetric polytopes

**Primary source:** [Original problem](https://www.impan.pl/shop/en/publication/transaction/download/product/92128).

**Verified scope:** Strict improvement over 1/√d for every d≥3, to 1/√(d+2√3−4) by a twisted triangular prism and joins. No global optimum claim.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Lassak's (2d)-vertex minimal-width estimate, improved in every dimension

**Status:** Full proof of the requested strict improvement for every d≥3, not a claim to the optimal constant. Primary: Marek Lassak, *Approximation of convex bodies by polytopes with respect to minimal width and diameter*, Colloq. Math. 149 (2017), 21–32, DOI 10.4064/cm6856-7-2016, https://www.impan.pl/shop/en/publication/transaction/download/product/92128 , first part of Corollary 1.2 (w(P)/w(C) ≥ 1/√d for 2d vertices), and p. 25 after Proposition 1.7 specifically asks for a larger bound for centrally symmetric bodies at least in d=3. “Inscribed” in the optimization means contained with at most 2d vertices. One can radially extend vertices to the boundary if that convention is desired. Priority screen: precise paper/title/corollary, “six vertices”/“minimum width”/“triangular prism”/ball/sphere, and exact forms of the constants surfaced no exact solution or prior strict improvement. This is not a claim of exhaustive bibliographic novelty. Gritzmann–Lassak 1989 (https://doi.org/10.1007/BF02187752) already proved the centrally symmetric reduction to balls; there is also an immediate independent proof below.

## Result and elementary proof

`Λ_{2d}(M^d) ≥ 1/√(d+2√3−4) > 1/√d` for every integer d≥3.

Let K be a centrally symmetric body about 0. Its support h_K(u) in a unit direction u is half of its directional width. Since h_K(u)≥w(K)/2 for all u, the ball of radius w(K)/2 belongs to K. It is therefore sufficient, and necessary for the exact infimum over such K, to construct the polytope in the unit ball. Normalized width here means w(P)/2.

An elementary construction already gives `1/√(d−2/9)`. In the first three coordinates use the direct product of an equilateral triangle of circumradius 4/5 and [−3/5,+3/5]. Every vertex has norm 1. The triangle has altitude 6/5. For a unit direction with horizontal length a and absolute vertical component b, the half-width is at least (3/5)(a+b)≥3/5, and the vertical direction gives equality. This proves the original strictly-improved d=3 estimate without any computation. The next construction strengthens it.

## Exact 30-degree twisted construction

Let C=cos 15°, D=1/√2, R=√3/2, `s=CD=(√3+1)/4`, and set `z=√(s/(1+s)) = 1/√(2√3−1)`, `r=√(1−z²)`. For j=0,1,2 let the three top vertices have cylindrical coordinates `(r,120j°,z)` and the three bottom vertices coordinates `(r,30°+120j°,−z)`. Let P be their convex hull. All six vertices lie on the sphere.

The normalized width is the radius of the centered inscribed ball of `Q=(P−P)/2`. The differences within each equal-height triangle give an equatorial regular dodecagon with vertices M_i=(rR,30i°,0), i modulo 12. Differences from top to bottom give at height z the convex hexagon with vertices U_j at azimuth `−15°+60j°`, radius rC if j even and rD if j odd, j modulo 6. Indeed this planar hexagon is half the Minkowski sum of equilateral triangles at angles 0° and −30° modulo 120°, and their exposed vertices have summed angular separations 30° or 90°; all other pair differences are interior to that face. The lower hexagon vertices are L_j=−U_j. Thus Q is the convex hull of these 24 points. It is invariant under rotation by 120° around the vertical, reflection across the vertical plane of horizontal azimuth −15°, and central inversion.

A nonhorizontal face normal can be expressed with horizontal unit projection of azimuth θ and vertical component τ; its length before normalization is √(1+τ²). The following are all facet orbits. Vertex lists for the quadrilaterals are sets, not cyclic lists.

| Representative directions (θ,τ) | Contact vertices | Number in orbit | Distance from 0 |
|---|---|---:|---|
| vertical up | all U_j | 2 | z |
| (15°,0) | M0,M1,U0,L4 | 6 | rRC |
| (45°,r(C−D)/(2z)) | M1,M2,U1,L4 | 6 | rRC / √(1+[r(C−D)/(2z)]²) |
| (180°,r(R−CD)/z) | M6,U3,U4 | 12 | rR / √(1+[r(R−CD)/z]²) |

Support verification is purely planar. For the second row, the two middle contacts project to rRC, and U0 and L4 are equal at rC cos30°=rRC; all other candidates in either layer are smaller, including the small-radius points because D<RC. For the third, U1 and L4 have exact azimuth 45° and horizontal projections rD and rC, respectively. All other candidates are lower (the adjacent large U_j are at angular distance 60°), and the chosen τ equalizes the two projections with the common middle projection rRC=r(C+D)/2. For the fourth, the only middle maximizer is M6 at projection rR; U3 and U4 tie at horizontal projection rCD and chosen τ makes the common total rR. The best lower projection is rC², so after the negative height contribution even that is strictly below rR, since C²+CD<2R. All contacts are genuine polygons, since the two equatorial contacts in each quadrilateral have tangent coordinates of opposite sign, and the intersection of the chord U L with z=0 has tangent coordinate 0.

For explicit facet completeness, every edge of these supported polygons is shared by two in the list. The two horizontal hexagons have edges U_jU_{j+1} and L_jL_{j+1}, each also in one triangle. Every other edge is middle-to-top or middle-to-bottom. Upper even U0 has contacts M0,M1 from the 15° quad, M10,M11 from the 315° quad, and M11,M0 from the 345° quad (with the opposite-signed τ). It also occurs in the two top triangles with M1 and M10, pairing every edge U0M_i. Upper odd U1 occurs in the 45° quad with M1,M2, and in the two top triangles with M1 and M2. Rotation and inversion cover all layer vertices and edges. The facet adjacency graph of a full-dimensional convex polytope is connected, so no facet is omitted.

Since `(RC)²−[(C−D)/2]²=CD=s` and `z²/r²=s`, the first and third distances are exactly z. The second is strictly larger. The fourth is strictly larger because `R²−(R−s)²=s(√3−s)>s` (using 3√3>5). Therefore the exact normalized minimum width of this six-vertex witness is `z=1/√(2√3−1)≈0.6370`. The same table is valid for every 0<z<1 with r²+z²=1; among this specific 30°-twist family the above choice is exactly optimal. Indeed at smaller z the horizontal-face distance is smaller; at larger z the third distance is strictly decreasing. Writing x=z² and δ=(C−D)/2, its square is `(RC)² x(1−x)/(x+δ²(1−x))` with derivative negative for x>δ/(1+δ), and s>δ. No optimality among arbitrary six-vertex polytopes is claimed.

## Transfer to d≥3

Use P in an orthogonal R³, and for every remaining coordinate i add both +e_i and −e_i. Their convex hull is contained in the unit ball of R^d and has at most six plus 2(d−3) vertices. In any unit direction (u,y4,…,yd), its half-width is at least `m=max{z||u||,|y4|,…,|yd|}`, because it contains P and each axis segment. Since `1=||u||²+Σy_i²≤m²(z^(−2)+d−3)`, the asserted bound follows. The same argument using 3/5 recovers the elementary alternate bound mentioned above.

Independent exact computational confirmation of a slightly nearby rational height is in the independent replay script. It uses z=225/353 and r=272/353, all sphere coordinates in Q(√3), 31 distinct pair-difference points, and 222 supporting noncollinear triples. Exact sign comparisons give normalized width at least 159/250=.636. The analytic proof needs no code and is stronger.
