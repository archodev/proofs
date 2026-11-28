# Common perpendicular feet are not necessary for a cyclic quadrilateralization

**Alternate proof.** This writeup is an alternate proof of [entry 267](../batches/201-300/results/267-perpendicular-feet-are-not-necessary-in-cyclic-quadrilateral-dis.md). It is archived for completeness and is not a second resolution of that source question.

**Exact source/scope.** [Nandakumar MO518254](https://mathoverflow.net/questions/518254/to-cut-an-n-gon-into-least-number-of-cyclic-quadrilaterals) asks for fewer cyclic quadrilaterals in general and separately, in reply to Edward H's common-interior-perpendicular-foot sufficient condition, explicitly asks whether that condition is necessary. The answer to the latter is **no**, even if one requires exactly \(n\) pieces arranged as a single interior fan with one ray to each side. The main sharp worst-case count for arbitrary polygons is not settled here.

Let the convex trapezoid have vertices \(A=(-1,0),B=(1,0),C=(3,1),D=(-3,1)\) in that counterclockwise order. In particular it has four genuine vertices.

## No perpendicular-foot center

For each side, the set of points whose orthogonal projections belong to the side segment is a closed convex strip (between perpendiculars through the endpoints). The intersection of the four strips with the trapezoid's interior is convex and invariant under reflection in the y-axis; if nonempty, averaging a point and its reflection produces a point \((0,y)\) with \(0<y<1\) in it. But the foot parameter along \(BC=(1,0)+t(2,1)\) from this point is
\[
t=\frac{((0,y)-(1,0))\cdot(2,1)}{5}=\frac{y-2}{5}<0.
\]
This contradicts the side condition; even allowing the trapezoid boundary or endpoints of the target interval cannot help.

## Two exact ways to get four cyclic quadrilaterals

Simplest: cut at \(y=1/4,1/2,3/4\). Each band is an isosceles trapezoid, so it is cyclic by its supplementary opposite angles. The bands have positive area and nonintersecting interiors.

Stronger (fan of the very same topology): take \(O=(7/5,9/10)\), which is strictly inside the trapezoid, and cut from \(O\) to the four side points, respectively,
\[
 P_{AB}=(1/2,0),\quad P_{BC}=(28/25,3/50),\quad
 P_{CD}=(3/2,1),\quad P_{DA}=(-28/25,3/50).
\]
All lie strictly in their indicated edge interiors. In counterclockwise traversal the ray from \(P\) toward \(O\) meets its directed edge at angle \(\pi/4\) on each edge: the direction vectors into the trapezoid can be taken as \((1,1),(1,3),(-1,-1),(3,1)\) in the indicated order, each obtained by turning its corresponding edge vector left through \(\pi/4\). At each fan tile the two angles at its neighboring edge-cut points, opposite each other, are therefore \(\pi/4\) and \(3\pi/4\). Thus the tile is cyclic. The rays from an interior point to distinct side interior points give noncrossing cuts, so the four tiles cover exactly the trapezoid and have disjoint interiors. All tiles are proper convex quadrilaterals: the angles at the edge intersections are already strict, that at the original vertex is strict, and the final angle at \(O\) is \(2\pi\) minus those three, hence equals the supplement of the original vertex angle and is strict.

The older article [Ismailescu–Vojdany (2009)](https://cjhb.site/Files.php/Books/Off%20Topic/FG2009Volume9.pdf) proves that every cyclic quadrilateral has cyclic quadrilateral dissections into \(k\ge4\) pieces, and [Bogomolny/Bowler](https://www.cut-the-knot.org/Curriculum/Geometry/DissectCyclicQuadri.shtml) discuss oblique fan dissections for cyclic quadrilaterals. Neither source read gives the exact counterexample above to the existence (not just prescribed-location) of an interior perpendicular-foot center, and the canonical question offered no answer to that explicit clause at screening. The general fan fact and cyclicity of isosceles trapezoids are classical and not claimed as novel. This targeted priority check is bounded, not exhaustive.
