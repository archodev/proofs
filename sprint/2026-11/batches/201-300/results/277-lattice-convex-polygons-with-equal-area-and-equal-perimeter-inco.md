# Lattice convex polygons with equal-area and equal-perimeter incongruent tiles

**Source:** [Original problem](https://mathoverflow.net/questions/386399/convex-lattice-polygons-with-equal-area-and-perimeter).

This answers [Nandakumar's stronger dissection question in the comment to MO386399](https://mathoverflow.net/questions/386399/convex-lattice-polygons-with-equal-area-and-perimeter): the tiles can all be pairwise noncongruent. In fact, for **every integer n≥2**, some convex lattice polygon is the union of exactly n convex lattice polygons with disjoint interiors, all with the same area and perimeter and no two congruent. The coordinates, edge lengths, common area and common perimeter can all be integral. Section 3 gives genuinely three-dimensional lattice pyramids with equal volume and surface area, also for each n. The n=2 part alone was already answered by the original thread and is not a distinct result.

## 1. A rational open fan and one equal corner cut per sector

Let M=2n+3 and q=2nM. Write ψ=2 arctan(1/q) and φ=2ψ. The rotation R by ψ has rational matrix with cosine (q²−1)/(q²+1) and sine 2q/(q²+1); the rotation Q=R² by φ is rational. Since arctan(1/q)<1/q, the full fan angle nMφ is less than 2<π and the individual wedge angle Mφ is less than 2/n≤1. Define a_j=Q^j(1,0) for integer j≥0. The prototype is the convex polygon S with vertices in cyclic order

    O=(0,0), a_0, a_1, ..., a_(n+1), a_M .

All arc vertices lie on the unit circle in order. The angular range is <π, so the closing radial segments support the proper polygon, and any consecutive arc chord supports it from outside. More explicitly the chord normal points along the mean of the two consecutive radial directions; all other angular samples lie outside the open shorter arc and have strictly smaller dot product with that normal. The origin has smaller dot product too. The prototype is strictly convex, and all its nonradial vertices except a_0,a_M lie strictly below its bisector because n+1<M/2.

Rotate S by Q^(kM), k=0,...,n−1. Consecutive copies share exactly one radial segment of length 1 and nonconsecutive copies meet only at O. Their interiors are in disjoint wedges; the union P is the convex polygon with vertices O and all listed arc vertices, with seam endpoints written once. For example, fan-triangulate this global polygon at O: every consecutive arc chord has the same exterior supporting property since the total angular range is <π, and the triangles are exactly the fan triangulations of the individual sectors. This use of an **open** fan lets the wedge angle be rationally rotatable for arbitrary n rather than a prescribed 2π/n.

In the k-th sector, delete the corner at its copy of a_(k+1), replacing it by the segment joining the midpoints of the two incident arc edges. Both adjacent original arc steps are φ because k+1 lies in 1,...,n. The removed corner triangles for all k are Euclidean rotations of one another, including relative to O: the reference triple is (a_0,a_1,a_2), and every used triple is a power of Q applied to it. Each cap is a true corner cut of the global polygon, not merely of one sector. Its clipping line crosses the original boundary exactly at those two midpoints; the part on the removed side is just the triangle with the stated corner and those midpoints. This follows directly from strict convexity, or from walking along the two adjacent boundary edges to each midpoint on the same cut line. All three vertices of the removed triangle are strictly within the sector's open wedge, even if one of the original pre-midpoint endpoints was on a radial cut. Thus different clips have disjoint support regions and never affect another tile. The union of the clipped sectors is P intersected with the n closed retained-side halfplanes, hence convex. Each new tile is convex and the dissection shares the same radial cut segments.

All starting sectors are congruent, and the n deleted triangles are congruent. The area decrease is the area of that triangle, and perimeter decrease is sum of its two corner-edge lengths minus its third edge. Therefore areas and perimeters agree exactly. As a check, the prototype area and perimeter are

    A_0 = ((n+1)sin φ + sin((n+2)φ))/2,
    P_0 = 2 + 2[(n+1)sin(φ/2)+sin((n+2)φ/2)].

Writing d=2sin(φ/2), removed area is d² sin φ/8 and removed perimeter (net decrease) is d−sin φ.

## 2. Noncongruence and an explicit lattice scale

Rotate any two final tiles back to the same wedge. Their radial edges are the **only edges of length 1**: all other endpoints lie in the convex hull of the arc of angular width <1, whose diameter is at most 2sin(1/2)<1 (diameter is unchanged on taking convex hull). The two radial edges meet at the uniquely recoverable O. An isometry between the de-rotated tiles must therefore fix O and carry these two unordered radial directions to themselves. If each direction is fixed, it is the identity; impossible since the two different specified unit-circle corners are missing. If the rays are swapped, the isometry is reflection in the bisector. All nonendpoint outer vertices – including the clipping midpoints, as positive convex combinations in the same strict angular half-sector – are strictly below the bisector. At least one such vertex exists, so reflection cannot take one tile to another. This allows arbitrary Euclidean isometries, including reflections.

Put D=q²+1. Each unscaled original point Q^j a_0 has denominator dividing D^(2j), each midpoint has denominator dividing 2D^(2nM), and every chord length between samples j,k is 2sin(|j−k|ψ), a rational with denominator dividing D^|j−k|. The clipping chord is half of the chord between the two neighbors of the clipped vertex, and the remaining original edges are integer or half-integer multiples of those rational lengths. Dilate everything by L=4 D^(2nM). Then all vertices have even integer coordinates, all edge lengths are integers, and shoelace gives positive integer area. Thus even the strengthened integral-perimeter and integral-area construction holds for each prescribed piece count.

## 3. Properly 3D version, without prisms or Cartesian products

Work with the scaled lattice host and tiles in z=0 and choose a common apex V=(0,0,H) for any positive integer H. Take the convex hull of V with the host and, separately, of V with each tile. Horizontal sections at a common height below H are all scaled copies of the base dissection, so these n nondegenerate convex lattice pyramids dissect the whole convex lattice pyramid, with disjoint interiors. Base area times H/3 gives volume; all volumes agree. Lateral area over a base edge e is

    (|e|/2) sqrt(H² + dist(O,line e)²).

The starting pyramid pieces are rotations of one another around the vertical axis. Along each modified triple, the two removed lateral triangular portions and one new lateral triangle for the clipping chord all correspond by the same rotation around that axis, since the removed base-corner triples did also. Equivalently each affected edge segment has the same length and line distance from O as its counterpart. Hence the changes to lateral surface area agree, and base areas remain equal. No two pyramids are congruent: each has a unique nontriangular facet, its base, and these are pairwise incongruent. They are true pyramids, not Cartesian products with an interval. This satisfies the natural three-dimensional equal volume/equal surface area question and strengthens the separate non-product suggestion in the thread; its mechanism is shared with the 2D construction.

## Priority and scope

[MO386399 main Q2](https://mathoverflow.net/questions/386399/convex-lattice-polygons-with-equal-area-and-perimeter) merely asks for pieces not all congruent; Yaakov Baruch's 2021 answer supplies that via a two-piece example. The author's follow-up specifically asks that every two tiles be noncongruent. Jukka Kohonen's same-thread comment sketches a four-quadrant perturbation with unspecified bumps; the exact source has neither coordinates nor an equality/convexity proof. The present proof uses exact inward congruent cuts with an open fan of arbitrary prescribed n, not the unverified perturbations or fourfold symmetry. Other source answers produce arbitrarily large sets of separate equal polygons, or pairs in a dissection, but not the arbitrary-pairwise-noncongruent dissection of one common convex lattice polygon. Frettlöh–Richter's whole-plane real-coordinate tilings do not give this arbitrary finite lattice convex-host claim. Exact phrase and related-article screens found no earlier full arbitrary-n construction.

## 4. Compact literal four-quadrant witness with integer coordinates below 7000

For an easily drawn witness, the unbumped first-quadrant sector is the polygon from O=(0,0) through the following outer vertices and back to O:

     (6880,0) (6560,1260) (6060,2460) (5400,3580) (4620,4620)
     (3580,5400) (2460,6060) (1260,6560) (0,6880).

Index its outer edges from 0 to 7. Their displacements are 20 times

     (−16,63), (−25,60), (−33,56), (−39,52),
     (−52,39), (−56,33), (−60,25), (−63,16).

Every unscaled displacement E=(−a,b) has length 65, hence each original outer edge length is 1300. In each of four sectors, replace a different one of edges 0,1,2,3 by two segments through the midpoint plus (b,a), its outward integer normal of length 65. The insertion coordinates in the unrotated prototype, respectively, are

     (6783,646), (6370,1885), (5786,3053), (5062,4139).

Rotate the four chosen sectors by multiples of π/2. They meet along their radial sides, each of length 6880. Each insertion lies strictly within the angular interval of its old endpoints: the consecutive determinant pairs (previous endpoint, bump) and (bump, next endpoint), for the four choices, are (4444480,4308820), (4339400,4247100), (4267620,4227680), (4228640,4264260), all positive. The original outer vertices are strictly increasing in radial angle because x decreases and y increases. Thus the perturbed outer path is simple in the four angularly disjoint quadrant interiors. Consecutive old outer edges have positive determinant and dot product, including the inter-quadrant seam (where the successive unscaled pair is (−63,16),(−63,−16)). The respective values of 10 det−dot throughout one quadrant and the seam are 1970, 1615, 481, 7774, 481, 1615, 1970, 16447. Thus each old turn is larger than arctan(1/10). On a bumped edge the first and second replacements turn its direction by minus and plus arctan(1/10) respectively, since the new vectors are 10 E ± (b,a). No old corner has both its adjacent edges bumped, as each quadrant has just one bump and its last edge (7) is never bumped. Hence every old turn remains strictly positive, every new bump adds a positive turn, and the outer tangent direction makes exactly one revolution. The host is convex. The same holds for each quadrant sector, including its untouched radial sides. The sectors fill the four radial wedges of the host.

The shoelace area of every baseline sector is 33,990,000; each added triangle contributes (1300·65)/2=42,250, so every final tile has area **34,032,250**. Each replacement side has length 65√101, so the common perimeter is **22,860+130√101**. Unrotated pieces can only be congruent by identity or bisector reflection, because the two radial edges of length 6880 are uniquely longest and meet at O. The four different inserted bumps rule out identity; reflecting maps any first-four chosen edge to a last-four unchosen edge. This gives an exact version of the thread's quadrant idea in addition to the open-fan arbitrary-count theorem.
