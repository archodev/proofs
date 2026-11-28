# Perpendicular feet are not necessary in cyclic-quadrilateral dissections

**Source:** [Original problem](https://mathoverflow.net/questions/518254/to-cut-an-n-gon-into-least-number-of-cyclic-quadrilaterals).

**Status: complete negative answer to the author’s live necessity question, and exact minimum for every nondegenerate parallelogram.** [Nandakumar, MathOverflow 518254](https://mathoverflow.net/questions/518254/to-cut-an-n-gon-into-least-number-of-cyclic-quadrilaterals) asks for the least number of cyclic quadrilaterals with Steiner points allowed. Edward H comments that a point whose perpendicular feet lie on all original sides yields an n-piece dissection; the author asks whether this condition is necessary. The answer is no, even for a parallelogram needing only two proper cyclic quadrilaterals. This note is separate from the earlier main-question work, which gave an exact minimizer via quantifier elimination and a convex 2n+O(1) bound. We do not recount either result or claim a new general bound here. Tiles are strict convex quadrilaterals; arbitrary non-face-to-face interfaces are allowed.

## 1. Root's rational counterexample to perpendicular-foot necessity

Let u=(1,0), v=(2,1) and take the parallelogram with vertices 0,u,u+v,v. Orthogonal projection onto the two horizontal sides requires simultaneously x∈[0,1] and x∈[2,3], impossible for any point in the plane. Nevertheless cut along the segment joining (9/10)v=(9/5,9/10) and u+(1/10)v=(6/5,1/10), both in the strict interiors of the opposite v-parallel sides. The cut vector u−(4/5)v is the reflection of u across the line perpendicular to v. Both halves are therefore isosceles trapezoids with bases parallel to v, and in particular are cyclic. Directly, in each half the segment joining the two base midpoints is perpendicular to v, so the bases have a common perpendicular bisector and there is a circle through their endpoints. The example is genuinely nonrectangular and hence needs exactly two tiles.

## 2. Sharp theorem for all parallelograms

For any independent vectors u,v, let a=|u| and b=|v|. In their parallelogram the minimum number m of proper cyclic quadrilaterals is:
- **1** if u·v=0 (a rectangle);
- **2** if u·v≠0 and 2|u·v|<max(a²,b²);
- **4** otherwise.

### Two tiles and the exact strict inequality

In a two-tile partition, the two convex interiors are disjoint and their common interface is a straight chord. For both tiles to be proper quadrilaterals its endpoints must be relative-interior points on opposite sides: with a boundary-vertex endpoint the total number of true corners of both tiles is less than eight, and with both endpoints on adjacent sides one side of the chord cuts off a triangle. The selected pair of opposite sides can be taken parallel to v; write the endpoints as X=t v and Y=u+s v with t,s∈(0,1).

Consider the piece with other corners 0,u. Its two parallel chords are [0,X] and [u,Y]. An enclosing circle needs their perpendicular bisectors to coincide, equivalently
```
( u + (s−t)v/2 ) · v = 0.
```
Conversely, coincident bisectors suffice: along their common line the difference of squared distances to endpoints on the two distinct parallel side lines is affine with nonzero slope, so has a zero. Thus s−t=−2(u·v)/b². This is feasible with both s,t strict iff 2|u·v|<b². The complementary tile is also cyclic: its parallel chord midpoints differ by the same vector u+(s−t)v/2. Swapping u,v gives the other direction, proving the stated test. In particular, either orientation of a single chord that cuts off a proper cyclic quadrilateral with two side-interior endpoints already yields a valid two-tile dissection.

### Three tiles cannot improve a failed two-tile test

Take any three-tile partition. Subdivide its interface graph at all genuine junctions and at the boundary, leaving out artificial degree-two points on an uninterrupted straight interface. Let I be the number of its interior vertices and E_i the number of elementary interior edges. Euler's formula for the disk gives E_i=I+2. Distinct convex tiles share at most one elementary segment: their intersection lies on a line, and in the relative interior of their common segment both tiles locally fill opposite half-neighborhoods, leaving no room for a third tile or genuine junction. Thus E_i≤3 and I≤1.

If I=0, two chords partition the host. At a host corner where d chord ends meet, the number of proper tile corners there increases by d relative to the original host count; at an interior point of a host side with d≥1 chord ends, there are d+1 proper tile corners there. Write s for the number of these side-interior boundary endpoints. Totaling all corners gives 12=4+4+s, hence s=4: all four chord ends are distinct and lie in side interiors. A leaf in the resulting three-piece path is bounded by one of the chords and a connected host-boundary arc and, as a quadrilateral, contains two original host corners. This leaf is a cyclic quadrilateral cut off by a chord as above, so the two-tile test already succeeds.

If I=1, the unique interior junction has degree three, and all three edges meet it and go to distinct points of the boundary. In fact a genuine interior junction needs degree at least three: a degree-two corner would either be an uninterrupted straight interface or force one tile to have a reflex angle. If one tile is flat at the junction (a T-junction), there are two proper corners there. Total corners give 12=4+3+s+2, so all three boundary endpoints are in side interiors. The two collinear arms are a chord cutting off the flat-at-junction tile, which is a proper cyclic quadrilateral and contains two host corners. Again the two-tile test succeeds. At most one tile can be flat, since the third requires positive angle.

Otherwise all three tiles have proper corners at a genuine Y-junction P. The proper corner count is 12=4+3+s+3, so exactly one boundary endpoint is a host corner A and the other two lie in side interiors X,Y. In boundary order A,X,Y (orienting as needed), each sector needs exactly one other genuine host corner between its endpoints so that it has four vertices including P. Those corners B,C,D are opposite P in their respective quads. Cyclicity would force the three angles at P to total 3π−(B+C+D)=π+A<2π, a contradiction. This argument actually excludes the genuine Y case for every strictly convex quadrilateral, not only a parallelogram.

### Four tiles always suffice (one oblique hub)

Use a rigid motion, and replace a side vector by its negative and translate, if needed, to write the side vectors as u=(a,0), v=(b cosθ,b sinθ), with 0<θ≤π/2. Let O=(u+v)/2 be the center. Orient the four edges counterclockwise. For each edge choose the boundary point X whose displacement from the usual perpendicular foot of O is t h times the unit forward tangent, where h is the positive perpendicular distance from O to the side line and the parameter t is common to all four edges. Thus the angle from the forward tangent to the ray X→O is the same on all four sides. The two oppposite sides give the same strict feasibility conditions, by central symmetry. Putting z=t sinθ, the conditions for the two distinct directions are
```
|cosθ+z| < a/b,       |cosθ−z| < b/a.
```
Indeed the oblique-foot shift from the midpoint of the bottom u-directed side is (b/2)(cosθ+z), and the shift along the right v-directed side is (a/2)(−cosθ+z). The open intervals for z overlap, since their centers are −cosθ and cosθ and the sum of their radii is a/b+b/a≥2>2cosθ.

Draw the four spokes from these strict side-interior points to O. They partition the parallelogram into four simple corner quadrilaterals. In each, the two side-point angles are supplementary because the angle from the forward tangent to the spoke is common and the two corner-side tangents at its two endpoints are used in opposite senses. The original corner angle is strictly between 0 and π, so the remaining angle at O is too. This proves strict convexity and cyclicity, using the converse of the opposite-angle criterion. The upper bound four and the exclusions above prove the theorem.

## Priority and limitations

The live thread as checked had no answers and contained the sufficient perpendicular-foot observation followed by the necessity question. [Ismailescu and Vojdany, Forum Geometricorum 9 (2009), pp. 195–211](https://mathematicalolympiads.wordpress.com/wp-content/uploads/2012/08/forum-geometricorum-all-volumes.pdf), Theorem 4 gives the prior 3(n−2) construction for convex polygons. Its grid dissections and IMO 1972 Problem 2 start from an already cyclic host and are a different setting. [Bogomolny's exposition](https://www.cut-the-knot.org/Curriculum/Geometry/DissectCyclicQuadri.shtml) discusses the rotated equal-angle spoke condition with the host already cyclic; it does not supply this classification of nonrectangular parallelograms or the no-perpendicular-feet example. No exact prior for this classification or the live necessity answer was found in the focused search. General nonparallelogram four-vertex and simple-polygon sharp bounds are not resolved by this note.
