# Explicit generating-function coefficients for separable derangements

**Primary source:** [Original problem](https://arxiv.org/html/2602.16355v4#S4).

**Verified scope:** Vatter Problem 4.4: exact nonrecursive finite algebraic constant-term formula at every coefficient, with fixed-point factorial moments; no algebraic or D-finite classification of the whole OGF.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Explicit constant-term generating function for separable derangements

Scope: Vatter's [Problem 4.4, arXiv:2602.16355v4 §4](https://arxiv.org/html/2602.16355v4#S4) asks for an explicit expression for the ordinary generating function. This is an exact finite coefficient formula at every n, using only two explicit algebraic kernels and no recursive or unknown counting sequences. It additionally gives every fixed-point factorial moment. It is **not** a claim that the full generating function is algebraic or D-finite, nor a claim about the already addressed limiting question 4.5. Proof and independent replay follow.
## Statement

Put
```
U(z) = (1+z−sqrt(1−6z+z²))/4,
h(z) = 1−U(z),       T(z) = 2U(z)−z,
L(z) = h(z)^(−2)−1,
K(z,q) = 1/((1−U(zq))(1−U(z/q)))−1,
A(z,q) = z(1+K(z,q))/(1−L(z)K(z,q)),
B(z,q) = K(z,q)/(1−L(z)K(z,q)).
```
All expressions are formal power series in z with Laurent-polynomial coefficients in q; the unique square-root branch starts at 1.

Use rooted **unordered** trees τ with exactly r leaves and no unary vertices. Give their leaves arbitrary distinct labels 1,...,r and independent Laurent variables q_1,...,q_r. For each internal vertex v, write d_v for its number of children and Q_v for the product of q_i over descendant leaves. Write
```
m(τ) = product_{internal v} d_v!/(product_σ a_{v,σ}!),
```
where a_{v,σ} is the multiplicity of rooted unordered child-subtree isomorphism type σ at v. This is the number of distinct plane orderings of τ. Define its explicit weight
```
W_τ(z) = m(τ) CT_{q_1,...,q_r}
  [ (product_{i=1}^r A(z,q_i^(−1)))
    (product_{internal v} h(z)^(−d_v−1))
    (product_{internal v ≠ root} B(z,Q_v))
    R_τ(z) ],
R_τ(z) = h(z)^(−2)                       if τ is the one-leaf tree;
       = 1+h(z)^(−2) B(z,Q_root)         otherwise.
```
Leaf labels do not matter because the constant term is invariant under permuting its variables. For the ordinary generating function counting nonempty separable derangements, the answer is the explicit expression
```
D(z) = T(z) + sum_{r≥1} (−1)^r sum_{τ rooted unordered no-unary, r leaves} W_τ(z).
```
Add 1 if the empty permutation is counted. This is a coefficientwise finite expression: to obtain b_n=[z^n]D(z), retain r≤n and only those trees with r+#internal(τ)−1≤n. In particular there are at most r−1 branch vertices, and the formula does not enumerate the full separable permutations or require knowing earlier b_j. The constant-term weights are finite Laurent polynomials after truncation to degree n. Equivalently replace (−1)^r by w^r; then [z^n w^r] counts sets of r marked fixed points in separable permutations of length n. Substitution w=u−1 yields the full fixed-point distribution polynomial in u.

## Derivation

Represent each nonempty separable permutation by its unique alternating-sign Schröder tree: leaf 1, or an internal node marked + (= direct sum) or − (= skew sum), with at least two ordered children and no internal child with the same sign as its parent. Uniqueness is the canonical ordered decomposition into sum-indecomposable or skew-indecomposable blocks, continued recursively. The two root-sign-restricted child types (leaf or plus, leaf or minus) have the same unmarked positive-length GF U; the equations for both coincide under swapping signs. Thus U=z+sum_{k≥2}U^k=z+U²/(1−U), giving the radical above, and all unmarked positive lengths are T=2U−z, subtracting the twice-counted singleton.

For each integer d, select a **nonempty** set of marked points on displacement diagonal y−x=d, paying w per mark. Let X_d and Y_d be their GFs for the root restrictions leaf-or-plus and leaf-or-minus respectively. If F(z,q) is a Laurent kernel with coefficients F_d(z)=[q^d]F(z,q), write (F*Z)_d=sum_e F_e Z_{d−e}. Here K,A,B are symmetric in q and q^(−1), so either shift sign convention produces the same formula.

At a plus node all child displacements are unchanged. A child is either unmarked (weight U) or bears a nonempty set of marks (weight Y_d), so
```
X_d = w z [d=0] + sum_{k≥2}((U+Y_d)^k−U^k)
    = w z [d=0] + L Y_d + R(Y_d),  R(y)=y²/(h²(h−y)).
```
At a minus node, all marks must be in **one** child: any point in an earlier child has strictly smaller x and strictly larger y than any point in a later child, so their displacements cannot agree. If total sizes of the other children to left/right are s and t, the displacement gains t−s in the parent (absolute shift of x by s and y by t). Choose the nonempty marked child (`X`) and arbitrary sequences of unmarked children to left/right, not both empty. They have the explicitly weighted Laurent series K. Thus
```
Y_d = w z [d=0] + (K*X)_d.
```
These equations count full permutations with subsets of marks; additional unmarked fixed points are permitted, as needed for inclusion–exclusion. Solve the unary part exactly, using the z-adically convergent geometric-series convolution `(I−L K)^(−1)`:
```
Y = w A + B*R(Y).
```
On the right, R is pointwise and its coefficients are explicit: R(y)=sum_{k≥2}h^(−k−1)y^k. The two root-sign families X and Y double count only the marked singleton, giving total marked-nonempty GF at displacement zero
```
X_0 + Y_0 − w z = h^(−2)Y_0+R(Y_0).
```

To eliminate the last implicit equation, expand into skeletons as follows (also a direct bijection by collapsing chains having just one mark-carrying child). Every surviving node of a skeleton is a marked leaf or a branch with at least two mark-carrying children; all original unmarked subtrees are already integrated into U, and all arbitrary unary segments already integrated into the resolvent denominator `1−LK`. For a leaf reached with entering displacement d its signed weight is w [q^d] A(z,q). For an internal vertex v with entering displacement d, choose its common child displacement d+e, weight [q^e] B(z,q) and h^(−d_v−1); choose its child branches freely at that common label. Iterating terminates coefficientwise because all leaf and branch kernel factors have positive z valuation. Each ordered skeleton occurs exactly once in the expansion. The term h^(−2)Y_0 multiplies the skeleton by h^(−2), while R(Y_0) creates a top branch at fixed displacement 0, with the same h^(−d_root−1) and no B at the root. These two choices give precisely R_τ above.

For each ordered skeleton assign all internal shifts as independent exponents e_v. Each leaf's entering displacement is the sum over its ancestor shifts. Taking CT in its own q_i enforces equality of that sum with its chosen A exponent; the internal factor B(z,Q_v) simultaneously adds e_v to every descendant leaf variable. This validates the complete multidimensional constant term, without unknown Y. Since the weight is symmetric under reordering branches and no leaf order is intrinsically marked, passing from ordered to unordered trees multiplies each shape's CT by m(τ), by separately ordering children up to isomorphic-type repetitions at each node. Finally sum over all marks with w=−1: a permutation with f fixed points contributes sum_r binom(f,r)(−1)^r, exactly 1 if f=0 and 0 otherwise. This proves the stated generating function.

The z-adic cutoff is explicit: each of the r leaf factors A has valuation at least 1 and each of the #internal−1 obligatory nonroot B factors has valuation at least 1. Neither root rational factor nor any h-factor decreases degree. The number of skeleton shapes is finite in the cutoff, and depends only on the mark count and branching, not on underlying separable permutations' total length, signs, or the topology/lengths of their discarded unary and unmarked parts. For each **fixed** r the formula is moreover a finite sum of multivariate constant terms of explicit algebraic functions; this structure is not just an unrolling of the published occupied-diagonal recurrence. Only the intermediate one-child property of skew sums is shared.

## Independent exact replay and precedence

The formula was evaluated through n=13 by enumerating each unordered rooted no-unary skeleton with at most n+1 vertices, by total vertices, and contracting integer Laurent coefficients at shared displacement labels; local multinomial factors restore ordered children. All fixed-point count bins (not merely derangements) match independent enumeration of actual permutations from their canonical minimal direct/skew cuts through n=13. At n=13, the zero bin is 7,790,780, the one bin 8,073,213, the two bin 5,669,592. The table begins b_1,...,b_13 = 0, 1, 2, 7, 30, 124, 560, 2610, 12470, 60955, 302930, 1528621, 7790780, matching the printed prior data. The checks are saved separately in `separable-derangement-explicit-replay.md`.

Dougherty-Bliss–Galván–Polley–Shuster [arXiv:2608.27583v1](https://arxiv.org/html/2608.27583v1), Theorem 7 and Proposition 9, supply a polynomial finite-coefficient algorithm via an interlocking recurrence in occupied-diagonal counts. Their introduction explicitly states it is a partial answer to Vatter 4.4, not an explicit closed kernel expansion. Their algorithm is faster for big n than a naive evaluation of our formula; efficiency at big n is not claimed. Cinna Davis's public limit/asymptotic work addresses a different question. Cowan's ORCID lists [an exact renewal equation and logarithmic decay law](https://orcid.org/0009-0001-4160-7111) (DOI 10.5281/zenodo.22044502), but DOI, Zenodo record/API, and DataCite API did not yield accessible contents. We cannot assert exclusive priority over its inaccessible text. Targeted exact-text and title searches found no such explicit CT/skeleton expression. The precise answer here is in the broadly accepted sense of a coefficientwise finite sum of stated algebraic constant terms, not an algebraic equation or fixed-dimensional closed form for the entire univariate function.

## Two consequences and equivalent no-tree coefficient form

**Fixed factorial moments are D-finite.** For fixed r, every summand is a finite-dimensional generalized diagonal of an explicitly algebraic power series. To see this without a Laurent convergence assumption, write the integrand H(z,q_1,...,q_r) and substitute z=t·q_1···q_r. Every argument z·Q or z/Q formerly appearing in U becomes a monomial with nonnegative exponents (Q is a squarefree product of a subset of leaf variables). Therefore the transformed H is an ordinary algebraic multivariate power series. Its complete diagonal [t^n q_1^n···q_r^n] is exactly [z^n] of the original constant term. Lipshitz's [diagonal closure theorem](https://doi.org/10.1016/0021-8693%2889%2990222-6) implies that this univariate series, and the finite sum over τ for each fixed r, is D-finite. This deduction does not assert that summing over all r preserves D-finiteness.

**Determinant coefficient formula with no skeleton enumeration.** The following expression is another explicit form for an individual coefficient. For n≥1 let I_n={−n+1,...,n−1}, and let A_i=[q^i]A(z,q), B_i=[q^i]B(z,q). For a subset S⊂I_n containing zero and integers k_i≥1 with sum k_i≤n, put
```
F(x_0)=h^(−2)x_0 + R(x_0),
Φ_i(x)=−A_i + sum_{j in S} B_{i−j} R(x_j),  i in S,
M_{ij}(x) = δ_{ij} Φ_i(x) − x_j B_{i−j} R'(x_j).
```
Then
```
b_n = [z^n] T(z)
  + sum_{S⊂I_n, 0 in S} sum_{(k_i≥1)_{i in S}, sum k_i≤n}
       [z^n product_{i in S} x_i^{k_i}]
       F(x_0) det M(x) product_{i in S} Φ_i(x)^{k_i−1}.
```
Replace −A_i by w A_i to obtain the entire factorial-moment polynomial [z^n] of the marked GF, with b_n given at w=−1.

Proof of determinant formula. Work modulo z^{n+1} and give each call entering offset i a formal variable u_i, so Y_i=u_iΦ_i(Y) before excluding unused variables. Only I_n is needed: for a real marked subtree on at most n positions any occupied offset lies there. Equivalently A_i has valuation at least |i|+1, and B_i at least max(1,|i|), so a branch into index j has valuation at least |i−j|+2(|j|+1)≥|i|+1. These valuation statements follow from the Laurent exponent bounds in the kernels, and induct from explicit skeletons. A term of degree d in u has z-degree at least d, as each such vertex contributes a positive-degree A or B. After expanding only total u-degree at most n remains, so setting u_i=1 is finite here. A nonzero term in F(Y_0) uses u_0. To extract coefficient with support S, set all other u_i (hence all their Y_i) to zero. Now use [Lagrange–Good coefficient inversion](https://doi.org/10.1017/S0013091516000031) in the finitely many variables indexed by S, over the Laurent field in z (adjoin w if using it). Its determinant has entries δ_ij−x_j Φ_i^{−1}∂Φ_i/∂x_j; multiplying row i by Φ_i gives M above, and consumes one of the existing k_i copies of Φ_i. The constants Φ_i(0)=−A_i are nonzero in that field: A_0 begins with z, and for i≠0 the unmarked one-sided shift in K gives a positive coefficient at z^{|i|}q^i. All final expressions are ordinary nonnegative-z formal powers since the displayed determinant has no denominators Φ_i and k_i≥1. This proves the finite coefficient sum.
