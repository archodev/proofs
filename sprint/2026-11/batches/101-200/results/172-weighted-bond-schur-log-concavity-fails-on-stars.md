# Weighted-bond Schur log-concavity fails on stars

**Primary source:** [Original problem](https://arxiv.org/html/2608.08692v2#S7).

**Verified scope:** González D’León–Wachs C7.3 fails on connected stars, with explicit negative Schur coefficients; one smaller exact 18-vertex witness.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/172/embedded-01.py)

---

# González D’León–Wachs Conjecture 7.3 is false on the 79-vertex star

**Full exact refutation, no formalization claim.** For every integer N≥78, the star with N leaves has a negative coefficient of s_(3,3) in its required degree-three Schur-log-concavity difference. In particular the usual star K_(1,78) on 79 vertices has coefficient −38,076,038. No loops, multiple edges, disconnected components, or limiting assumptions. Smaller counterexamples may exist; no global minimum claim.

## Source and prior check
Rafael S. González D’León and Michelle L. Wachs, *Weighted bond posets and a new chromatic symmetric function*, [arXiv:2608.08692v2](https://arxiv.org/abs/2608.08692), updated November 19, 2026. [Conjecture 7.3 and its exact Schur definition](https://arxiv.org/html/2608.08692v2#S7.SS2), [definition (7.1)](https://arxiv.org/html/2608.08692v2#S7.E1), [Theorem 5.7](https://arxiv.org/html/2608.08692v2#Thmtheorem5.7), and [§5.4 star formula](https://arxiv.org/html/2608.08692v2#S5.SS4). The authors tested connected graphs through 7 vertices. [SymCat](https://www.symmetricfunctions.com/weightedBondSymmetric.htm) still lists the exact assertion as conjectural. As of November 28 our exact search of the authors/titles/DOI plus MathDB, TruReTuring, Hexagon and Diderot surfaced no prior resolution of this exact statement. The seemingly related [TruReTuring Conjecture 4.13(2) refutation](https://www.trureturing.org/research/gonzalez-dleon-wachs-conjecture-4-13-2-refutation/) concerns real-rootedness of a difference of top biweighted invariants, and [Question 7.1](https://www.trureturing.org/research/gonzalez-dleon-wachs-question-7-1/) is a complete-graph specialization, explicitly excluding this conjecture. Avila–Carrillo–González D’León arXiv:2609.15784 studies the Möbius function for weighted hypergraphs/nestohedra, not this Schur difference. No author contact or publication.

## Proof
Let S_N=K_(1,N) have N leaves. Write A_j=(-1)^j M_{S_j}, with A_0=1 and S_0 a one-vertex star. The source defines Ψ_G= sum over connected-block partitions π of V(G) of the product of M_{G[B]} over B∈π; its degree d contribution is from partitions of rank d. On a star, the only possible nonsingleton block must contain the hub. For rank d it contains exactly d leaves, chosen freely; every other vertex is a singleton and its M is 1. Thus
  F_d := (-1)^d Ψ_{S_N}|_{deg d} = binom(N,d) A_d.
Schur-log-concavity at d=3 is equivalently Schur-positivity of F_3²−F_2 F_4, since the total sign on both terms is positive.

Apply (5.3) to S_d. For a proper connected partition, choose i≥1 leaves outside the hub block (binom(d,i) choices). The partition has i+1 blocks, its contraction factor is h_i, and its block-invariant product is just M_{S_{d−i}}. Hence, after changing signs,
  A_d=Σ_{i=1}^d (−1)^{i+1} binom(d,i) h_i A_{d−i}.
This gives:
  A_1=h_1;
  A_2=2h_1²−h_2;
  A_3=6h_1³−6h_1h_2+h_3;
  A_4=24h_1⁴−36h_1²h_2+6h_2²+8h_1h_3−h_4.
Here h_i denotes the complete homogeneous symmetric function of degree i.

Use the specialization to two variables (x,y). Schur terms with more than two rows vanish, and among degree-six two-row terms, s_(6), s_(5,1), s_(4,2) each has coefficient 1 at both x³y³ and x⁴y². The remaining term s_(3,3)=(xy)³ has coefficient 1 only at the first monomial. Thus for any symmetric homogeneous degree-six f,
  [s_(3,3)] f = [x³y³] f(x,y)−[x⁴y²] f(x,y).
Using h_i(x,y)=Σ_{r=0}^i x^{i−r} y^r, the vectors of A_j(x,y) coefficients in increasing y-degree, for j=2,3,4, are respectively (1,3,1), (1,7,7,1), (1,15,33,15,1). The y-degree 3 and 2 coefficients of A_3² are 100 and 63. The corresponding A_2 A_4 coefficients are 129 and 79. Therefore
  [s_(3,3)](F_3²−F_2F_4)
  =37 binom(N,3)^2−50 binom(N,2) binom(N,4)
  = (77−N) binom(N,3)^2 / (2(N−2)),
for N≥4. At N=78 the binomial factors are 3003, 76076, 1426425. The exact value is −38,076,038, proving the conjecture false.

## Standalone exact replay (Python 3)
```python
from math import comb
A = [[1]]
for d in range(1,5):
    a = [0]*(d+1)
    for i in range(1,d+1):
        for j,val in enumerate(A[d-i]):
            for k in range(i+1):
                a[j+k] += (-1)**(i+1)*comb(d,i)*val
    A.append(a)
assert A[2:]==[[1,3,1],[1,7,7,1],[1,15,33,15,1]]
def cp(a,b,k):
    return sum(x*b[k-i] for i,x in enumerate(a) if 0<=k-i<len(b))
def s33(a,b):
    return cp(a,b,3)-cp(a,b,2)
assert (s33(A[3],A[3]),s33(A[2],A[4])) == (37,50)
assert 37*comb(78,3)**2-50*comb(78,2)*comb(78,4)==-38076038
```

## Complementary positive scope
As a separate non-counted side result, C7.3 actually holds strongly for every graph of maximum degree two. Put E(u)=Σ e_i(X)u^i, where e_i denotes elementary symmetric functions. If B(z)=Σ_{m≥1} A'_m z^m, where A'_m=(-1)^{m−1} M_{P_m}, source Thm5.9 or the path recurrence gives B=zE(B). Connected partitions of a path into k blocks are the linear compositions, hence signed rank d term of P_n is [z^n]B(z)^{n−d}. Lagrange gives (n−d)/n·e_d(nX) for 0≤d≤n−1, with nX the alphabet of n labelled copies of X.

For a cycle C_n, 0≤d≤n−2, choose a marked boundary between its n−d≥2 consecutive blocks. Each cycle connected partition gains n−d choices, while a rooted linear composition has n choices of marked starting boundary, so the signed rank d term is e_d(nX). For d=n−1 use (5.3): its signed term is Σ_{k=2}^n (−1)^k h_{k−1}(X)e_{n−k}(nX) = e_{n−1}(nX)−e_{n−1}((n−1)X), since E(u)^{-1}=Σ (−1)^j h_j(X)u^j. This top term is Schur-positive by the elementary alphabet-sum identity.

For any 0≤i≤j, e_i e_j−e_{i−1}e_{j+1}=s_{(2^i,1^{j−i})} by dual Jacobi–Trudi (negative-index terms are zero), and duplicating X preserves Schur positivity by repeated LR expansion. On the path multiply by nonnegative factors c_i=(n−i)/n on its support: c_i c_j≥c_{i−1}c_{j+1}, and then add c_{i−1}c_{j+1}(e_i e_j−e_{i−1}e_{j+1}) to the residual multiple of e_i e_j. On the cycle lowering the top by a Schur-positive term can only improve every nontrivial difference with i≤j below the top: it occurs only in the subtracted product. If j is top and i≤j the subtracted product vanishes and the remaining product is positive. Zeros outside each support give the other Toeplitz minors. Because Ψ multiplies across graph components, the normalized signed sequences convolve. A Toeplitz product implements convolution, and 2×2 Cauchy–Binet gives Schur-positive 2×2 minors from Schur-positive minors of the factors. Therefore paths, cycles and arbitrary disjoint unions thereof satisfy strong Schur-log-concavity.

## Computation/precision
The inner certificate independently reproduced via the original all-connected-subset partition DP and Pieri. For the latter, Schur s_(3,3) coefficients are small exact integers (37,50), not floating signs. The direct integer specialization above is the shortest replay and is authoritative. A separate exact safe-integer DP screened all 12,346 unlabeled graphs on eight vertices (and all on smaller positive vertex counts) for this conjecture and found no negative coefficient, but is unnecessary to the refutation and makes no claim on global minimal size.

## Sharper 18-vertex counterexample
The same conjecture is refuted by the smaller star S_17=K_(1,17), at d=8 and Schur index (15,1), with coefficient −354,585,660. This is the preferred small graph, while S_78 above witnesses failure already at rank d=3. Both count only once.

To obtain a compact independent calculation, let z be formal. The signed star recurrence above gives Σ_{d≥0} A_d(x,y)z^d/d! = 1/(Σ_{i≥0} (−1)^i h_i(x,y)z^i/i!). For i≥1, h_i(x,y)=x^i+x^{i−1}y modulo y². So the denominator is e^(−xz)+(y/x)(e^(−xz)−1) modulo y², and its reciprocal is e^(xz)+(y/x)(e^(2xz)−e^(xz)) modulo y². The symbols 1/x are harmless since the displayed numerators are formally divisible by x. Thus
  A_d(x,y)=x^d+(2^d−1)x^{d−1}y modulo y²  (d≥1).
In degree 2d, [s_(2d−1,1)] is [x^(2d−1)y] minus [x^(2d)], by the exact two-variable Schur formula (all terms with third row vanish). Its values on A_d² and A_{d−1}A_{d+1} for d≥2 are respectively
  L_d=2^(d+1)−3,  R_d=2^(d−1)+2^(d+1)−3.
For d=8 these are 509 and 637. Binom(17,8)=Binom(17,9)=24310 and Binom(17,7)=19448, hence the queried coefficient is 509·24310²−637·19448·24310=−354,585,660. Independently the signed star recurrence in two variables gives the (x^d, x^(d−1)y) coefficient pairs at ranks 7,8,9 as (19448,2469896), (24310,6199050), (24310,12422410). Squaring/subtracting directly and taking the stated monomial coefficient difference gives the same negative value. The equivalent rank-nine failure at s_(17,1) yields the same coefficient. No global minimality claim even among stars without restricting the Schur index to at most two rows.
