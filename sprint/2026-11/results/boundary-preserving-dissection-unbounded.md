# MO431175: boundary-dissection complexity is unbounded in general but cubic for convex pairs

**Exact source:** N. R. Nandakumar, [Dissection of polygons that preserve boundaries](https://mathoverflow.net/questions/431175/dissection-of-polygons-that-preserve-boundaries), September 25, 2022, canonical line 37. For equal-area, equal-perimeter polygons it asks for a dissection carrying the original boundary onto the new boundary and then asks if the number of pieces is bounded by the two side counts. Achim Krause's comment lines 54–56 already gives existence (match boundary subsegments, remove common thin boundary triangles, apply Wallace–Bolyai–Gerwien to the equal-area remainders) and explicitly leaves the quantitative question unanswered. This result addresses the latter only. Related [MO205930, Complexity of planar scissor congruence](https://mathoverflow.net/questions/205930/complexity-of-planar-scissor-congruence), line 36, already notes unboundedness at fixed side counts for **equal area alone**, by comparing thin huge-diameter and compact triangles. Its examples do not meet the equal-perimeter hypothesis of MO431175. Focused searches found no prior equal-perimeter counterexample of the stated type; not a global priority claim. Private.

## Both area and perimeter match, yet the number of pieces is unbounded

Choose any rational 0<s<1/4 and let

    ℓ = 1−2s,
    H = s²(1+s),
    L = 1−H,
    w = [LH−s²]/ℓ = s³[1−s(1+s)²]/(1−2s).

The inequalities 0<w<s follow from s(1+s)²<25/64 and w<2s³<s. Take the source rectangle P_1=[0,L]×[0,H]. The target P_2 is the simple L-shaped hexagon

    [0,s]²  ∪  [s,s+ℓ]×[0,w].

The two rectangles meet exactly along the segment {s}×[0,w], length w. Thus target perimeter is 4s+2ℓ=2, the same as source perimeter 2(L+H)=2. Its area is s²+ℓw=LH, also exactly equal.

Every piece of the source lies in a strip of width H. After an arbitrary Euclidean isometry it still lies in some strip of width H, regardless of area or connectedness. Such a strip intersects the fat target square [0,s]² in area at most √2 sH: slice perpendicular to the strip's thin direction, where each chord is at most the square's diameter √2 s, and the available coordinate interval has length H. Covering the square of area s² therefore requires at least

    s²/(√2 sH) = 1/[√2 s(1+s)]

pieces, which diverges as s→0. The lower bound holds even for unconstrained measurable pieces and rigid reassembly, not merely finite polygonal dissections that preserve boundary. In particular, fixed side counts 4 and 6 cannot give a uniform bound, even for rational-coordinate inputs.

### Smaller side counts, if algebraic coordinates are allowed

One can achieve source triangle, target concave quadrilateral. Let the target be the union of the triangles ABC, ABD meeting along AB, with A=(0,0), B=(s,0), C=(0,s), D=(1,−s²). It has simple boundary A,D,B,C, is strictly concave at B for small s, and has area A_s=(s²+s³)/2 and perimeter P_s→2. It contains the right fat component ABC, of area s²/2 and diameter √2 s.

An isosceles source triangle of base b and perimeter P_s has equal remaining side lengths (P_s−b)/2 and height h=√(P_s²−2P_s b)/2. On b∈[P_s/3,P_s/2] the area b h/2 runs continuously from P_s²/(12√3) down to zero, so equals A_s at some b<P_s/2 for sufficiently small s. Its height h=2A_s/b≤6A_s/P_s=O(s²). Every source piece fits a strip of width h, so the same strip-area bound for the fat component ABC gives at least (s²/2)/(√2 s h)=Ω(1/s) pieces. This uses the minimum possible source side count, and the minimum number of sides for a nonconvex target.

## Why the nonconvex obstruction does not transfer

The target above is nonconvex. This mechanism would not carry directly to a convex pair: for any convex K of area A, perimeter P, and diameter D, one has D≥P/π by Cauchy's width formula, and its full thickness measured orthogonal to a diameter chord is at most 2A/D (the two triangles with that chord and opposite height extrema lie in K). Thus at equal area and perimeter both convex inputs lie in strips of width O(A/P) aligned to their diameters, precluding a fat lobe of size √A in the thin regime. The following construction supplies the missing positive convex result.


## Complete positive convex case: uniform O((n₁+n₂)³) bound

Thus convexity **does** change the answer. If both input polygons are convex, there is a boundary-preserving dissection into O((n₁+n₂)³) pieces, independently of their area-to-perimeter ratio and arbitrarily short sides. Unlike an affine-rescaling argument, every actual motion below is a rigid isometry. This gives an upper bound, not an assertion of sharp complexity. No exact prior of this convex bound was found. Hadwiger–Glur and ordinary Wallace–Bolyai–Gerwien are existence results, not uniform piece bounds with equal perimeter; the [Bacher/Pak cut-complexity thread](https://mathoverflow.net/questions/205930/complexity-of-planar-scissor-congruence) normalizes area and controls diameter, which can diverge after area normalization even for equal-perimeter convex pairs here.

### 1. Matched boundary collars and a long-side triangulation of each core

Let P denote the common original perimeter, and N=n₁+n₂. Parameterize each boundary by arclength on [0,P], using vertex origins and consistent traversal, and refine by the union of both sets of arclength breakpoints. This gives M≤N matching pairs of boundary subsegments of the same lengths. On every subsegment cut off an inward isosceles triangle, matching the altitude in the corresponding two polygons. Choose all heights positive but as small as needed. This is possible simultaneously: for nonadjacent segments their compact bases have positive separation, and for adjacent segments meeting at a point the respective triangle is confined to a narrow angular neighborhood of its own base ray there, disjoint from the other's ray neighborhood. When segments split the same host side the two rays are opposite. Each apex is strictly inward and close to its base midpoint. The remaining region is a simple polygon whose boundary replaces each former subsegment by the two inward notch sides. The two cores have equal area, and the removed triangles will be paired by isometries mapping base to base. In particular every target boundary point, including vertices, is covered by a matching source boundary base.

We design a triangulation of each core *before* committing to the sufficiently small collar height, with the key property that every triangle has a side of length Ω(P/N). This avoids an unbounded cost from individual skinny fragments.

For one original convex polygon, choose a diameter chord as horizontal x-axis, with projected range [0,D]. It is the entire range: x<0 would violate the diameter bound from the right endpoint and x>D from the left endpoint. One has P/π≤D≤P/2, by Cauchy's integral width formula for the lower bound and the two boundary paths between diameter endpoints for the upper bound. In the middle third [D/3,2D/3], avoid the horizontal coordinates of all the M boundary subsegment endpoints and M base midpoints. There is an empty open interval of length at least D/[3(2M+1)]. Take its middle closed half [t₁,t₂], of width g≥D/[6(2M+1)]. The original polygon crosses the band as a trapezoid with two straight top/bottom sides. Once all collar heights are sufficiently small, no core vertex enters this band (apex projections approach the excluded midpoint coordinates). In fact exactly the same two boundary pieces cross the band, because at height zero it has precisely two such pieces with endpoint projections strictly outside [t₁,t₂], and these strict relations and vertical separation persist. Write its actual corners A=left-top, B=left-bottom, C=right-bottom, D'=right-top.

Choose two fixed anchors r and l in the original band, very near D' and B respectively but strictly interior. More precisely choose r above the band diagonal BD' with x_r>t₂−g/4, and l below it with x_l<t₁+g/4. Such choices are interior and all requirements persist for the small perturbed band. Both anchors are strictly on the polygon inward side of **every** directed boundary edge of the core: at zero collar each would be strictly inward of every original side, and each of its two new notch side lines/directions is a continuous perturbation of the boundary subsegment line/direction. The anchors also remain in the core (finitely many tiny collars). Hence both see the entire core. To check this standard kernel fact directly: on a ray avoiding vertices, every intersection with a directed side goes from its inward halfplane to its outward halfplane, since the ray starts strictly inward. Therefore the ray cannot reenter the simple polygon after leaving it. By approximation this includes rays through vertices. This proves that all anchor-to-core-point segments stay in the core.

Combine the left cap (core portions with x≤t₁) with the triangle ABr. This region is star-shaped from r: segments r→x for x in the left cap lie in the core, cross the vertical chord AB, then lie in rAB on the band side. It has as boundary a left chain of the core, with endpoints A,B, plus edges rA,rB. Fan triangulate that whole left chain from r. Each such triangle has horizontal span ≥3g/4. Symmetrically, combine the right cap with CD'l and fan from l. These two regions have disjoint interiors, since in the band rAB lies above diagonal BD' and lCD' below it.

The remaining band polygon is the hexagon [A,r,B,C,l,D']. The diagonal r l is inside: l lies below line Br since l is below BD' and Br, starting at B, has greater slope than BD'; likewise r is above line D'l since that line, ending at D', is below BD' on x<t₂. Thus r l avoids both removed triangles. It splits the remaining hexagon into quadrilaterals [A,r,l,D'] and [r,B,C,l]. Each alternates vertices from the left class {A,B,l} and right class {C,D',r}. Triangulate each using any legal interior diagonal (choose anchors generically to avoid redundant collinearities). Every triangle then has vertices from both classes, with horizontal separation at least g/2. Consequently the full core has O(M) triangles, all with longest side a satisfying

    P/[12π(2M+1)] ≤ g/2 ≤ a ≤ D ≤ P/2.

The same construction independently for the other core is compatible with matched collar heights: impose all finitely many strict smallness conditions for both, and choose the same sufficiently small positive heights in matching pairs.

### 2. Uniform rigid conversion to a common rectangle

A triangle of longest side a and altitude 2b relative to it can be turned into an a×b rectangle in at most four convex pieces. Put its vertices at (0,0),(a,0),(u,2b); longest-side choice gives 0≤u≤a. Cut along the height-b midline; rotate the upper triangle by 180° about the midpoint of the first-to-third side. It appends to the remaining trapezoid to make a parallelogram with base a, height b, and offset (u−a)/2 of magnitude ≤a/2. Cut at x=0 and transfer the exterior strip by a translation of length a to obtain the a×b rectangle. Composing the two stages by polygon intersection uses at most four convex parts. Also b≤P/2, a much looser bound than needed.

Convert any a×b rectangle to a P×(ab/P) rectangle using O(P/a) convex pieces. Use the equal-area parallelogram with adjacent side lengths a and P and included angle with sine b/P. Looking along base a, its shear offset is ≤P, so it maps to the a×b rectangle by a dissection into O(P/a) vertical strips of width a: modulo a, each horizontal cross-section of the parallelogram is an interval of length a, translated into [0,a]. Reverse this first map. Looking along the other base P (rotate the parallelogram rigidly), shear offset is ≤a≤P, so the same construction needs O(1) strips to map it to the target P×(ab/P) rectangle. Overlay the cuts for the two maps in the parallelogram, so total O(P/a). All fragments are convex intersections of convex pieces; each move is a rigid rotation or a translation.

For each core, convert each triangle using the preceding two stages (compose by overlay) and stack its standard rectangles along their common horizontal length P. Every triangle block has O(N) fragments since P/a=O(N). Both resulting stacked rectangles are the same P×(core area/P) rectangle. They each have a partition into O(N) horizontal triangle-block strips. The overlay of these two **interval** partitions of the height has only O(N) nonempty block-pair overlaps. For each overlap, at most O(N²) pairwise convex fragment intersections are required. Hence the two core dissections compose into a common dissection with O(N³) pieces (rather than taking the cruder product over all fragments in the entire rectangle). Finally add the O(N) matched collar triangles. The result is the claimed boundary-preserving uniform cubic bound for convex pairs.
