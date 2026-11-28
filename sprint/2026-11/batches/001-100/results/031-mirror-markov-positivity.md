# Positivity and no gaps in mirror Markov polynomials

**Primary source:** [original statement](https://arxiv.org/html/2602.14802#S6).

**Scope:** Conj. 6.2: strict positivity in every degree from zero through the degree of each mirror-deformed Markov polynomial, not mere nonnegativity.

Target: [Bittmann–Jouteur–Kantarcı Oğuz–Molander–Yıldırım, A Mirror deformation of Markov Numbers, arXiv:2602.14802, Conjecture 6.2](https://arxiv.org/html/2602.14802#S6). Every mirror-deformed Markov polynomial has strictly positive coefficients in all degrees from zero to its degree. The argument below proves the strict statement, not just absence of negative coefficients.

## 1. The unfolding and its geometry

Use the ordinary skew-symmetric cluster algebra from the ideal tetrahedral triangulation of the four-punctured sphere. Partition the six arcs into opposite side pairs A,B,C. The mutable quiver is the complete bipartite cyclic orientation between the three pairs, with one arrow for each cross-pair edge and no arrow inside a pair: orient the faces (123),(142),(134),(243), and label (12,34), (13,24), (14,23) by A,B,C; their oriented face-label cycles all read A,C,B up to rotation. Each pair of arcs from distinct groups lies on exactly one face. The convention is b_{ji}=+1 for j→i, so incoming neighbors contribute to the frozen-positive exchange monomial. Naming groups in the opposite order if desired makes either cycle orientation available.

A pair mutation is ordinary mutation at its two vertices, which commute since there is no arrow between them. If the old cycle is J→I→K→J and we mutate the I pair, all arrows between I and the other groups reverse. Each existing arrow K→J is canceled against two new arrows J→K, one via each I vertex, leaving just one arrow J→K. Thus the mutable quiver reverses. On the sphere, this operation preserves the tetrahedral type and involves only plain arcs. In a tetrahedron with selected opposite sides ab and cd, their two pairs of incident faces are disjoint. Flip ab to an arc cd' across the union of abc and abd; flip the old cd to an arc ab' across the other two faces. The intermediate arcs cd and cd' only share endpoints and bound the two complementary disks containing the two other distinct punctures. The four resulting faces again have the tetrahedral incidences. In particular no tagged/notched variables are used. The correspondence between flips and ordinary cluster mutations is the standard [Fomin–Shapiro–Thurston surface construction](https://arxiv.org/abs/math/0608367).

## 2. A frozen-row gauge gives the exact mirror rule

Take one frozen variable q, i.e. coefficients in Trop(q), with coefficient row initially −1,+1 on the named slots (+,−) of each group. After a pair mutation exchange its two slot names, so the new + slot is the mutation of the old − slot. Specialize the six initial mutable variables to 1. Let p_i be a balanced mirror value and p_i^*=p_i(q^{-1}), and write the specialized mutable variables in group i as
```
v_i^+ = q^{λ_i^+} p_i,      v_i^− = q^{λ_i^−} p_i^*,
P_i = λ_i^+ + λ_i^−.
```
The individual shifts may be half-integral, their pair sums are integral. Set the root p_i=1 and all shifts zero. The induction invariant is that the frozen row on the named slots (+,−) in group i is (h_i−1,h_i+1), with
```
h_i = P_k − P_j                 if the group cycle is J→I→K→J.
```

At group I, write Y=p_j p_j^*, Z=p_k p_k^*, and [u]_+=max(u,0). The exchange for the old − slot has numerator
```
q^{[h_i+1]_+ + P_j}Y + q^{[−h_i−1]_+ + P_k}Z.
```
The difference of the two exponents is 1 by the invariant. Therefore the new + variable is a monomial multiple of
```
p_i' = (q^{1/2}Y + q^{−1/2}Z)/p_i^*.
```
For the old + slot the exponent difference is −1, so the new − variable is a monomial multiple of (p_i')^*. More explicitly, extracting q^{[−h_i−1]_+ +P_k+1/2} from the first numerator and q^{[−h_i+1]_+ +P_k−1/2} from its partner gives
```
S_− = [−h_i−1]_+ + [−h_i+1]_+,
S_+ = [ h_i+1]_+ + [ h_i−1]_+,
P_i' = S_−+2P_k−P_i = S_++2P_j−P_i,
```
where the second equality uses S_+−S_−=2h_i. The old variables in the other groups have unchanged shifts.

To verify the row invariant after this operation, ordinary matrix mutation negates the two I entries, and exchanging their names gives the new mean h_i' = −h_i. Each J entry gains −S_− because b_{i,j}=−1, and each K entry gains +S_+ because b_{i,k}=+1; the two mutations contribute additively because the I slots are nonadjacent. Hence after cycle reversal the means are
```
h_i' = −h_i = P_j−P_k,
h_j' = h_j−S_− = P_i−P_k−S_− = P_k−P_i',
h_k' = h_k+S_+ = P_j−P_i+S_+ = P_i'−P_j.
```
These are exactly new outgoing pair shift minus new incoming pair shift in each group. This closes the induction.

For a source triple (a,b,c) let ε=+1 if the current cycle is a→b→c→a and −1 otherwise. Our balanced mutation at b has numerator a monomial times q^ε A+C, where A=a(q)a(q^{-1}) and similarly for B,C. The balanced mutation at a has numerator a monomial times q^{−ε}B+C. Its denominator in each case is the unshifted involution p_i^*, so after normalizing by a monomial it is precisely the paper's mirror denominator \tilde p_i=q^{deg p_i}p_i(q^{-1}). The left reorder (a,c,new) is an odd positional permutation, so reversal of the quiver retains ε. The right reorder (b,c,new) is even, so the quiver reversal negates ε. This is exactly Definitions 4.1–4.2. To match the initial convention, choose the root orientation so after flipping group c the cycle is a→b→c→a. That flip normalizes to (1,1,1+q). Then the source's positive mutation indeed gives (1,1+q,1+2q+2q²) and retains ε=+1. This is exactly the single branch displayed in source Figure 7 before (1,2,5): the two old 1's are indistinguishable on the classical tree, and the displayed factor with constant coefficient 1 is the plus choice; the minus alternative would be its reverse 2+2q+q² as the source remark just below Figure 7 states. The prescribed outgoing left-plus and right-minus edges from (1,2,5) give the displayed figures m13=2+4q+5q²+2q³ and m29=3+8q+10q²+6q³+2q⁴. Consequently every polynomial in the stated tree is a monomial multiple of a specialized ordinary cluster variable, with the same coefficients. Any alternative initial mirror choice reverses exponents and does not affect the conclusion.

## 3. Snake-graph support proves strict positivity

By [Fomin–Zelevinsky, Cluster algebras IV, Theorem 3.7](https://arxiv.org/abs/math/0602259), after setting all initial mutable variables to 1, each specialized mutable variable equals its principal-coefficient F-polynomial with substitution y_l=q^{s_l}, divided by its tropical evaluation, a monomial in q. Here the initial s_l are ±1, the entries of the frozen row. Use the ordinary-polynomial evaluation in the numerator and tropical evaluation only in the denominator.

[Musiker–Schiffler–Williams, Positivity for cluster algebras from surfaces, Theorem 4.9 in linked arXiv version (Theorem 4.10 in journal numbering)](https://arxiv.org/abs/0906.0748) expresses F for each plain arc as the sum of the height monomials of its snake graph matchings: the crossing and edge factors are 1 after setting initial mutable variables to 1. (For an initial arc, F=1.) The tiles correspond to crossings of the arc with the initial triangulation, and one factor y_l is assigned per tile in the matching's height subset. The theorem about the lattice of matchings, [Musiker–Schiffler–Williams, Bases for cluster algebras from surfaces, Theorems 5.2 and 5.4](https://arxiv.org/abs/1110.4364), gives that the single-tile twist graph is connected and a twist changes the height subset by the one twisted tile. Equivalently, for a twist, symmetric difference with the minimal matching changes region membership only in that tile. After y_l=q^{s_l}, the two exponents on each twist edge therefore differ by exactly 1 in absolute value. A path between matchings of minimum and maximum exponent must visit every integer in between. The coefficients are counts of matchings, so each is strictly positive throughout this interval. Dividing by a monomial, and performing the gauge shifts above, preserves interval support and positivity.

Finally the source's canonical normalization has nonzero constant coefficient. The initial triple (1,1,1+q) has degrees 0,0,1. Inductively suppose the displayed largest c has degree d_c strictly greater than both smaller degrees, and that all have nonzero positive constant and leading coefficients. In either source mutation, C=p_c(q)p_c(q^{-1}) has smallest exponent −d_c and largest d_c; the other term q^±A or q^±B has both extreme exponents within that interval. There is no cancellation at the endpoints, because the existing coefficients are positive. Thus after multiplication by q^{d_c} the numerator has smallest exponent 0 and largest 2d_c. The mirror denominator has nonzero constant and degree d_mut. The known polynomial quotient (source Theorem 4.4; or the Laurent cluster expression above) therefore has nonzero constant and degree 2d_c−d_mut>d_c. Its interval support and positivity are already proved by the cluster representation. This gives the induction and the exact strict conclusion for degrees 0 through deg m_n.

More explicitly, the canonical polynomial itself is ∑_M q^{H(M)−min H}, where H(M) is the signed tile count on the assigned plain arc, because its minimum exponent is 0 and the tropical separation denominator is q^{min H}.

## Exact replay

An independent integer Laurent-polynomial replay used the complete 7-by-6 extended exchange matrix, applied ordinary scalar mutation successively at each selected pair, and separately applied the paper's reciprocal polynomial rule. After removing the monomial shift, both named slots exactly matched the direct polynomial and its reversal at 255 nodes from the (1,2,5) seed through depth 7. The maximum degrees by depth were 2, 4, 7, 12, 20, 33, 54, 88. This is a check, not a premise.

## Priority and status

Complete proof modulo the explicitly cited standard cluster/snake-graph theorems. Exact-title and arXiv-ID prior-art searches surfaced the original preprint, expositions and MathDB's problem statement, not a prior full solution. This is screening, not a priority guarantee.
