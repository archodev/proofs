# Equal-least-width trapezoid dissection for every prescribed count

**Source:** [Original problem](https://mathoverflow.net/questions/507850/cutting-triangles-into-convex-quadrilaterals-with-equal-diameter).

**Source and exact scope.** Nandakumar R asks the separate least-width question in [MO507850](https://mathoverflow.net/questions/507850/cutting-triangles-into-convex-quadrilaterals-with-equal-diameter), 6 February 2026. He notes that parallel slicing works if one tile may be triangular and asks for all quadrilaterals. The canonical MO page has no answers; searches on the exact question, author, and incenter/three-trapezoid construction found no matching prior theorem. The cited [equal-perimeter discussion, MO507637](https://mathoverflow.net/questions/507637/cutting-triangles-into-convex-quadrilaterals-with-equal-perimeter) solves perimeter (and mentions width only as a variant), and [MO375536](https://mathoverflow.net/questions/375536/cutting-convex-regions-into-equal-diameter-and-equal-least-width-pieces) cites Avvakumov–Akopyan–Karasev for arbitrary convex pieces and suggests parallel cuts. None of these imposes proper quadrilateral pieces at every corner. This is separate from the same post's diameter problem.

**Theorem.** Let T be any nondegenerate triangle of area Δ, perimeter P, and longest side D. For every integer n≥3, T can be tiled with exactly n strictly convex quadrilaterals, all in fact trapezoids, with the same least width
[
w=2Δ/(P+(n-3)D).
]
Here a tiling has disjoint interiors and covers T; T-junctions are allowed when n>3. No claim that this is the maximum common width.

For any proper convex polygon, its least width is attained in a direction perpendicular to some edge. Indeed, between consecutive directions normal to an edge or its opposite, the maximizing and minimizing vertices A,B in the direction u(θ) remain fixed. The width there is (A−B)·u(θ)>0, whose second derivative is minus itself. Concavity therefore places the minimum at a boundary of one such interval.

## Three-piece seed

Let O and r be the incenter and inradius; write T=ABC. From O draw a ray parallel to and in the direction C→B until it hits AB at M, a ray in the direction B→A until it hits AC at X, and a ray in the direction A→C until it hits BC at Y. Each endpoint is in the open designated side: in barycentric coordinates each ray decreases one coordinate to zero while increasing another and keeping the third positive. The three ray vectors are positive multiples of B−C, A−B, C−A. These directed vectors sum to zero and span the plane; equivalently O is a strictly positive convex combination of M,X,Y. Consequently their spokes partition the triangle into the three proper convex corner quadrilaterals A-M-O-X, B-Y-O-M and C-X-O-Y. The turn at each boundary split is strict because O is interior to ABC; the turn at O is strict because O is interior to MXY; corner turns are the strict turns of T. Each quadrilateral is a trapezoid.

For Q=A-M-O-X, sides AM and OX are parallel to AB, exactly r apart. The width perpendicular to these edges is therefore r. In the direction perpendicular to edge AX, width is at least the distance of O from line AC, i.e. r. In the remaining edge-normal direction, perpendicular to OM which is parallel to BC, width is at least the distance of A from line OM, namely h_A−r where h_A=2Δ/BC is the altitude from A. But h_A−r>r, since h_A/r=P/BC>2 by the strict triangle inequality and r=2Δ/P. The edge-normal reduction proves the least width is exactly r. Cyclic permutation proves the other two trapezoids also have width r. This construction works uniformly for acute, right, and obtuse triangles.

## Every prescribed larger count

Use the longest side as horizontal base, and let H=2Δ/D be its altitude, the smallest altitude of T. Put k=n−3 and
[
w=Hr/(H+kr),qquad s=H/(H+kr).
]
Make k parallel cuts at heights w,2w,…,kw above the base. Since kw<H, the remaining top triangle has positive similarity ratio s=1−kw/H, and its three incenter trapezoids have least width sr=w.

Each of the k lower strips is a strict trapezoid of vertical height w. If its bottom is at z=jw, j=0,…,k−1, the larger similar triangle lying above that bottom has scale s_b=1−z/H=s+(k−j)w/H>w/H. At either sloped side of the strip, use the opposite endpoint of its bottom base. That point has perpendicular distance s_b times the corresponding altitude of the original triangle from this side line, which is at least s_b H>w. (The side line is supporting because it is the original triangle's side.) Thus both sloped-edge-normal widths exceed w, and the width perpendicular to the horizontal bases is w. The edge-normal lemma gives every lower strip least width w. There are k+3=n proper trapezoids. The displayed area/perimeter formula follows by substituting r=2Δ/P and H=2Δ/D.

A simple exact illustration for n=3 is the triangle A=(0,0), B=(4,0), C=(0,3), with O=(1,1), M=(7/3,0), X=(0,1), Y=(1,9/4), least width 1. For this same triangle at n=6 the common width is 4/9: cut three strips parallel to BC and keep the similar top triangle of scale 4/9 about A. The boundary lines between strips are 3x+4y=12−20j/9 for j=1,2,3; the top three trapezoids are the n=3 seed scaled by 4/9.
