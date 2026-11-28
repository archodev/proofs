# Largest-area circular segments are never longest in a triangle

**Source:** [Original problem](https://mathoverflow.net/questions/463403/a-claim-on-the-largest-area-circular-segment-that-can-be-drawn-inside-a-planar-c?r=31).

## Exact problem and result

[R. Nandakumar, MO 463403](https://mathoverflow.net/questions/463403/a-claim-on-the-largest-area-circular-segment-that-can-be-drawn-inside-a-planar-c?r=31) asks whether the convex hull of a longest contained circular arc has largest area, whether the same holds for maximum segment perimeter (arc plus chord), and whether any special triangles satisfy either claim. It admits full disks, and a March 3, 2024 note reports tentative numerical counterevidence including the equilateral triangle, not a proof.

**Both claims fail in every nondegenerate triangle.** All three maxima are attained, but the area-maximizer set is disjoint from each of the other two maximizer sets. Thus there are no special triangle exceptions in the stated sense. For the equilateral triangle the exact global optimizers have half-arc angles π (longest arc), the unique α_P∈(π/3,π/2) satisfying α_P=cot(α_P/2) (largest perimeter), and the unique α_A∈(π/2,π) satisfying α_A=2sinα_A (largest area). The longest arc is uniquely the full incircle.

Priority screen: the primary MathOverflow post has no answer giving an exact proof; its revision gives only tentative numerical evidence and explicitly leaves the special-triangle question open. Targeted 2026-11-28 searches for the same circular-segment / arc-perimeter optimum and triangle coincidence found no exact prior. Isoperimetry within an equilateral triangle for general curves with several circular arcs is a different optimization. No absolute priority claim.

## 1. Weighted support formula for any triangle

Let T have positive area Δ, outward unit side normals n_i, side lengths a_i, supporting equations n_i·x≤b_i. Then ∑_i a_i n_i=0 (rotate the closed directed boundary-edge vectors), and ∑_i a_i b_i=2Δ (sum the oriented triangle areas, using an interior origin if preferred). For a fixed compact shape K with support h_K and scale R, the translated copy x+RK is feasible exactly when
R∑_i a_i h_K(n_i)≤2Δ.
Necessity follows by taking the weighted sum of the three supporting inequalities. For sufficiency at equality, the affine system n_i·x=b_i−Rh_K(n_i) is consistent: the normals span the plane, their unique row dependence is the positive vector (a_i), and the right-hand side satisfies it. For smaller R, choose the tight solution for the desired direction after allowing one constraint a nonnegative slack to get the same consistency; equivalently apply the same rank argument to n_i·x=b_i−Rh_K(n_i)−t with common nonnegative slack t. The maximum scale is thus (R=2Δ/F), where (F=∑a_i h_K(n_i)>0) if K has positive area. Positivity follows because K contains some positive disk, whose support sum is its radius times ∑a_i.

The segment of circle radius one with angular bisector unit direction u and half-arc sweep 0<α≤π is the convex hull of all unit directions within angle α of u. Let d_i∈[0,π] be the angle between n_i and u. Its support at n_i is cos((d_i−α)_+), since the closest available arc direction maximizes the dot product. For fixed u write

F(α)=∑ a_i cos((d_i−α)_+),   R(α)=2Δ/F(α).

This F is continuously differentiable in α even at each threshold α=d_i (the one-sided derivatives there are both zero); it is positive for α>0. The largest scale is required for every optimizer because each of the metrics is strictly increasing in R for a fixed positive α. The three metric values, evaluated at any feasible R, are

L=2αR,    P=2(α+sinα)R,    A=(α−sinα cosα)R².

At α=π these include the disk (zero-length chord).

The maxima exist. Write a for the longest side, the triangle diameter. Because chord length 2R sinα≤a, as α→0 the limsups of L and P are at most a and 2a, and A→0 (its shape factor after fixing chord is O(α)). Conversely the actual longest side can be the chord of a small nonzero inward arc: choose α smaller than both incident host angles and use the endpoint tangent rays, or apply the weighted support formula with chord normal outward along that side. This gives L=a α/sinα>a and P=a(1+α/sinα)>2a. The incircle yields positive area. For α bounded away from zero the support formulas are continuous on a compact angle-orientation parameter space and F is strictly positive, so maxima are attained away from α=0. A useful explicit bound for the circle chord in a triangle of longest side a is retained by these formulas throughout.

## 2. No coincidences in any nondegenerate triangle

First exclude α=π from area optimization. At α=π a maximal-scale disk is the incircle. Choose u opposite to any side normal of weight a_i, so one d_i=π and the other two are below π. For α=π−ε sufficiently close to π, the other normals are within the retained arc. Thus F falls from P_T=∑a_i to P_T−a_i(1−cosε), so the scale factor grows by a positive order-ε² amount. The unit-radius segment area is π−ε+sinε cosε=π+O(ε³), decreasing only at order ε³. The resulting physical area is strictly larger than the incircle's for all sufficiently small positive ε. More explicitly its area divided by incircle area is (1+(a_i/P_T) ε²+O(ε³)).

Suppose one nondegenerate proper segment maximizes two objectives. Its α is in (0,π), so at its fixed orientation the two differentiable objective functions must both be stationary when R=R(α). This uses only a one-variable variation within feasible maximal translations and is unaffected by competing global orientations.

Write a'=α−sinα cosα (positive). The stationarity equations prescribe respectively

- for L: −R'/R=1/α;
- for P: −R'/R=(1+cosα)/(α+sinα);
- for A: −R'/R=sin²α/a'.

A common perimeter/area stationary value would satisfy
((1+cosα)(α−sinα cosα)−(α+sinα)sin²α=(1+cosα)(α cosα−sinα)=0).
For 0<α<π the first factor is positive, and αcosα−sinα is strictly negative (differentiate: −α sinα<0, starts at zero). Thus a common maximum is impossible.

A common arc/area stationary value would satisfy
((α−sinα cosα)−αsin²α=cosα(αcosα−sinα)=0).
The only possibility is α=π/2. Now hold the same orientation and vary α to the right of π/2. On [π/2,π], each support term cos((d_i−α)_+) is concave (the uncovered gaps lie in [0,π/2], its second derivative there is −cos of that gap, and derivatives match at d_i). Consequently the L derivative numerator (F−αF') is nondecreasing there. At a putative stationary α=π/2, one has (F'=F/α>0), so at least one normal is outside the retained semicircle. Just right of π/2 that term has strictly negative second derivative (the uncovered gap is positive but strictly less than π/2), yielding strict increase in (F−αF') and hence strict increase of L from the semicircle. Thus it cannot maximize L.

This excludes every proposed common optimum including full disks and shows there are no “special triangles.” It does not require differentiating an optimum over orientations.

## 3. Exact quantitative global equilateral optima

Normalize inradius to one and put b=π/3. The three normals are equally spaced, so dihedral symmetry lets the angle θ between u and the nearest chosen normal vary in [0,b]. The ordered distances are θ,2b−θ,2b+θ. The weighted side normalization cancels, so the maximum R equals 3 divided by the minimum unweighted support sum. At fixed α, this minimum is attained at θ=b and is

(S(α)=\begin{cases}\sqrt3\sinα,&0<α≤b,\\2−\cosα,&b≤α≤π.\end{cases})

Here is the orientation check. If no normals are in the retained arc, the sum is
cos(θ−α)+2cos(2b−α)cosθ = 2sinα cos(θ−π/6), at least √3 sinα. If exactly the first is in the arc, the sum is 1+2cos(2b−α)cosθ. For α≤π/6 its minimum over that piece occurs at θ=0, giving 1−cosα+√3 sinα≥√3 sinα. For π/6<α<b it instead decreases until θ=α, where it agrees with the previous no-normal formula. For α≥b it decreases through the first-normal piece to the next piece as θ increases. In the two-normal piece the sum is 2+cos(2b+θ−α), which is decreasing in θ there; in the all-three piece it equals three. These cases prove the stated minimum. At θ=b the distances are b,b,π, immediately yielding the formula.

It follows that the global objective over α on its two pieces uses R=3/S(α). On (0,b] the arc and perimeter expressions (2√3 α/sinα) and (2√3(α/sinα+1)) are increasing, since sinα−αcosα>0. The area (3(α−sinα cosα)/sin²α) likewise increases there: its derivative has the sign of (1−α cotα).

For α≥b the arc is (6α/(2−cosα)). On [b,π/2] its strict bound L<2π follows by α≤π/2 and (2−cosα≥3/2), with unequal equality locations. On [π/2,π], (2−cosα−3α/π) is concave, strictly positive at π/2 and zero at π, so L<2π except at the disk. The α≤b branch reaches only 4π/3. Consequently the full unit incircle is the unique longest arc.

The perimeter on α≥b is (6(α+sinα)/(2−cosα)); its derivative sign is that of (1+cosα−αsinα), equivalently (cot(α/2)−α) in the open interval. This function is strictly decreasing, positive at b and negative at π/2. Thus there is a unique maximal angle α_P in (π/3,π/2). The area on this branch is (9(α−sinα cosα)/(2−cosα)^2); its derivative sign is that of (2sinα−α), positive on [b,π/2] and strictly decreasing from positive to negative on [π/2,π]. Thus the unique area-optimal angle α_A∈(π/2,π) solves α_A=2sinα_A. All these are global extrema, not comparisons among merely convenient candidate arcs.

In particular a feasible half-disk with α=π/2 has radius 3/2 and area 9π/8, exceeding the unique longest arc's area π. It also exceeds the area of every perimeter maximizer, since the area on this optimized branch is strictly increasing from α_P to π/2. The formulas above yield exact objective gaps (roots defined by unique monotone equations).

## 4. Additional geometric fact for the major-segment family

For any triangle and fixed α≥π/2, an optimal orientation can be chosen with the chord parallel to the longest host side. Set η=π−α≤π/2 and describe orientation by the outward chord normal m=−u. For δ_i=angle(m,n_i), minimizing F is the same as maximizing (sum a_i[1−cos((η−δ_i)_+)]). Between successive normals in orientation space every nonzero summand is convex in the orientation angle (its nonzero argument lies in [0,π/2]); cusps from wraparound at antipodes have value locally zero. Therefore a maximum is at one of the side normals.

For a nonobtuse triangle no other side normal lies within η of a given normal; plainly choose the longest side. For an obtuse triangle only the two short-side normals can be close, separated by δ∈(0,π/2). Let their weights be b,c and the long-side weight a. At m=n_b the deficit is at most b(1−cosη)+c(1−cos((η−δ)_+)). If η>δ, the ratio of its second shape factor to (1−cosη) is at most (1−sinδ): write it as the squared ratio of half-angle sines, monotone increasing with η, and evaluate at η=π/2. This ratio is ≤cosδ, and (a≥b+c cosδ) follows by the law of cosines for the obtuse angle π−δ. Thus this weighted deficit is at most a(1−cosη), achieved by the longest-side normal. The other short side is analogous. So the optimal denominator for major segments is ((b+c)−a cosα). This additional fact is not needed for the no-coincidence theorem.
