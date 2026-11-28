# The widest hexagon in a diameter-one disk

**Primary source:** [Original problem](https://www.impan.pl/shop/en/publication/transaction/download/product/92128).

**Verified scope:** Exact width (1/2+x/2−x²)√(2+2x), x=(√145−5)/20, global upper and cyclic equality; the matching construction is credited.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Lassak's widest hexagon in a disk

**Complete proof of the explicitly predicted value.** Source Marek Lassak, *Approximation of convex bodies by polytopes with respect to minimal width and diameter*, Colloquium Mathematicum 149(1), 21–32 (2017), DOI https://doi.org/10.4064/cm6856-7-2016; publisher PDF https://www.impan.pl/shop/en/publication/transaction/download/product/92128 §1 p.24. The author gives a concrete inscribed hexagon of normalized width above .9078 and expects this width to be the exact λ₆(D), where D is the disk of diameter one. Search by exact .90786, α and √145, author/title/DOI, "widest hexagon inscribed disk", and math registries located the original statement and close neighboring problems, no later exact proof. The lower construction and its continuous family are his; the uniform upper is the new part. This is distinct from unrestricted diameter-one hexagon problems and inherits the centrally symmetric convex-body ratio by the exact Gritzmann–Lassak theorem quoted there.

## 1. Reduction and the high-width threshold

Use a radius-one circle and divide every width by 2, retaining the source's diameter-one normalization. By radial extension from a point in the interior of a polygon, replacing each vertex by the intersection of its outward ray with the circle can only enlarge the polygon: the center of the rays stays in their convex hull, by rescaling its old barycentric weights by the reciprocal ray stretch. Add further distinct boundary vertices if the old polygon has fewer than six. Degenerate sets have zero width. Thus it suffices to consider cyclic hexagons.

For a nondegenerate polygon the minimal width is the minimum over perpendiculars to its edges: between successive support changes, the width is a positive sinusoid with second derivative minus itself, so cannot have an interior minimum. Let a_0,…,a_5 be the positive half-gaps of the cyclic vertex angles, with sum π. An edge's outward supporting line is at signed distance cos a_i from the circle center in radius-one coordinates, and the directional width divided by 2 is at most (1+cos a_i)/2. Hence any normalized width greater than t₀=(1+cos(π/5))/2 forces all a_i<π/5. Our candidate will be shown strictly greater than t₀, so there is no loss applying the following argument only to this case.

## 2. Opposite edges and Jensen

When all half-gaps are <π/5, the antipodal point of the midpoint angle of edge i lies in the opposite edge's angular gap i+3. In fact the angular distance forward to vertex i+3 is a_i+2a_(i+1)+2a_(i+2)<π, and symmetrically the backward distance to vertex i+4 is a_i+2a_(i−1)+2a_(i−2)<π. Only the endpoints of gap i+3 can therefore be closest in angular distance to that antipode and thus furnish the farthest vertex from edge i.

For i=0,1,2 put
    s_i=(a_i+a_(i+3))/2,   v_i=(a_i−a_(i+3))/2,
using anti-periodicity v_(i+3)=−v_i. Define k_i=|v_(i+1)+v_(i+2)| and U_i=|v_i|+k_i. The angular offset between the midpoint of gap i+3 and the antipode of the midpoint of gap i is 2(v_(i+1)+v_(i+2)), by subtracting the two midpoint angles and using Σ_{i=0}^5 a_i=π. The two closest-antipode distances for oppositely indexed edges are therefore a_(i+3)−2k_i and a_i−2k_i. They are nonnegative, so s_i≥|v_i|+2k_i. The two normalized widths are
    (cos(s_i+v_i)+cos(s_i−v_i−2k_i))/2,
    (cos(s_i−v_i)+cos(s_i+v_i−2k_i))/2.
Their smaller value is exactly W_i=cos(s_i−k_i) cos(U_i) by the two cosine sum identities and the fact cosine decreases with absolute angle in the relevant interval. In particular the overall minimum width is min_i W_i.

Write bars for means over the three opposite pairs. The sum triangle inequality yields Σ k_i≤2Σ |v_i|, so bar(k)≤(2/3)bar(U). And s_i≥U_i gives 0≤bar(U)≤π/6. By concavity of log cos and the arithmetic fact min ≤ geometric mean,
    min_i W_i ≤ cos(π/6−bar(k)) cos(bar(U))
              ≤ F(bar(U)), where F(U)=cos(π/6−2U/3) cos U.
All cosine comparisons are in [0,π/2), since 0≤π/6−2U/3≤π/6.

## 3. Maximize the one-variable expression and attain it exactly

The derivative of log F is (2/3)tan(π/6−2U/3)−tan U, strictly decreasing. It is positive at 0 and negative at U₀=π/10, where the two tangent arguments coincide. Thus there is a unique maximizing U_*∈(0,π/10), and F(U_*)>F(π/10)=cos²(π/10)=(1+cos(π/5))/2=t₀, rigorously justifying the high-width threshold.

Let α=(π+2U_*)/3, so B=π/2−α=π/6−2U_*/3, and the stationarity equation is 2cot α=−3cot(3α/2). Put x=cos α. Multiplying the equation by sin(α/2) cos(α/2)(1+2x), using the triple-angle formulas, gives x(1+2x)+(3/2)(1+x)(2x−1)=0, or 10x²+5x−3=0. Its positive root is x=(√145−5)/20. Finally
    F(U_*)=sin α·sin(3α/2)=(1/2+x/2−x²)√(2+2x),
the printed conjectural value. All trigonometric denominators in this calculation are nonzero because π/3<α<2π/5.

Take the six half-gaps (A,A,B,B,A,A) with A=α/2. Every gap is <π/5, since A∈(π/6,π/5) and B<π/6. We have A−B=U_* and v=(U_*/2,0,−U_*/2), k=(U_*/2,U_*,U_*/2). Each U_i=U_* and each s_i−k_i=B, so the three pair minima equal F(U_*). This is precisely the published hexagon with vertex angles 0,α,2α,π,2π−2α,2π−α.

## 4. Cyclic equality, as described in the paper

Equality requires equality in the strict cases of the two log-cos Jensen applications, so all U_i=U_* and all s_i−k_i=B, and also equality in Σ k_i≤2Σ |v_i|. The latter forces v_1v_2≥0, v_0v_1≥0 and v_0v_2≤0, hence at least one v_i=0. By cyclic rotation and half-turn relabeling, take v=(t,0,−r) with t,r≥0, t+r=U_*. Then k=(r,t+r,t); using the equality formulas gives the half-gaps
    (A,A,B+t−r,B−t+r,A,A).
Conversely all these attain. The variable gaps are positive because B>U_* (from U_*<π/10) and no more than A. Equivalently, after fixing the five equally angled consecutive vertices, the sixth angle can vary between 2π−3α and 3α as the source already proposed. This classification claims all cyclic extremizers; the value theorem covers all contained hexagons, and does not require a noncyclic equality classification. One solved result, no extra count for this equality description.

## Addendum: exact formula for every even number of vertices (one general theorem)

The same binary antipodal reduction proves, for every m≥2,
    λ_(2m)(D) = max_{0≤U≤π/(2m)} cos(π/(2m)−((m−1)/m)U) cos U.
This includes the separately posed n=4 and n=6 source cases, exactly recovers the n=8 numerical candidate, and gives a general even answer. The m≥4 general cases and individual values are not counted as separate results merely because the original paper computed a numerical lower bound for n=8.

Indeed, put A0=π/(2m−1), β=π/(2m), c=(m−1)/m. A normalized width above (1+cos A0)/2 forces every half-gap <A0 via (1+cos a_i)/2. The antipodal midpoint of edge i then lies in gap i+m, since angular distance from its midpoint to vertex i+m is the sum of one a_i and twice the next m−1 half-gaps and therefore <(2m−1)A0=π; the symmetric backward bound reaches its other endpoint. With s_i=(a_i+a_(i+m))/2, v_i=(a_i−a_(i+m))/2, v_(i+m)=−v_i, set k_i=|Σ_(j=1)^(m−1) v_(i+j)|, U_i=|v_i|+k_i. The opposite midpoint angle calculation, cosine-sum factorization, and positivity are exactly as for m=3: paired minimum W_i=cos(s_i−k_i)cos U_i and s_i≥|v_i|+2k_i. The triangle inequality summed over i gives Σk_i≤(m−1)Σ|v_i| (each magnitude occurs precisely m−1 times), so bar(k)≤c bar(U), and bar(s)=β. Apply log-cos Jensen and compare cosines as above to obtain min W_i≤F_m(bar(U)) for F_m(U)=cos(β−cU)cos U, with 0≤bar(U)≤β.

Log F_m is strictly concave, has positive derivative at 0, and negative derivative (c−1)tan U₀ at U₀=A0/2 because β−cU₀=U₀. Its unique maximizer U_* is in (0,U₀), hence maximum strictly exceeds F_m(U₀)=cos²(A0/2)=(1+cos A0)/2. This justifies the high-width restriction for every m. Put B=β−cU_* and A=B+U_*=(π/2+U_*)/m<A0. Since B>U_* and (m−1)A+B=π/2, use the pattern of half-gaps
    (A repeated m−1 times, B, B, A repeated m−1 times).
Its v pattern is (t,0,…,0,−t), with t=U_*/2 and k=(t,2t,…,2t,t), so all U_i=U_* and s_i−k_i=B. The computed maximum is therefore attained. For n=8 it is approximately 0.95142783996413, with four-step vertex angle increment 2A≈50.4316422314°, matching the source's rounded .95143 and 50.432°.

Optional cyclic equality for all m: strict Jensen forces all U_i=U_* and s_i−k_i=B; every triangle inequality inside k_i is equality. In the anti-periodic v list, a window of length m−1 must have all its nonzero entries of the same sign. Two nonzero indices separated by d with 2≤d≤m−2 would occur both in an ordinary and in a sign-flipped window (because both d and m−d are ≤m−2), which is impossible. Thus for m≥4 at most two nonzero indices occur and they are cyclically adjacent. For m=3 the three pairwise sign constraints contradict three nonzeros, as shown above, and m=2 is immediate. Relabel to v=(t,0,…,0,−r) with t,r≥0; adjacent indices across the anti-period boundary must have opposite signs, or rotate to put them across it. Then t+r=U_* and the full family of half-gaps is
    (A repeated m−1 times, B+t−r, B−t+r, A repeated m−1 times).
All such gaps are strictly between 0 and A0, and the same formulas show they attain.
