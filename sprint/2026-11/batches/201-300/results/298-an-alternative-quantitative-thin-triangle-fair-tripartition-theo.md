# An alternative quantitative thin-triangle fair-tripartition theorem

**Source:** [Original problem](https://mathoverflow.net/questions/516282/to-cut-a-circular-disk-into-3-convex-pieces-that-have-same-area-and-perimeter-an).

> An [alternate proof](./268-a-thin-nondisk-triangle-forces-a-congruent-pair-in-every-fair-tr.md) answers the same source question for a smaller explicit range. These are one result.

**Complete result for MathOverflow 516282, Question 2.** For every \(0<h\le 1/30\), the isosceles triangle \(T_h=\operatorname{conv}\{(1,0),(0,h),(0,-h)\}\) has exactly one dissection into three convex pieces of equal area and equal perimeter. Two of its pieces are reflected congruent triangles. Thus \(T_{1/30}\) is an explicit rational nondisk with the disk's obstruction, and the obstruction is not vacuous. We do not prove the stronger proposed \(h=1/4\) witness or the thread's numerical threshold. Congruence permits Euclidean reflections.

Source and priority: [R. Nandakumar, MathOverflow 516282](https://mathoverflow.net/questions/516282/to-cut-a-circular-disk-into-3-convex-pieces-that-have-same-area-and-perimeter-an), Question 2 asks whether there are other planar convex regions with the disk's impossibility property. The visible answer proves Question 1 for the disk (not claimed here) and labels Question 2 “Unknown yet,” then proposes \(\operatorname{conv}\{(1,0),(-1,1/2),(-1,-1/2)\}\), similar to \(T_{1/4}\), and a conjectural small-apex-angle range without proof. The thin-isosceles idea is visibly prior; a proven explicit range is the contribution. Focused searches also found the [previous broader question MO415859](https://mathoverflow.net/questions/415859/to-partition-planar-convex-regions-into-n-mutually-non-congruent-convex-pieces-o), general fair equipartition results and fair noncongruent plane tilings, not a proof of this nondisk obstruction. Do not conflate the fixed triangle's three bounded pieces with the known plane tiling questions.

## 1. Set-up and the only two partition types

Write \(A=(1,0), B=(0,h), C=(0,-h)\). A dissection means closed convex full-dimensional pieces with disjoint interiors, covering \(T_h\). A common interface of two pieces lies on their separating line, so is a straight segment if nontrivial. An interface can terminate in the interior of \(T_h\) only at a point common to all three pieces: if not, locally only the adjacent two pieces are present on opposite sides and their straight interface must continue. At an interior triple point, in a small neighborhood the three closed convex sectors have positive angles at most \(\pi\), and their boundaries give three interface arms, possibly with two collinear (the T-junction case). One can see the sectors directly as tangent cones: any polygonal pieces here are intersections with finitely many separating half-planes, because points on the specified sides of all other pieces' separating lines belong to the piece whenever strict, and closure recovers its boundary. No three pieces share a nontrivial segment: each has an interior point on one of the two sides of its line, and two on the same side would overlap near the interior of the shared segment, by taking convex hulls of those points and the segment. Hence there is at most one interior triple point. If present, we have a Y-partition, three straight segments from \(P\) to distinct boundary endpoints. If absent, interfaces are full chords. Three such chords with disjoint relative interiors give at least four positive-area subregions, even if some share boundary endpoints, so only two are possible. At least two are needed to separate three interiors. This yields the two-chord case, with two outer caps and a middle region. Every piece in the Y case is bounded by its boundary arc on the triangle and the two arms to its endpoints.

Conveniently normalize \(y\mapsto y/h\) when measuring area and horizontal widths. The rescaled triangle has area 1, each piece has area \(1/3\), and the x-coordinates are unchanged. Let \(w(K)\) be a piece's horizontal width and let \(\delta=2h\le1/15\). In the original coordinates
\[
2w(K)\le \operatorname{per}(K)\le2w(K)+4h,
\]
because total variation in each coordinate around a convex boundary is twice its corresponding width, and Euclidean distance is between horizontal displacement and the sum of absolute coordinate displacements. Thus equally perimetric pieces have widths within \(\delta\) of each other. We use
\[
\frac14+\delta+\delta^2<\frac13,\qquad
\delta<\frac1{12},\qquad
\frac1{\sqrt3}-\delta>\frac13.
\]

## 2. A fair Y-partition cannot exist

First show that any apex sector (a sector containing \(A\)) must touch the base \(BC\). Suppose otherwise, let its width be \(W<1\), and set \(a=1-W\). Its two boundary endpoints \(U,V\) lie on the upper and lower slopes; if the apex itself is an endpoint it can be assigned to the appropriate slope. Write \(u=x(U),v=x(V),p=x(P)\); then \(a=\min(p,u,v)\). Containment in the apex tip gives \(1/3\le W^2\), so \(W\ge1/\sqrt3\) and \(W-\delta>1-W=a\). Let \(b,c\ge0\) be the barycentric weights of \(P\) at \(B,C\), so \(b+c=1-p\le W\). The normalized apex area is
\[
(1-u)c+(1-v)b,
\]
by adding triangles \(AUP\) and \(APV\).

If the third endpoint \(Z\) is on the closed base, the other pieces have widths \(\max(p,u),\max(p,v)\), each at least \(W-\delta\). If \(p\ge W-\delta\), the apex area is at most \(W(b+c)\le W(1-W+\delta)\). Otherwise \(u,v\ge W-\delta\), and the area is at most \((1-W+\delta)(b+c)\le W(1-W+\delta)\). Both are at most \(1/4+\delta<1/3\), a contradiction.

Otherwise reflect to take \(Z\) on the upper slope between \(U\) and \(B\), with \(z=x(Z)<u\) and \(z>0\). The nonapex sector \(PUZ\) is a triangle with normalized area \((u-z)c\), and the base sector has width \(\max(p,z,v)\). If \(p\ge W-\delta\), the area of \(PUZ\) is at most \((W+\delta)(1-p)\le (W+\delta)(1-W+\delta)\le1/4+\delta+\delta^2<1/3\), since its x-width is at least \(u-z\) and at most \(W+\delta\). Hence \(p<W-\delta\). The width of \(PUZ\), at least \(W-\delta\), now requires \(u\ge W-\delta\). If \(v\ge W-\delta\) also, the apex area is at most \((1-W+\delta)(b+c)\le1/4+\delta\), contradiction. Thus \(v<W-\delta\), and \(\max(p,z,v)\ge W-\delta\) forces \(z\ge W-\delta\). This in turn bounds the area of \(PUZ\) by \((1-W+\delta)c\le1/4+\delta\). Contradiction in every case. This part also handles any endpoint lying at an original vertex, since the base case includes its endpoints and the apex can be assigned to either incident side.

Some piece therefore has width 1 and all widths are at least \(1-\delta\). We claim \(p\ge1-\delta\). If not, each sector has a point with \(x\ge1-\delta\), and by convexity and the finite boundary description its outer arc meets the closed connected apex arc \(I=\partial T_h\cap\{x\ge1-\delta\}\). Among three partition arcs with disjoint interiors, at least one is wholly contained in \(I\): every arc meeting but not contained in \(I\) must extend outside through one endpoint of \(I\), and at most one arc can extend through a given endpoint to the outside. This holds even for contact only at the endpoint, by looking at the one immediately outside direction there. A sector whose arc is contained in \(I\) has normalized area at most \(\delta(b+c)\le\delta\), since it uses at most a \(\delta\) fraction of each full slope and none of the base, and the two full slope triangles from \(P\) have normalized areas \(b,c\). This contradicts \(1/3\), proving the claim.

The total area of the full two slope triangles from \(P\) is \(1-p\le\delta\); thus each sector must use a positive-length base interval in its outer arc. This forces at least two cut endpoints strictly inside the base. All three endpoints cannot lie on the closed base, since the arc wrapping around the sloping sides would then contain all three original triangle vertices and its convex sector would be the entire triangle. So exactly two cuts end on the open base, \(U'=(0,u'), V'=(0,v')\), \(u'>v'\), and the third \(Z'\) ends on a slope (possibly at \(A\)). The middle piece \(PU'V'\) has area \(h/3\), so \(u'-v'=2h/(3p)\). Let \(L=\sqrt{1+h^2}\). Adding the two outer perimeters and subtracting twice the middle gives
\[
\mathcal P_\mathrm{top}+\mathcal P_\mathrm{bottom}-2\mathcal P_\mathrm{mid}
=2\bigl(|P Z'|+L-h(1/p-1)\bigr)-|P U'|-|P V'|.
\]
Indeed, the total two outside arcs use the two full slopes and the base outside \([v',u']\); the top and bottom use \(PZ'\) twice. With \(R=\sqrt{p^2+h^2(2-p)^2}\), both \(|PU'|\) and \(|PV'|\) are at most \(R\), because \(|y(P)|\le h(1-p)\) and \(|u'|,|v'|\le h\). For \(1/2\le p<1\) and \(h\le1/10\) we have
\[
L-R=(1-p)\frac{1+p-h^2(3-p)}{L+R}>(1-p)/2>h(1/p-1).
\]
For the first strict bound the numerator is at least \(1.475\) and denominator less than \(2.1\), using \(R\le\sqrt{1+0.0225}\); the second follows from \(h/p\le1/5\). Our interior \(P\) has \(1/2\le1-\delta\le p<1\). The displayed perimeter difference is strictly positive, contradicting fairness.

## 3. Two-chord fair partitions must have reflected base caps

First rule out an outer cap that contains \(A\) but avoids the base. Such a cap is an apex triangle of width \(W\ge1/\sqrt3\); the normalized area \(1/3\) forces its two sloping-side endpoint x-coordinates to be \(1-W\) and \(1-1/(3W)\), in either order. Both are less than \(W-\delta\): the first differs from \(W\) by \(2W-1>1/12\), and the second differs by
\[
W-1+1/(3W)=\frac{1/3-W(1-W)}{W}\ge1/12.
\]
The other equal-area cap has width at least \(W-\delta\) and must contain at least one original triangle vertex strictly on its side of its chord; otherwise the cap has zero area. It cannot contain \(A\), since the first cap includes a full triangle neighborhood of \(A\). If it contains both base corners, it is a base trapezoid of width \(W'\ge W-\delta\) and area at least \(W'\): its excluded apex triangle has normalized area \((1-W')(1-d)\) for some \(d\in[0,W']\). Thus its area would exceed \(1/3\). If it contains just one base corner, it is a base-corner triangle whose side on the corresponding slope reaches x-coordinate at least \(W-\delta\), so the two caps share a positive segment on this same outer slope. Positive-area convex pieces on the same side of a shared segment overlap, a contradiction. This argument includes a cap with an original vertex on the chord, using the same endpoint or limiting coordinates.

It follows each outer cap contains a base corner strictly on its own side of the chord. Indeed, if it strictly contained no base corner, it must strictly contain \(A\); if it touches the base only at a base corner, its chord passes through that corner, making its complementary cap contain all the other base corner, and the argument below about strict base assignment rules out this touching possibility. More explicitly for the only unsettled case, let an outer cap contain \(A\) and only touch the base at corner \(B\). Its chord is \(B\) to a point on the lower slope and its width is 1. The other outer cap, positive area, must strictly contain \(C\), since a cap touching \(B\) at all would overlap the first near \(B\) if it contained \(B\) strictly, and \(A\) lies strictly in the first. Thus the other cap is a triangular base cap at \(C\), or includes \(B\) on its chord as well. In either event it has width at least \(1-\delta\), and the first cap can only be nondegenerate with normalized area \(1/3\) when its lower-slope endpoint has x-coordinate \(2/3\) (its complement has normalized area \(2/3\) based on the full base). The second cap's portion of the lower slope then overlaps the first, since \(1-\delta>2/3\), contradiction. The case touching only \(C\) is reflected. A single outer cap cannot have no strict base corner but meet more of the base: the cap inequality restricted to a segment, if positive at an interior point, is positive at an endpoint; and a line coinciding with the base gives the entire triangle or zero area.

The two strict base corners are distinct since both caps cannot strictly contain the same corner. Neither can contain the other corner even on the chord: the cap strictly containing that corner contains a whole relative neighborhood, giving overlap with the first cap's positive-area local wedge. Hence both chords start in the open base and terminate on one of the slopes (possibly at \(A\)). At least one piece has width 1: either the apex lies in one outer cap as well as its assigned base corner, or the middle contains it and touches the base at the chord endpoints. Thus all widths are at least \(1-\delta\).

If both outer caps are triangles at their assigned base corners, they have the same included angle \(\theta\) there. Equal areas fix the product \(q\) of the two side lengths adjacent to this angle; their perimeters in terms of the sum \(s\) of these lengths are
\[
s+\sqrt{s^2-2q(1+\cos\theta)},
\]
strictly increasing in \(s\). Equal perimeter fixes the sum and therefore the same unordered pair of lengths, hence congruence by SAS. In fact the slope leg (at least \(1-\delta\)) is longer than the base leg (at most \(2h\)), so corresponding lengths agree and the caps are reflections across the horizontal symmetry axis.

Otherwise, reflect to suppose the upper outer cap at \(B\) contains \(A\) strictly. Its chord is from \(U=(0,u)\) to \(Z\) on the lower slope; the lower triangular cap's chord is from \(V=(0,v)\) to \(W\) on the lower slope; \(x(Z)=z,\ x(W)=w\). The disjointness of cap intervals on the lower slope gives \(1>z\ge w\ge1-\delta>9/10\); the last inequality for \(w\) comes from the lower cap's width. With the original-coordinate \(L=\sqrt{1+h^2}\), the area constraints yield
\[
 w(v+h)/(2h)=1/3,\qquad z(u+h)/(2h)=2/3
\]
using the complement triangular cap for the second equation. Thus \(v=-h+2h/(3w)\) and \(u=-h+4h/(3z)\). Upper minus lower perimeter is
\[
(2-z-w)L-(u+v)+|ZU|-|WV|.
\]
The chord difference is nonnegative: their horizontal lengths are \(z\ge w\) and the vertical magnitudes are \(h(4/(3z)-z)\ge h/3\) and \(h(w-2/(3w))\le h/3\), respectively, since \(w>\sqrt{2/3}\). Finally
\[
u+v=\frac{4h}{3z}(1-z)+\frac{2h}{3w}(1-w)< (1-z)+(1-w)
\]
for \(h\le1/10\), \(z,w\ge9/10\), \(z<1\). Since \(L\ge1\), the upper cap then has strictly larger perimeter, contradiction. If both caps reach \(A\) only on their chords, they are covered by the triangular case.

## 4. Nonvacuity and uniqueness of the symmetric partition

Choose equal slope intercept \(t\in[2/3,1]\) for the reflected upper/lower triangular caps. Equal area \(h/3\) uniquely fixes their base endpoints \(y=\pm u\), \(u=h-2h/(3t)\); \(t\ge2/3\) ensures \(u\ge0\) and disjoint interiors. The remaining middle piece is the intersection of the inward chord half-planes with \(T_h\), convex and of area \(h/3\). The middle-minus-cap perimeter is
\[
F(t)=(2-3t)\sqrt{1+h^2}-2h(1/t-1)+d(t),\qquad
d(t)=\sqrt{t^2+h^2(2/(3t)-t)^2}.
\]
It satisfies \(F(1)=\sqrt{1+h^2/9}-\sqrt{1+h^2}<0\) and \(F(2/3)=\sqrt{4+h^2}/3-h>0\) for \(h<1/\sqrt2\). Thus \(F\) vanishes at some point in the open interval. It is unique in our range: for \(t\ge2/3\), the derivative of \(d\) is at most the speed of the vector defining its norm, at most \(\sqrt{1+(5h/2)^2}\). Also \(2h/t^2\le(9/2)h\). Their sum is strictly below \(3L\) when \(h\le1/30\), so \(F'(t)<0\). By Sections 2 and 3, every fair tripartition has exactly this form, up to relabeling its pieces. This finishes the explicit result.
