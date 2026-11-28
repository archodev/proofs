# The corrected common branch invariant for mirror Markov polynomials

**Primary source:** [original statement](https://arxiv.org/html/2602.14802#S6).

**Scope:** Conj. 6.1: literal printed branch identity fails because of a sign; proof constructs a common nonnegative integral branch polynomial and proves the corrected substantive relation.

Source: Bittmann–Jouteur–Kantarcı Oğuz–Molander–Yıldırım, [A mirror deformation of Markov numbers, arXiv:2602.14802, §§4–6](https://arxiv.org/html/2602.14802#S6). Conjecture 6.1 as printed is false. Its substantive intended result does hold: there is one nonnegative integer polynomial for the two branches of every fixed Markov-number occurrence, specializing to that number, and giving exactly [3]_q after correction of the two numerator exponents. No assertion about assigning the same polynomial to hypothetical distinct occurrences with one classical numerical value is needed.

## 1. Exact sign error and correction

Write f*=f(q⁻¹), D_f=deg f, tilde f=q^{D_f}f*, and capital F=ff*. Use σ=+1 on blue mutations and −1 on red, exactly as Definitions 4.1–4.2. The conjecture labels its sign ε=−σ. A fixed occurrence m≥5 lies in the first slot of each fixed-color tail; both such tails are reached by turning right from the second slot and then going left forever, preserving the color. The genuine triples along either tail are (m,p_{n−1},p_n). It is enough to use these triples, independently of the awkward printed initial convention p₀=m.

Every source triple (u,v,w) in the subtree of (1,2,5) has D_w=D_u+D_v+1. Indeed this holds at the seed with degrees 0,1,2, and follows at each mutation from D_new=2D_w−D_mutated. The latter follows from the source exchange and the fact that the degrees of u,v are strictly below D_w and constants and leading coefficients are positive (established by the ordinary-cluster unfolding in the prior positivity note, or infer their noncancellation at extremes by the same positive exchange). Thus D_{p_n}−D_{p_{n−1}}=h=D_m+1 on a fixed tail.

Let x=P_{n−1}, y=P_n, z=P_{n+1}, and M=mm*. The exchange formulas give
    p_{n+1}p_{n−1}* = q^h(y+q^σM),   xz=(y+qM)(y+q⁻¹M).
For S_n^τ=M+q^τ y+q^−τ x, where τ=±1, direct multiplication gives
    S_{n+1}^τ = (y+q^τ M) S_n^τ / x.
Consequently if the monomial prefactor q^d grows by a factor q^h at each step, as does the printed d=D_{p_{n+1}}+ε, the ratio of consecutive functions before any fixed a denominator is
    (y+q^τM)/(y+q^σM).
It is one exactly for τ=σ, not for the printed τ=ε=−σ.

Explicit example: the red tail for ℓ=5 includes the actual triples (5,13,194) and (5,194,2897), reached from (1,2,5) by L, R, then L. Here m₅=1+2q+2q² and m₁₃=2+4q+5q²+2q³; m₁₉₄=q³(q⁻¹M₅+M₁₃). At q=2, M₅=65/2, M₁₃=253 and M₁₉₄=171243/2. The printed consecutive numerator/denominator ratio is 342746/342551≠1. This disproves the literal assertion regardless of a₅.

A natural correct normalization is
    J_m = q^{D_{p_n}−σ}(M+q^σP_n+q^−σP_{n−1})/(p_np_{n−1}),
    a_m = J_m/[3]_q,  [3]_q=1+q+q².
If keeping the printed d and ε, simply interchange q^{d+ε} and q^{d−ε} in the numerator and take the denominator polynomial q^h a_m. It works on both branches, has nonnegative coefficients and specializes to ℓ.

## 2. Common integral polynomial, specialization and degree

The ratio identity above proves J_m independent of n. It is the same on both branches. At the occurrence (u,v,m), where m is created with sign δ and U=uu*, V=vv*, one has
    J_m = q^{D_m}(M+q⁻δ U+q^δ V)/(uv).                 (A)
For example take the first left child (u,m,c), with c v*=q^{D_m−D_v+δ}(U+q⁻δ M). Its continuing fixed branch has σ=−δ; the expression q^{D_c+δ}(M+q⁻δ C+q^δ U)/(cu) already has its stable value because the next step exchanges u with the exactly correct sign and D-step h. Apply the factor identity of §1 to the pair U,V to divide that sum by U+q⁻δ M. Remaining prefactor is q^{D_c−D_m+D_v}=q^{D_m}, as D_c=D_u+D_m+1 and D_m=D_u+D_v+1. The other branch gives the same expression by swapping u and v and negating δ.

The reciprocal exchange also gives
    J_m=(tilde p_{n+1}+q^{h−2σ} tilde p_{n−1})/p_n.
If any irreducible of Z[q,q⁻¹] occurs in a denominator of J_m, it divides every tail p_n, and then divides M by the exchange. It thus divides all three squared coordinates of a triple. This propagates to all preceding triples by additive Vieta (paper Eq. (1)), back to (1,1,1), impossible. Therefore J_m is an integral Laurent polynomial. For large n, q^σ P_n supplies both strict extremes of the parenthesized expression defining J_m since h≥3 and D_{p_n} grows. The extremes after prefactor are 0 and 2D_{p_n}; subtract the extremes of p_np_{n−1} to see J_m is a polynomial with minimum exponent zero and degree h.

At a primitive cube root ζ, all squared coordinates are 1: the additive Vieta update at ζ+ζ⁻¹=−1 preserves (1,1,1). Hence all p_n(ζ) are nonzero and the numerator of J_m vanishes there. The monic [3]_q divides J_m over Z[q]. The resulting a_m has degree h−2=D_m−1, nonzero constant, and a_m(1)=m(1) by the ordinary Markov equation. At ℓ=5,13,29 the normalized polynomials are respectively 2+3q, 4+6q+3q² and 6+12q+8q²+3q³. A supplementary check is a_m a_m*=(3M+q+q⁻¹−2)/(1+q+q⁻¹), obtained by multiplying the conjugate J expressions and using the source squared Markov equation.

## 3. The exact linear exchange for r=a/m

Put r_m=a_m/m, and for the two small boundary factors use a₁=q⁻¹ and a₂=2 (only auxiliary values in the recurrence). These agree with the same normalization J=q^{D_{p_n}−σ}S/(p_np_{n−1}) on their fixed branches by source Theorems 5.3 and 5.8: the first gives q⁻¹[3]_q and the second 2[3]_q. If a mutation retains u and w, where w is the old maximum, and has sign σ, the exact relation is
    r_new = (W r_w+q^σ U r_u)/(W+q^σ U).              (B)
Here U=uu* and W=ww*. To check a left mutation from (u,v,w) of sign δ=σ, use X=U,Y=V,Z=W,T=P_new. Then YT=(Z+q^δ X)(Z+q⁻δ X). By (A) at the new seed and its exchange,
    (Z+q^δ X)r_new
      = [q^{D_w}/([3]_q u v w)](YT+q⁻δ XY+q^δ YZ).
Subtract Z r_w, computed by (A) at the old seed, to leave
    [q^{D_w}/([3]_q u v w)] X(X+q^δ Z+q⁻δ Y)
      = q^δ X r_u,
where the last equality uses the fixed-u branch invariant at (u,v,w). For a right mutation exchange the names u,v and negate δ. The fixed-v branch invariant at the old triple is read with next sign −δ (the right edge turns it into the first slot), so the same verification applies. This proves (B) on every binary descendant.

## 4. Positive realization of this linear recurrence

We describe an ordinary polygon Ptolemy construction. This proves coefficientwise positivity, which does not follow merely from [3]_q-divisibility.

### (a) Local lifts and monomial gauge

Use the standard tetrahedral triangulation of the four-punctured sphere, the quotient of the integer grid by translations by 2Z² and the central half-turn; coordinates below refer to the resulting pillowcase cover. Triangulate the grid by horizontal H, vertical V, and rising diagonal D edges; their two projected arcs per direction are opposite tetrahedral edges. The triangle quiver has directed groups H→V→D→H (choose the compatible orientation). Initial plus slots in the three opposite pairs are the arcs incident to the marked vertex O represented by (0,0), and minus slots are the other arcs. Give the initial frozen row exponents −1 on plus and +1 on minus, and initial normalized mutable values 1.

As in the ordinary cluster unfolding for mirror positivity, scalar mutations at opposite edges commute, reverse the three-group orientation, and exchange the origin incidence of the two mutated slots: the new plus arc is the mutation of the old minus arc. Each new diagonal has the endpoints of the former opposite edge. The elementary gauge for this unfolding can be seen by writing normalized values in the two slots as q^{λ_i^+}p_i and q^{λ_i^-}p_i*, and putting P_i=λ_i^++λ_i^−. When the group orientation is j→i→k→j, the frozen row on i is (h_i−1,h_i+1) with h_i=P_k−P_j. At the old minus slot the difference between the two incoming/outgoing exchange exponents is therefore (h_i+1)+P_j−P_k=1, and at the old plus slot it is −1. Thus after pair mutation the normalized plus polynomial has numerator of the source form with σ given by which side group is incoming. The means update as h_i'=−h_i, h_j'=h_j−([-h_i−1]_++[-h_i+1]_+), h_k'=h_k+([h_i+1]_++[h_i−1]_+); extraction of the two monomials in the mutation gives P_i'=2P_k−P_i+[-h_i−1]_++[-h_i+1]_+, verifying the invariant after orientation reversal. This is also the calculation from the prior unfolding, spelled out to fix which product carries q^σ. In particular the two exchange products for the plus arc at a Farey mediant, with old maximum v and other fixed u, have relative weight exactly q^σ U/V.

For any finite calculation, work in a finite ideal polygon of the universal cover of the punctured sphere with its lifted initial triangulation. Its dual triangle graph is a tree; any finite set of relevant lifted triangles is contained in a finite connected subtree, whose union is an ideal polygon. A fixed finite sequence of the projected pair flips may be reproduced on all the lifted edges needed for the identities: the lifts at each stage commute because their triangles are disjoint; a finite ancestry neighborhood suffices for the finitely many target quadrilaterals and exchanges. Thus the local coefficient rows/variables agree with the lifted periodic calculation away from the chosen boundary, by choosing that polygon to contain the required neighborhood.

One can realize this given lifted frozen row using **coefficient-free** Ptolemy with initial edge lengths q^{g_i}, including boundary lengths. The linear map (g_i)↦(Σ_i b_{ij}g_i)_j onto diagonal rows is surjective over Q: any linear dependence of these forms must omit the diagonal of an ear, since an ear boundary side occurs only in that form with coefficient ±1; induct on the polygon after removing the ear. For the requested initial row solve for rational g_i. To verify the gauge persists at a flip k, let u_±=Σ_i[±b_{ik}]_+g_i. Extract q^{min(u_+,u_-)−g_k} from the coefficient-free Ptolemy result, and use its exponent as g'_k, leaving other g_i unchanged. The new vector (Σ_i b'_{ij}g'_i)_j is exactly the mutated frozen row: for j≠k the change is (u_+−min)[b_{kj}]_+−(u_-−min)[−b_{kj}]_+, and the kth entry changes sign. This proves the desired comparison of actual Ptolemy values L_s with monomial multiples of their original mirror polynomials, and of the ratio of the two products with q^σ U/V above.

### (b) One positive change at the lifted origin

After flipping the vertical pair, the two bounding Farey rays of the whole subtree of (1,2,5) are u₁=(1,0) and u₂=(2,1). Their mediant is (3,1), representing the source 5: after the vertical flip the positive second-slot mutation yields 1+2q+2q². Recursively the ordered parent directions are integral primitive vectors with determinant ±1, children are their sums, and the binary Farey steps track exactly the left/right mirror steps. This follows alternatively by flipping the diagonal in the parallelogram with corners O,u,v,u+v: it has no other lattice point (determinant ±1), and the new diagonal has primitive direction u+v while the old diagonal connects u to v. The parallel side pairs are precisely the opposite pairs of the tetrahedral triangulation. Each such ideal quadrilateral lifts consistently at the same ideal origin O, by continuing the adjacent rays; its vertices are even distinct modulo the pillowcase punctures since the two vectors are independent modulo two.

Change only the initial lifted horizontal edge O→(1,0), multiplying its coefficient-free Ptolemy length by q⁻¹, and write L'_s for the new values. Both initial assignments use positive monomials. The starting ratio is L'_{u₁}/L_{u₁}=q⁻¹. The first mediant u₂=(2,1) is obtained in the quadrilateral from (1,0) and (1,1), flipping the non-origin vertical edge (1,0)→(1,1). The frozen exponent there is +1 and H is the incoming group, so the original H term carries the extra q relative to the D term (all four normalized initial side values are 1). The modified horizontal side removes this factor, leaving the ratio L'_{u₂}/L_{u₂}=2/(1+q).

In every later Farey quadrilateral the two origin sides may change, exactly one per exchange product. The two opposite sides and old diagonal stay unchanged: their plane segments have x≥1, and the two initial triangles adjacent to the modified horizontal edge lie in x≤1. The straight segments not lying on the initial vertical boundary have interiors in x>1; their polygon snake-graph expansion uses only initial crossed triangles and their edges, hence never the modified edge. A segment on x=1 is an unchanged initial vertical edge. Thus the ratio L'_new/L_new is the weighted average of the two origin-side ratios, with weights the original two Ptolemy products. Those weights, as proved in (a), have ratio q^σ U/V. It follows that L'_m/L_m is exactly r_m by the two initial values and (B).

Finally, by ordinary polygon Laurent positivity (e.g. the [Musiker–Schiffler–Williams snake-graph formula](https://arxiv.org/abs/0906.0748)), L'_m is a Laurent polynomial with nonnegative coefficients in the positive monomial initial edge lengths. Therefore a_m = m L'_m/L_m is a positive Laurent polynomial up to a monomial gauge, because L_m is a monomial times m. This remains valid if the gauge initially uses rational powers (use a common denominator). By §2 the resulting a_m is actually in Z[q]. Thus a_m∈Z_{≥0}[q], as required for the corrected assertion.

## Scope and checks

This is a literal counterexample plus a full positive sign-corrected theorem, not a claim that the incorrect formula holds. Exact polynomial replay independently checked (A), (B) and nonnegative instances for all 31 mirror nodes through depth four, including both colors. A separate fence-polynomial experiment on the periodic grid also found that the 31 corrected values match the ordinary signed weight generating function with its first tile unweighted; the proof above uses the changed initial Ptolemy edge rather than depending on that experimental description. Standard ingredients are source Vieta, the ordinary unfolding and polygon positivity; exact-title / conjecture searches returned the paper rather than this corrected proof. This is not an exhaustive literature or novelty claim.
