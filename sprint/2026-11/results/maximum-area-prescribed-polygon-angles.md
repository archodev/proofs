# MO489097 angle version: maximum area at fixed diameter or longest side

**Primary:** N. R. Nandakumar, [Forming the polygon of max area given edge lengths in random order](https://mathoverflow.net/questions/489097/forming-the-polygon-of-max-area-given-edge-lengths-in-random-order), Mar. 9, 2025. Canonical line 34 asks the distinct version with a prescribed multiset of exterior angles and diameter or longest side normalized to one; the final comment explicitly leaves this variant open. The posted cyclic-polygon answer addresses prescribed side lengths only, and the later observation on cyclic quadrilaterals does not answer the angle optimization. Exact-ID and scoped public searches found no later answer. The area-form geometry itself is known (Bavard–Ghys; see [Fillastre, arXiv:math/0308187](https://arxiv.org/abs/math/0308187)); [Efrat et al., arXiv:2008.10192](https://arxiv.org/abs/2008.10192) study angle realization/crossing minimization, not the diameter- or longest-side-constrained area objective here. Prior unconstrained biggest-small-polygon results do not have fixed prescribed angles. Private result; no claim of exhaustive worldwide priority.

**Conclusions.** For each fixed cyclic order of strict convex turns, an explicit second-order cone program obtains the unique relaxed optimum and identifies exact attainment by checking whether any edge collapsed. Enumerate the orders and compare their optimal values to solve both normalizations for the unordered problem. There need not be a global maximizer, even with four angles and every ordering allowed: for exterior angles {30°,30°,150°,150°} and diameter 1, the supremum is 1/(4√3) and is not attained. The same multiset under longest side 1 does attain an optimum of 1/2. Furthermore an actual diameter-one optimum can be noncyclic even though no rearrangement makes the angles cyclic.

## Fixed cyclic order: convex objective and exact attainment criterion

Given the positive turns β_i∈(0,π) with total 2π in a cyclic order, assign consecutive unit edge directions u_i with these gaps on the unit circle. Fix u_1=(1,0) and the first vertex at the origin to remove rotations/translations. Let the vector of lengths be l=(l_i). Necessarily

    l_i≥0,   ∑l_i u_i=0,   v_i(l)=∑_{j<i}l_j u_j.

For all strict l_i>0 satisfying closure, the vertices form a strictly convex polygon with exactly the prescribed directions. Indeed, for a fixed edge direction u_i, the determinants det(u_i,u_j) over the subsequent directions first have nonnegative and then nonpositive signs, and there is strictly positive immediate successor and strictly negative immediate predecessor by gaps in (0,π). Their length-weighted sum vanishes by closure. Hence every nonincident vertex lies strictly to the left of the supporting directed edge, since every intermediate partial sum is strictly positive. This holds on each side and proves strict convexity and simplicity. An all-positive closure vector l^0 is supplied by the polygon of tangent lines to the unit disk with these outward normals, whose ith edge length is tan(β_previous/2)+tan(β_next/2)>0. Nonnegative length vectors in the closure subspace are genuine limits of positive ones by adding a tiny multiple of l^0; their (possibly degenerate) convex hulls retain the labeled vertex sums above. Denote the anchored hull P(l).

The diameter condition is ||v_i−v_j||≤1 for all i,j, a set of second-order cone constraints. A convex-hull diameter is the greatest distance among its generating points because a norm of a difference of convex combinations is bounded by the largest distance. The longest-side condition is simply l_i≤1 for all i. Under either set of constraints the relaxed domain is compact (every l_i≤1, even under the diameter condition) and convex. An all-positive strictly feasible vector is obtained by sufficiently scaling down l^0. The genuine positive feasible set is dense in the relaxed domain by taking convex combinations with that vector. Thus the supremum over proper polygons is exactly the relaxed maximum.

The area is the homogeneous quadratic expression

    Q(l) = (1/2)∑_{j<i} l_j l_i det(u_j,u_i).

This is shoelace by substituting the cumulative edge sums. Also P(l+l')=P(l)+P(l') (Minkowski) for nonnegative closure lengths: within each consecutive normal cone the support vertex has the same index and adds; check first for positive lengths, then by continuity for zero cases. Thus by the planar Brunn–Minkowski inequality sqrt(Q) is concave on this cone. Its relaxed maximizer in either norm constraint is unique: the area is positive by the positive template; if there were two distinct optimizers, their midpoint would be an optimizer, equality in Brunn–Minkowski would force the positive-area hulls to be homothetic, and equal area would make them translates. The edge-length vectors of these fixed-normal polygons are then identical, including zero lengths for any absent directions. This proves uniqueness in l. At this optimizer the length bound or diameter bound saturates, since a positive-area polygon can otherwise be dilated. The same supremum under an equality normalization follows by scaling any positive feasible approximation up to saturation if needed. Hence for an order the unique relaxed maximizer is a genuine optimizer iff every l_i>0. Over the finite list of cyclic orders, choose the largest relaxed value, then inspect just the tied optimal orders: a genuine global maximizer exists iff at least one of them has no zero length, and all such orders/length vectors are returned. This gives an exact characterization even if the supremum is not attained.

### An explicit second-order cone program (not a heuristic)

The known Lorentz signature of the area form can also be seen directly here. Let L=ker(l↦∑l_i u_i), dimension n−2, let B be the polarization of Q, and use all-positive l^0. For any nonzero x∈L with B(l^0,x)=0, both l^0±εx have positive lengths for small ε. Concavity of sqrt(Q) gives Q(x)≤0 because

    Q(l^0±εx)=Q(l^0)+ε²Q(x).

If Q(x)=0, equality in Brunn–Minkowski with equal area would give equal length vectors, impossible. Therefore Q is negative definite on the B-orthogonal complement of l^0 and positive on its span. In dimension n=3 the negative space is empty.

Define on L

    λ(l)=B(l,l^0)/√Q(l^0),
    w(l)=l−l^0 B(l,l^0)/Q(l^0).

Then Q(l)=λ(l)²−||Cw(l)||², where C is any square-root factor of the positive form −Q on the complement. Also λ(l)≥0 for nonnegative closure lengths: P(l^0+t l)=P(l^0)+tP(l) contains a translate of P(l^0) for t≥0, and differentiating its area at 0 gives 2B(l^0,l)≥0. Thus maximize a scalar s≥0 subject to the above linear/diameter constraints and

    ||(s,Cw(l))|| ≤ λ(l).

At optimum s=√Q(l). This is an SOCP with n length variables and O(n²) size for diameter, O(n) for longest side, for each fixed order. Permutation enumeration can be factorial; no joint polynomial bound is claimed. For exact algebraic direction data (e.g. rational degree angles), exact values, edge signs and equality of order optima are decidable by real-algebraic methods: work directly with the rational/algebraic quadratic Q, closure, and quadratic diameter inequalities, introduce a scalar objective value and eliminate the length variables, then recover witnesses by algebraic sampling. This exact fallback does not rely on numerical SOCP ties or distinguishing tiny lengths. For arbitrary exact real directions the same criterion is mathematical and can be expressed by parameterized real quantifier elimination with the direction coordinates as parameters. Evaluating such conditions in an algorithm presumes exact sign access, or algebraic representation as above.

If the angle-version wording is extended to prescribed *signed* turns with reflex vertices allowed, this convex program need not apply. An independent exact semialgebraic algorithm still applies: fix each direction sequence by its ordered signed turns, use l_i>0 and the closure and normalization constraints above, additionally forbid nonincident segments from sharing any point (and incident ones from sharing anything other than their common endpoint). These conditions are finite real formulas using parameters s,t∈[0,1] and equality of affine segment points. The actual area is the absolute shoelace value; encode its nonnegative value with a two-sign disjunction. By quantifier elimination the union over the finite orders of achievable area sets is semialgebraic, determine whether empty, determine its exact supremum and whether included, and sample a polygon when included. Both normalizations bound the area (for longest side 1, all vertices are within n of the anchor). This extension does not presume convexity or that the closure of the simple locus consists of all weak chains. It is not the efficient per-order SOCP for positive turns.

## Exact all-order nonattainment example

Take exterior angle multiset {30°,30°,150°,150°}. Up to cyclic shift/reflection there are just two orders.

* **The 30° turns are adjacent.** Orient consecutive unit edges at 0°,30°,60°,210°. Let B_1,B_2 bound the short side of length l_2 at 30°. Their neighboring support lines (directions 0°,60°) intersect at a point V beyond B_1 along 0° and behind B_2 along 60°, since u_2=(u_1+u_3)/√3 and V=B_1+(l_2/√3)u_1=B_2−(l_2/√3)u_3. Consequently the quadrilateral is exactly the result of clipping the 120° apex of a triangle with angles 30°,30°,120°, keeping the whole opposite base. That base is its longest side and diameter as well as the triangle diameter. Normalize it to length 1. Up to rigid motion the quadrilaterals have vertices
      (−1/2,0), (1/2,0), (t/2,(1−t)/(2√3)), (−t/2,(1−t)/(2√3)), 0<t<1.
  Thus their area is (1−t²)/(4√3), strictly less than the triangular limit 1/(4√3) but approaching it.

* **The turns alternate.** Opposite directions are antipodal, so every realization is a parallelogram with acute angle 30°. For lengths a,b its area is ab/2 and long diagonal squared is a²+b²+√3 ab. At diameter 1, maximize ab ≤1/(2+√3) by a²+b²≥2ab, with equality at a=b. The area is at most 1/(4+2√3)<1/(4√3).

The global diameter-normalized supremum over every order is therefore exactly 1/(4√3) and is unattained. For longest side 1 the adjacent-turn analysis is unchanged. The alternating order reaches area 1/2 at a=b=1, which beats every adjacent-turn realization. This independently exhibits genuine order dependence and a difference between the two requested normalizations.

## Exact attained witness with no cyclic ordering

Let A=(0,0), B=(2,0), C=(3,2), D=(0,3). The four boundary turns are strictly positive (direct determinants). The diagonals AC and BD are perpendicular and have common squared length 13, while side squared lengths are 4,5,10,9. Thus scale by 1/√13 for diameter 1. Area is 1/2 by the orthogonal diagonal formula; this attains the universal upper bound for every diameter-one convex quadrilateral, since each diagonal is at most one and sin of their angle at most one.

No two of its four exterior angles sum to 180°. An adjacent pair summing to 180° would make two opposite edges parallel, but AB is not parallel to CD and BC is not parallel to DA. And an opposite complementary pair would make this very quadrilateral cyclic; angle A is 90° whereas angle C is not (the dot product of consecutive direction vectors (1,2) and (−3,1) is −1). Any cyclic convex quadrilateral must have a complementary pair, so no ordering of this angle multiset can be cyclic. This shows the attained optimal example is not explained by a cyclic construction even if order may be chosen.
