# Moving-radius Catalan proportions and Brownian excursion

**Primary source:** [Original problem](https://arxiv.org/html/2610.02526v1#S9.SS4).

**Verified scope:** Uniform absolute G(m/√n)+o(1) with G the law of 2√2 times the excursion maximum; not a relative tiny-probability estimate.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Nadler's moving-radius Catalan proportion: complete proof and audit

**Exact target.** Nathaniel Nadler, [arXiv:2610.02526v1, §9.4](https://arxiv.org/html/2610.02526v1#S9.SS4), asks about the proportion a_{n,m(n)}/C_n of 123-avoiding permutations of [n] whose consecutive absolute differences are all at most m(n), and specifically how this proportion depends on the varying growth regime. This is distinct from the previous fixed-m spectral radius question 4−ρ_m. The currently listed version remains v1, submitted October 1, 2026.

**Theorem.** Uniformly for all integers m≥0,
  a_{n,m}/C_n = G(m/√n)+o(1),
where G(0)=0, G(∞)=1, and for a>0
  G(a) = (32 π^(5/2)/a³) Σ_{r≥1} r² exp(−4π²r²/a²)
       = Pr(2√2 max_{0≤t≤1} e(t)≤a)
for a standard duration-one Brownian excursion e. In particular, the limit is 0 if m=o(√n), is G(a) if m/√n→a∈(0,∞), and is 1 if m/√n→∞. This includes oscillatory ratios in the uniform approximation and is an absolute, not relative, estimate; it does not assert a first-order decay rate when the proportion vanishes.

The key combinatorial argument was independently reconstructed below. The additional spectral computation gives the distribution and tightness directly from finite Dyck paths and makes the normalization independent of any form of the functional invariance principle.

## 1. Two tracks and their exact Dyck encoding

Complement values, replacing π by n+1−π; this converts 123 avoidance to 321 avoidance and preserves all absolute jumps. Let π be uniform among 321-avoiders. Set P_i=1 precisely at an excedance position i (π(i)>i) and V_i=1 precisely when i is a value attained at an excedance.

Both position strands P=1 and P=0 are increasing in their images. Indeed, an inversion i<j of two excedances has π(i)>π(j)>j. There must be some value ≤j appearing after position j, giving a 321 pattern. An inversion i<j of two nonexcedances has π(j)<π(i)≤i. Since π(j) is missing from the first i positions, some value >i occurs before position i and again gives a 321 pattern. Conversely, the union of two increasing strands has no decreasing triple. Thus the permutation is determined by matching the kth P-one to the kth V-one and the kth P-zero to the kth V-zero.

Write f(i)=Σ_{j≤i}(P_j−V_j), including f(0)=0. For each i form the two ±1 steps 1−2V_i and 2P_i−1, in that order. At time 2i the height is 2f(i); at time 2i−1 it is 2f(i−1)+1−2V_i. The even nonnegativity constraints mean the kth V-zero is at or before the kth P-zero, since at every i the V-prefix has at least as many zeros as the P-prefix. For the ones, a V-one at i must have been matched to a P-one strictly before i; equivalently P-prefix through i−1 has at least V-prefix through i, or f(i−1)≥1. These are exactly the additional odd nonnegativity conditions. Equal total track counts give endpoint 0, and the two directions are inverse. Hence this gives a bijection with ordinary Dyck paths of length 2n.

Set j=π(i). If j>i, the P-one prefix at i equals the V-one prefix at j, whence exactly f(i) V-ones occur in (i,j]. If j≤i, the P-zero prefix at i equals the V-zero prefix at j, whence exactly f(i) V-zeros occur in (j,i]. This includes fixed points with f(i)=0.

## 2. Height distribution, with an elementary finite spectral proof

Let H_n be the largest height of a uniformly sampled Dyck path of length 2n. If A_h is the adjacency matrix of the path with states 0,...,h, the number of paths with H_n≤h is (A_h^(2n))_{0,0}. The normalized eigenvectors are sqrt(2/(h+2)) sin((j+1)πr/(h+2)) for j=0,...,h and r=1,...,h+1, with eigenvalues 2 cos(πr/(h+2)). Hence the count divided by C_n is
  (4^n/C_n) [2/(h+2)] Σ_{r=1}^{h+1} sin²(πr/(h+2)) cos^(2n)(πr/(h+2)).
Take h/√(2n)→x>0. Pair r with h+2−r, omitting a possible middle zero term. Using C_n∼4^n/(√π n^(3/2)), termwise limits now give
  Pr(H_n/√(2n)≤x) → F(x)
  = (√2 π^(5/2)/x³) Σ_{r≥1} r² exp(−π²r²/(2x²)).
Indeed sin θ≤θ, cos θ≤exp(−θ²/2) on [0,π/2], and h/√n is bounded above and below, so normalized summands for the paired half are dominated by C r² exp(−c r²), allowing passage to the limit. The sum is continuous for x>0, tends to zero at x↓0, and tends to one at x→∞ by its Gaussian Riemann sum. It is the classical Brownian excursion maximum law: see [Kennedy, The distribution of the maximum Brownian excursion](https://doi.org/10.2307/3212843) or [Kousha, a direct spectral treatment](https://doi.org/10.1016/j.spl.2011.10.015). Equivalently, the ratio of Brownian time-one Dirichlet heat kernels from ε to ε in (0,x) and (0,∞) tends to this series as ε↓0, via the sine eigenfunctions and the half-line reflection formula. In particular H_n=O_P(√n).

## 3. Uniform displacement and a nearby strand switch

Generate P,V as independent fair bits, then condition the resulting steps on being a Dyck path. This event has probability C_n/4^n=Θ(n^(-3/2)); after conditioning the induced path is uniform. For fixed K>0, the unconditional probability that any V interval of length at most K√n+1 has a ones count deviating from half its length by more than n^(1/3) is O(n² exp(−c_K n^(1/6))) by Hoeffding and a union bound. The same estimate controls zeros since they are complementary. Dividing by the conditioning probability shows these errors are simultaneously at most n^(1/3) with probability tending to one. Similarly a constant P-run of length L=ceil(5 log_2 n) or more has unconditional probability at most 2n·2^(−L); after conditioning the maximum run is O(log n) with probability tending to one.

Let M_n=max_i f(i). Since the even-time heights are 2f(i), the full path maximum differs from 2M_n by at most 1, so M_n=O_P(√n). Fix R and restrict to M_n≤R√n. With K=4R+4, any match interval of length ≥floor(K√n) would contain a subinterval of that length having more than R√n of the relevant V-bit on the good interval event, for sufficiently large n. This is impossible by the exact match identities. On the same event, every match thus satisfies
  ||π(i)−i|−2f(i)|≤2 n^(1/3).
As R can be made arbitrarily large with vanishing limiting probability cost, the uniform error Δ_n=max_i ||π(i)−i|−2f(i)| is o_P(√n).

Let J_n=max_{i<n}|π(i+1)−π(i)|. Always J_n≤1+4M_n+2Δ_n by the triangle inequality. Choose an i maximizing f over 1,...,n (this covers f(0) too, since f(n)=f(0)=0). On the short-run event, its constant P-run has a boundary with another run within L positions, since L<n. Thus at adjacent positions k,k+1 within L+1 of i with different bits, both f-values are at least M_n−L−1 because f makes increments of size at most one. The two displacements there have opposite weak signs, so the jump is at least
  |π(k)−k| + |π(k+1)−(k+1)| − 1 ≥ 4(M_n−L−1)−2Δ_n−1.
Together, J_n=4M_n+o_P(√n)=2H_n+o_P(√n). In particular J_n/√n converges in distribution to 2√2 times the maximum of standard excursion. This controls the largest jump, not merely the largest one-point displacement.

## 4. Proportion and exact priority

The requested fraction is Pr(J_n≤m), so from §2 and §3 its limit CDF is G(a)=F(a/(2√2)). A sequence of distribution functions converging to a continuous distribution function converges uniformly: choose finitely many ordered continuity points whose CDF increments, including two tails, are at most ε and sandwich each intermediate argument by monotonicity. This proves the stated uniform estimate. In particular both endpoint regimes and all moving thresholds follow.

[Hoffman–Rizzolo–Slivken, arXiv:1406.5156v2](https://arxiv.org/abs/1406.5156v2) and [Janson, arXiv:1709.08427](https://arxiv.org/abs/1709.08427) give related excursion scaling for displacement profiles and pattern occurrences, not the adjacent-jump statistic or moving-threshold fraction. The older Dyck maximum distribution is intentionally a classical input/identification; the connecting identity J_n=2H_n+o_P(√n) is the crucial statistic-specific step. Searches by exact paper number and title, adjacent jumps and excursion, maximum adjacent difference of a random 321-avoider, and Halmos/MathDB/TruReTuring/Diderot did not find the exact moving-radius result. The original paper explicitly separates this ratio from the fixed-radius rate and its own n-th-root limit.
