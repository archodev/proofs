# A six-class counterexample to the second-top normalized spectral gap

**Primary source:** [original statement](https://arxiv.org/html/2408.15476v3#S4).

**Scope:** Conj. 1 at j=1: exact six-class lower bound s(1,1)>77/128>3/5 and an arbitrarily large simple blow-up family.

**Replay:** [067-proof-block-1.py](../replay/067-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

The [source](https://arxiv.org/html/2408.15476v3#S4) conjectures that for every j≥1 the limiting normalized gap between the second-largest and (j+1)-st smallest **adjacency** eigenvalues equals (j+2)/(2j+3). The j=1 prediction is 3/5. The [follow-up table](https://arxiv.org/html/2607.15941#S7) still gives the interval 0.6000–0.6124 for s_(1,1). The following six-part rational blowup proves the j=1 prediction false.

## Blowup
Let types 0,…,5 have masses proportional to positive integers (8,3,10,4,4,3), sum 32. The inter-type edges are precisely 03,04,12,13,25,34,45 (complete bipartite blocks). Types 0 and 2 are cliques; the other types are independent sets. The underlying type graph is the hexagon 0–3–1–2–5–4–0 with chord 3–4. For a positive integer t multiply every type size by t, yielding an ordinary simple graph on 32t vertices, with no loops.

For spectral analysis temporarily include the self-loops at vertices in types 0 and 2. On vectors constant on classes the adjacency operator is represented by tQ=tA diag(w), where A is the symmetric 0/1 type adjacency with diagonal bits 1 exactly at 0 and 2 and w is the vector of integer sizes. Q is similar to the real symmetric matrix diag(sqrt(w)) A diag(sqrt(w)), and its eigenvalues are real. The remaining subspace consists of vectors summing to zero within each class and has eigenvalue 0. Thus the nonzero quotient eigenvalues scale by t. Removing the actual vertex self-loops is a diagonal positive semidefinite change of operator norm 1, so Weyl bounds each eigenvalue decrease between 0 and 1. In particular the simple graph’s targeted gap is at least the looped gap minus 1.

## Exact quotient certificate
The type involution (1 5)(3 4) commutes with Q. Its antisymmetric subspace with coordinates (f(1),f(3)) has quotient [[0,4],[3,−4]], with eigenvalues −6 and 2. The symmetric subspace, coordinates (f(0),f(2),f(1)=f(5),f(3)=f(4)), has quotient
```
[[8,  0, 0, 8],
 [0, 10, 6, 0],
 [0, 10, 0, 4],
 [8,  0, 3, 4]].
```
Its characteristic polynomial is P(x)=x⁴−22x³+16x²+1256x+960. The exact signs are:
```
P(−119/20) = −9477719/160000 < 0
P(133/10)  = 270981/10000 > 0
P(14)      = −272 < 0
P(16)      = 576 > 0.
```
The even-degree monic polynomial is positive as x→−∞, so by the intermediate value theorem it has an eigenvalue below −119/20. Its signs at 133/10, 14, 16 give two eigenvalues above 133/10. Together with antisymmetric eigenvalue −6, this gives at least two eigenvalues below −119/20 and at least two above 133/10 in Q. Additional zero eigenvalues in the blowup cannot alter these statements. Consequently its normalized quotient gap is strictly greater than
```
(133/10 + 119/20)/32 = 77/128 > 3/5.
```
As t→∞ the simple graph sequence normalized eigenvalues differ from quotient ones by at most 1/(32t). The limit s_(1,1) is at least this fixed, strictly larger quotient gap, hence s_(1,1)>77/128>3/5. Numerically the quotient gives approximately 0.6039088627, but no numeric computation is needed for the disproof. If desired one can construct graphs for all n by taking t=floor(n/32) and adding fewer than 32 isolated vertices; zeros cannot obscure any of the two positive or two negative eigenvalues.

## A loopless 192-vertex counterexample already

The one-sided Weyl bound and strict quotient margin already give a loopless counterexample at every t≥20. Direct quotient signs at t=6 give a smaller example, on 192 vertices. On the symmetric quotient use 6Q_sym−diag(1,1,0,0), with polynomial P6(x)=x⁴−130x³+421x²+268536x+1342224. Exact values P6(−36)=−34560, P6(793/10)=16461601/10000, P6(85)=−426116, P6(100)=2405824 give one eigenvalue below −36 and two above 79.3. Antisymmetric −36 remains exact because clique types are fixed by the involution. The remaining eigenvalues off the class-constant subspace are 0 or −1. Thus the simple graph gap is strictly greater than 79.3+36=115.3> (3/5)·192. This supplements, but is not needed for, the limiting disproof.

No prior resolution found in latest exact searches of the title, authors and target; July follow-up remaining numerical interval is independent evidence it was then open. Historical priority is not claimed from a finite search.

## Minimal exact replay (Python/SymPy)
```python
from fractions import Fraction
from sympy import Matrix
Q = Matrix([[8,0,0,8],[0,10,6,0],[0,10,0,4],[8,0,3,4]])
P = Q.charpoly().as_poly()
assert P.all_coeffs() == [1,-22,16,1256,960]
assert P.eval(Fraction(-119,20)) == Fraction(-9477719,160000)
assert P.eval(Fraction(133,10)) == Fraction(270981,10000)
assert P.eval(14) == -272 and P.eval(16) == 576
assert Matrix([[0,4],[3,-4]]).charpoly().all_coeffs() == [1,4,-12]
assert (Fraction(133,10)+Fraction(119,20))/32 == Fraction(77,128) > Fraction(3,5)
```

## Exact partial results on the remaining families
## On arbitrary finite binary infinitesimal class expansions at the candidate

For a binary step graphon with types of masses μ_i, its nonzero spectrum is that of D^(1/2) A D^(1/2), where D=diag(μ_i) and A the symmetric binary type matrix (loops in A are complete diagonal blocks). Limit graphon eigenvalues lift to ordinary simple graph blowups after removing vertex-level loops, which changes the normalized eigenvalues by O(1/n).

The original graphon is one clique type A of mass p=(r−1)/(2r−1) and r equal independent types B_i of mass b=1/(2r−1), complete between distinct B_i and with no A–B edges. The old quotient has leading cluster eigenvalue p of multiplicity two, negative cluster −b of multiplicity r−1. The zero spectrum lies outside these clusters.

Add any fixed finite number of new classes indexed by ℓ with mass εw_ℓ+o(ε) and total leading weight sum w_ℓ=1 (sum zero is the trivial no-new-mass variant). Keep all old types’ mutual edges. Perturb their masses to p+εα+o(ε) and b+εβ_i+o(ε), putting βbar=average_i β_i. Thus α+rβbar=−1. All binary new adjacencies are arbitrary. For class ℓ let γ_ℓ∈{0,1} record adjacency to A and s_ℓ∈{0,...,r} count adjacency to the old B classes. Then
```
g(W_ε) = λ₂(W_ε) − λ^−_(r−1)(W_ε) ≤ g0 + o(ε).
```
Here λ^−_(r−1) is the (r−1)-st smallest eigenvalue; compact-operator zeros do not affect these isolated clusters.

Derivation: write the quotient in old-new blocks, belonging to M_0+ε M_1+o(ε), sqrt(ε) C+o(sqrt(ε)), and O(ε) respectively. The first-order shift of an isolated nonzero old eigenvalue η is the spectrum of the compression to its old eigenspace of M_1+CC^T/η. This follows from eliminating the new eigenvector coordinates by a Schur complement, followed by compression to the old η-eigenspace (the other old-eigenspace resolvent is bounded). The ℓ-th column of C is sqrt(w_ℓ) times (γ_ℓ sqrt(p), sqrt(b) times the B-adjacency 0/1 vector).

On the positive eigenspace (A and the normalized B-all-ones vector), the shift matrix is
```
[[ α + Σ wγ,                  Σ wγs / sqrt(r(r−1)) ],
 [ Σ wγs / sqrt(r(r−1)),  (r−1)βbar + Σ ws²/(r(r−1)) ]].
```
The smaller shift gives λ₂. Evaluate its Rayleigh quotient at (sqrt(r),−sqrt(r−1))/sqrt(2r−1) for an upper bound. On the negative eigenspace (B sum zero), the compression of the old M₁ is minus the compression of diag(β_i). For magnitude q=−λ^−_(r−1), the first derivative is the least eigenvalue of the compression of diag(β_i)+CC^T/b, bounded by its trace divided by r−1. The bound is βbar+Σ w s(r−s)/(r(r−1)): the squared norm of the projected 0/1 B-vector is s−s²/r. Adding the two derivative bounds and using α+rβbar=−1 gives
```
(2r−1) g'(0+) ≤ Σ w [(2r−1)s(r−s)/(r(r−1)) + r(γ−1) + s²/r − 2γs].
```
For γ=1 the bracket simplifies to s(1−s)/(r−1); for γ=0 it is (r−s)(1−r+s)/(r−1). Each is nonpositive by integrality. First-order equality requires every positive-weight new class to have γ=1 and s=0 or 1, or γ=0 and s=r or r−1; it also requires equality in the two spectral tests above. This is a first-order obstruction only, not a neighborhood-maximality or global claim. It can also extend to weighted [0,1] rare-old connections by averaging appropriate binary types before the trace and fixed-Rayleigh bound, but binary version suffices here.

## Exact upper bound in externally disconnected, internally regular regime

Let W be a disjoint union of regular graphons, and suppose its largest and second-largest eigenvalues can be supplied by distinct components (e.g. the second-largest value is the second-largest of the component Perron values). Put u=λ₂≥0 and q=−λ^−_(r−1)>0; if q≤0 then λ₂≤1/2 already from the two masses. For a component of mass x with Perron value t≥0 (global scale), every nonleading eigenvalue has absolute value ≤t and, by the same property of the componentwise complement xJ−W, absolute value ≤x−t. The internal complement uses constant function and acts as −W on its orthogonal complement. If the component has k negative eigenvalues ≤−q, then x≥t+q, t≥q, and its squared spectral energy (≤ x t by 0≤W≤1) gives kq²≤t(x−t).

Pick two components whose Perron values are ≥u. If both contain a counted negative eigenvalue, their masses total ≥2u+2q. If at least one counted negative eigenvalue is elsewhere, it costs mass ≥2q in addition to the selected pair's total ≥2u. Either situation gives u+q≤1/2. Thus to exceed 1/2, all r−1 negative eigenvalues under consideration belong to just one of the selected components. Set k=r−1 and t≥u for this component. Then
```
1 ≥ u + t + max(q, k q²/t).
```
If q/u≤1/k, 1≥2u+q gives u+q ≤ (1+q/u)/(2+q/u) ≤ (k+1)/(2k+1). If 1/k≤q/u≤1/sqrt(k), the function t+kq²/t is increasing for t≥u, so 1≥2u+kq²/u. Writing x=q/u, the upper ratio (1+x)/(2+kx²) is decreasing for x≥1/k (its derivative numerator is 2−2kx−kx²), and equals (k+1)/(2k+1) at x=1/k. Finally for q/u≥1/sqrt(k), 1≥u+2sqrt(k)q by AM–GM. The ratio (1+x)/(1+2sqrt(k)x) decreases in x, giving at most (1+1/sqrt(k))/3, which is at most (k+1)/(2k+1): it is the preceding decreasing ratio's value at x=1/sqrt(k). The degenerate u=0 follows immediately by AM–GM. This proves the conjectured upper bound on this entire restricted class. The candidate belongs to it and achieves equality.
