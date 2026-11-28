# Disjoint critical diameter sets in higher dimension

**Primary source:** [original statement](https://arxiv.org/html/2611.05631v1#S5).

**Scope:** Question 4: disjoint finite vertex-d-critical sets with unit-diameter union in high dimension, contradicting the universal intersection bound. Neither the dimension-four special case nor arbitrary unit-distance sets are claimed.

**Replay:** [099-proof-block-1.py](../replay/099-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Full answer to the stated all-dimensional question: no.** There are two disjoint finite unit-diameter sets in dimension d=2278, with unit-diameter union, whose diameter graphs are both vertex d-critical. The example can be put in dimension 2210 by an affine dimension reduction and selecting critical sets for that new d. More generally, the answer is negative in every sufficiently large dimension. No conclusion about the smallest open dimension d=4 follows from this proof.

## Exact source and priority scope

[Gyivan Lopez-Campos, On Diameter Graphs Problems: A proof of Brass's Conjecture, arXiv:2611.05631v1, Question 4](https://arxiv.org/html/2611.05631v1#S5) asks whether `|S1∩S2|≥d−2` whenever S1,S2 are finite unit-diameter subsets of R^d, their union also has unit diameter, and both diameter graphs are d-critical. [Section 2.1](https://arxiv.org/html/2611.05631v1#S2.SS1) defines critical by vertex deletion, not edge deletion. The author is Lopez-Campos; Damásdi's work is a diameter graph theorem cited by the paper. This is separate from the Brass deletion parameter or the equivalent reformulation of the d=3 result.

[Kahn and Kalai, 1993, arXiv:math/9307229](https://arxiv.org/abs/math/9307229), [DOI](https://doi.org/10.1090/S0273-0979-1993-00398-7), already construct finite diameter-one sets with chromatic number at least `1.2^(√d)` for sufficiently large d, via Frankl–Wilson. The finite signed cut construction and finite-field independence argument below are classical in substance. The simple graph-theoretic deduction with two disjoint d-critical subgraphs addresses the specifically stated 2026 Question 4. The source already cites Kahn–Kalai in its Borsuk background but does not make this deduction in Question 4. A bounded exact-source, author/title/statement, and Diderot-indexed web screen did not find a separate posted settlement of Question 4. Do not claim novelty for the classical geometry, finite-field method, or chromatic observations. No lowest failing dimension claimed.

## General packing lemma and immediate deduction

Let G be a finite graph, k≥2. If χ(G)≥rk for a positive integer r, it has r pairwise vertex-disjoint induced k-critical subgraphs. An induced inclusion-minimal subgraph H satisfying χ(H)≥k exists by finiteness. Its single-vertex deletions are all (k−1)-colorable, and adding one vertex raises chromatic number by at most one, so χ(H)=k. Also χ(G)≤χ(H)+χ(G−V(H)) by assigning disjoint palettes, so χ(G−V(H))≥χ(G)−k. Iterate. The same proof gives the slightly weaker sufficient threshold `χ(G)≥rk` used here; no converse is asserted.

Apply this with k=d and r=2 to a finite unit-diameter set X⊂R^d with χ(DG(X))≥2d. The selected S1 and S2 are disjoint by construction. Each corresponding induced graph has chromatic number d≥2, hence contains some original diameter edge. Thus each selected point set still has diameter exactly one, its independently defined diameter graph is the induced graph, and their union has diameter exactly one. Since d>2, their intersection size 0 contradicts d−2. The Kahn–Kalai exponential lower bound already gives such X for every sufficiently large d.

## Exact finite rational-coordinate instance in R^2278, independent of an asymptotic citation

Take p=17, n=4p=68 and d=C(68,2)=2278. Index points by the 34-element subsets A of [68] containing 1, and let x_A be the balanced ±1 membership vector of A, with +1 in A. Define
[
w_A=(x_A(i)x_A(j)/68)_{1\le i<j\le68} \,\in\mathbb R^{2278}.
]
These are distinct rational points, because x_A(1)=+1 and the coordinates (1,j) recover all the other signs. For every pair, putting t=⟨x_A,x_B⟩=4(|A∩B|−17), the exact squared distance is
[
\|w_A-w_B\|^2=1-(t/68)^2.
]
Indeed put u_i=x_A(i)x_B(i), then `Σ_{i<j}u_i u_j=(t²−68)/2`; expanding the squared distances gives the formula. All distances are at most one, with equality exactly for intersections of size 17. Such pairs exist (choose 17 common including 1 and 17 additional on each side), so X has diameter one.

For an independent family F in its diameter graph, distinct A,B∈F have 1≤|A∩B|≤33 and |A∩B|≠17, hence intersection nonzero modulo 17. Over F_17, consider
[
P_A(z)=1-\big(\textstyle\sum_{i\in A}z_i\big)^{16}.
]
At the 0/1 indicator of B∈F, this evaluates to 1 if A=B (self intersection 34) and 0 otherwise (Fermat). The restricted P_A are linearly independent functions on indicators of F. Substitute z_1=1, and multilinearize the remaining 67 Boolean variables, which does not change evaluations. Degree remains at most 16. It follows that
[
\alpha(DG(X))\le U=\sum_{j=0}^{16}\binom{67}{j}=1{,}600{,}383{,}346{,}290{,}116.
]
The total number of points is
[
N=\binom{67}{33}=14{,}226{,}520{,}737{,}620{,}288{,}370,
]
and `floor(N/U)=8889>4556=2d`. Hence χ≥N/U>2d, more than enough. The integers can be independently checked by:
```python
from math import comb
n, k, p = 68, 34, 17
d = comb(n, 2)
N = comb(n - 1, k - 1)
U = sum(comb(n - 1, j) for j in range(p))
assert (d, N, U) == (2278, 14226520737620288370, 1600383346290116)
assert N // U == 8889 and N >= 2*d*U
```

The two precise sets may be specified deterministically without listing these huge ambient point families. Order their 34-subset labels lexicographically. In the full label set, repeatedly delete the first label whose deletion preserves non-(d−1)-colorability (test by exhaustive enumeration using the intersection-17 edge rule), until no such label exists. The retained labels specify S1. In the complement of S1 in the original label set run the same procedure again to specify S2. This finite exact specification certifies criticality by the graph lemma and needs no floating-point distances or search claim. We did not attempt to explicitly list exponentially many vertices.

Optional affine reduction: each `w_A` satisfies `Σ_{j≠i}(w_A)_{ij}=−1/68` for i=1,…,68 because x_A is balanced. These 68 linear equations are independent: any linear dependence gives coefficients c_i+c_j=0 for all distinct i,j, forcing all c_i=0. Thus X lies in an affine subspace of dimension at most 2210 and can be transported by an affine Euclidean isometry into R^2210 (a rational affine basis and Gram–Schmidt give explicit algebraic coordinates). Run the same critical extraction now with k=d=2210. The point graph and distance certificate are unchanged; only the targeted critical size changes.


## Stronger exact witness: dimension 1326, and no cross diameter edges

Set p=13, n=52, d=C(52,2)=1326. For each of the two weights k=24,25 use **all** k-element subsets A of [52], and the same rational map w_A=(x_A(i)x_A(j)/52)_(i<j) with x_A(i)=+1 iff i∈A. The map identifies only complementary subsets: equality of the outer-product coordinates means the sign vectors agree globally up to sign, as seen on all (1,j) coordinates. Neither weight is self-complementary, and they are neither equal nor complementary to each other. Thus both layers are injectively represented and the two point sets are disjoint.

For every pair under this map, squared distance is 1−(⟨x_A,x_B⟩/52)². Within a weight-k layer, inner product equals 52−4(k−|A∩B|), so distance is 1 iff |A∩B|=k−13. Across the two layers the Hamming distance |A△B| is odd (since 24+25 is odd), so the inner product 52−2|A△B| is nonzero modulo 4. Thus every cross distance is strictly smaller than 1, indeed at most √(1−1/26²). Both individual layer diameters are 1, since suitable intersection-size pairs exist.

For an independent family in a weight-k layer, its distinct pair intersections range from 0 to k−1 and exclude k−13. Because k<26, the only possible proper intersection congruent to k modulo 13 is k−13. As before the polynomials 1−(Σ_(i∈A) z_i−k)^12 over F_13 give the identity evaluation matrix on the family indicators. Boolean multilinearization bounds the independence number by U=Σ_(j=0)^12 C(52,j)=287,191,809,724. The first layer has C(52,24)=426,384,982,032,100 points with floor ratio 1484; the second has C(52,25)=477,551,179,875,952 with floor ratio 1662. Both exceed d=1326. Extract d-critical sets by the same deterministic deletion rule, one in each layer. Diameters remain 1, and even the diameter graph of the union is a **disjoint union** of the two critical graphs. As before no asymptotic theorem is needed to check this example. This supersedes the larger dimension for the smallest demonstrated dimension in this checkpoint, not a claim about the true least possible dimension.

### Small dimensional status and known obstruction

The d=4 case was probed but not resolved. [Kupavskii, Diameter graphs in R^4, Theorem 2(3)](https://arxiv.org/pdf/1306.3910) proves that any two odd cycles of a unit-diameter set on a common three-sphere of radius >1/√2 meet. It immediately rules out a shared-hub wheel counterexample (both rims lie on the radius-1 sphere about the shared hub). It also proves the Question 4 bound for two 4-critical subsets of any *common* such sphere: if they share at most one point, delete the shared point from the first graph, which is still at least 3-chromatic (vertex deletion lowers χ by at most one), and take one odd cycle there and one in the other subset, contradiction. This is a direct corollary of an existing theorem, not an independent count. Numerical screening of some two-harmonic circulants, relaxed small graph coordinate fits, and an initial polytope grid produced no exact d=4 evidence; those searches were stopped and are not completeness claims.
