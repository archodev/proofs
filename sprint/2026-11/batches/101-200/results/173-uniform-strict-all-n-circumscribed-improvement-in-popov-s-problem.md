# Uniform strict all-n circumscribed improvement in Popov's problem

**Primary source:** [Original problem](https://arxiv.org/html/2611.27403v1#S9).

**Verified scope:** Bhowmick–Gottwald's independently posed query bounded by L/[2n cot(π/n)+π/(144n)] for all n≥4.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# A strict explicit circumscribed polygon improvement for every n ≥ 4

**Complete solution of the separately posed Section 9 circumscribed-polygon question** of Krishnendu Bhowmick and Kurt Klement Gottwald, *Improved perimeter bounds for Hausdorff approximation by convex polygons*, arXiv:2611.27403v1, https://arxiv.org/html/2611.27403v1#S9. Not a proof of their preceding sharp free-triangle conjecture, nor a claim to the optimal circumscribed constants. The paper's Theorem 4 improves Popov for outer triangles only; Question in Section 9 asks for an explicit strict improvement for every n ≥ 4 using the support contacts of a best circumscribed n-gon. Targeted exact source and follow-up searches (arXiv and web author/title/Popov queries, MathDB, aiXiv) found no prior all-n improvement of this form. Classical balance Proposition 2 and its local chord mechanism are credited to the paper.

**Theorem.** For every nonempty compact convex K in the Euclidean plane and integer n ≥ 4, writing L(K) for perimeter and O_n(K) for the smallest Hausdorff error among at-most-n-vertex polygons that contain K,
\[
 O_n(K) \leq \frac{L(K)}{2n\cot(\pi/n)+\pi/(144n)}.
\]
This strictly improves the classical bound L(K)tan(π/n)/(2n). The proof actually yields strict inequality for K of positive perimeter unless O_n(K)=0 (and the latter also has strict inequality if L>0).

## 1. Optimal outer contacts

If the outer error is zero, the statement is immediate. In particular, points and segments already belong to POLY_n under the source convention, as do any K with at most n vertices. Otherwise K is a convex body, and scale it so O_n(K)=1. Proposition 2 supplies a circumscribed optimal polygon P with exactly n vertices t_i in counterclockwise order, every t_i at distance 1 from K and every edge supporting K. This premise applies even if an order≤n minimizer with fewer sides could have existed: Proposition 2 applies free alternation to K+B_(1/2), which is not an n-gon, and gives exactly n sides. Write u_i for the outward unit normal of t_i t_(i+1), a_i for the projection of t_i onto K, and n_i=t_i−a_i, an outward unit normal of K at a_i. Let τ_i rotate n_i counterclockwise by π/2. The normal n_i lies strictly between u_(i−1) and u_i in the outward cone at t_i. It cannot equal either extreme because both edges support K, whereas its parallel support line of K is at distance 1 from t_i. Put α_i=angle(n_i,u_i), β_i=angle(u_i,n_(i+1)). These 2n angles are positive and sum to 2π. They are at most π/2: for example a_i lies inside the supporting halfplane at u_i, so ⟨u_i,a_i−t_i⟩=−cos α_i≤0.

Choose any b_i on K's supporting face with normal u_i. These points occur in weak cyclic order around K. Let B=conv{b_i}, s_i=|b_i−b_(i−1)| and d_i=⟨τ_i,b_i−b_(i−1)⟩. The exact support equality ⟨u_i,b_i−a_i⟩=cos α_i and the supporting inequality ⟨n_i,b_i−a_i⟩≤0 imply
\[
 \langle\tau_i,b_i-a_i\rangle\geq\cot\alpha_i.
\]
Applying the clockwise counterpart to b_(i−1) yields
[
s_i\geq d_i\geq c_i := \cot\alpha_i+\cot\beta_{i-1}.
\]
One can interpret cyclic chord sum l=Σs_i as L(B), even for a degenerate B by the twice-segment convention; independently, it is at most L by summing each chord against its original boundary arc. Later we verify B is strictly convex and n-sided in the only case in which we use it as a competing polygon.

## 2. Near-equality forces well-conditioned chords

Set A=π/n, δ=A/6, ε=A/144, and m=2n cot A. Suppose for contradiction that L=L(K)≤m+ε. Jensen, or the cotangent tangent line at A, gives Σc_i≥m. Thus
[
\sum_i(s_i-d_i)+\sum_i(d_i-c_i)+\bigl(\sum_i c_i-m\bigr)\leq\varepsilon,
\]
and all three terms are nonnegative.

For f(t)=cot t, its tangent-line remainder r(t)=f(t)−f(A)−f′(A)(t−A) is nonnegative on (0,π/2]. On [A−δ,A+δ]⊂(0,π/3) we have f″(t)=2cos(t)/sin³(t)≥1/t³≥1/(A+δ)³. Convexity shows r(t)≥δ²/[2(A+δ)³]=3/(343A) whenever |t−A|≥δ: the endpoints follow by integration and outside the interval r is monotone away from A. Since A<1, 3/(343A)>A/144=ε. The sum of the 2n remainders is exactly Σc_i−m ≤ε, using the known angle sum. Hence every α_i and β_i is strictly within δ of A.

The chord's tangent projection satisfies d_i≥2 cot(A+δ)≥1/(A+δ)=6/(7A)>0, by cos≥1/2 and sin t≤t. Let ξ_i be the signed angle from τ_i to b_i−b_(i−1); because d_i>0 it is uniquely chosen in (−π/2,π/2). Then
[
1-\cos\xi_i=(s_i-d_i)/s_i\leq\varepsilon/d_i\leq 7A^2/864 < A^2/108\leq 1-\cos\delta.
\]
The last inequality is 1−cos x≥x²/3 for 0≤x≤1, e.g. by the alternating Taylor bound. Thus |ξ_i|<δ.

Successive normals n_i turn by α_i+β_i∈(2A−2δ,2A+2δ). It follows that the consecutive chord directions turn by angles in (2A−4δ,2A+4δ), strictly between 0 and 2π/3 because n≥4. These signed turns are the true counterclockwise exterior turns, all strictly between 0 and π, and sum to 2π by telescoping ξ_(i+1)−ξ_i. The cyclic points bound B in that same order (or use the elementary monotone-edge characterization of a strictly convex closed polygon). In particular B has exactly n vertices, every interior angle is at least π/3, and l=L(B). Distinctness also follows from the weak cyclic boundary order and nonzero chords; if a cyclic point were repeated, all intervening points in one of the two boundary passages would coincide, contrary to d_i>0.

Finally s_i−c_i≤ε, as all losses are nonnegative. Therefore
\[
 s_i\leq 2\cot(A-\delta)+\varepsilon\leq \frac{12}{5A}+\varepsilon
\]
using tan t≥t.

## 3. The local perimeter deficit gives a better circumscribed polygon

Let d=d_H(K,B), so d=max_{p∈K}dist(p,B). The convex distance function attains its maximum at a boundary point p. If p lies on the boundary arc from b_(i−1) to b_i, write λ for that arc length and s=s_i for its chord. The sum of all arc excesses is L−l≤ε, and each excess is nonnegative, so λ≤s+ε. Every point of the arc is at distance at most (1/2)√(λ²−s²) from its chord segment: if the perpendicular projection is on the segment, the sum of distances to both endpoints is at least √(s²+4z²), where z is the perpendicular distance, by convexity in the projected coordinate or the triangle inequality after reflecting one endpoint. If the nearest chord point is an endpoint and z is that distance, the other endpoint is at distance at least √(s²+z²), and z+√(s²+z²)≥√(s²+4z²). In both cases that sum is bounded by λ. Since the chord is in B,
\[
 4d^2\leq 2s\varepsilon+\varepsilon^2\leq \frac1{30}+3(A/144)^2<1.
\]

Shift each supporting line of B out by d and take the intersection Q of the shifted halfplanes. It contains B+d times the unit disk, which contains K. It remains an n-gon with these same edge normals: every old edge shifted by d times its outward normal gives a nondegenerate feasible segment on that edge's new line, since a dot product of unit normals is ≤1. The new vertex corresponding to an interior angle θ of B moves by d/sin(θ/2), as is seen from the two parallel offsets along the angle bisector. Since θ≥π/3, each new vertex is at most 2d<1 from its old vertex, which is in K. By convexity of distance to K, d_H(Q,K)<1. This contradicts O_n(K)=1. Rescaling proves the theorem.

## Status

This resolves the authors' explicit-improvement question, not optimality of the new coefficient. The preceding sharp free-triangle question remains unresolved here (see the separate checkpoint).
