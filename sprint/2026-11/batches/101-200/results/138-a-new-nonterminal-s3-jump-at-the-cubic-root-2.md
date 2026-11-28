# A new nonterminal S₃ jump at the cubic root θ₂

**Primary source:** [Original problem](https://arxiv.org/html/2611.29223v1#S7.SS1).

**Verified scope:** θ₂ is the root near 2.37442 of x³−x²−2x−3; exact Gram and chamber certificates show a strictly positive jump, without assuming SDP optimality.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [Exact standalone Node.js replay](../replay/138/verify-theta2.js)
- [chamber-certificate.json](../replay/138/chamber-certificate.json)
- [embedded-02.js](../replay/138/embedded-02.js)
- [embedded-03.json](../replay/138/embedded-03.json)
- [embedded-04.py](../replay/138/embedded-04.py)
- [embedded-05.py](../replay/138/embedded-05.py)
- [iid-linear-probability-theta2-gram.md](../replay/138/iid-linear-probability-theta2-gram.md)
- [iid-linear-probability-chamber-replay.md](../replay/138/iid-linear-probability-chamber-replay.md)

---

# Zaytsev–Bellec: restrictions on possible jumps of IID linear probabilities

Primary target: [Zaytsev–Bellec, arXiv:2611.29223v1](https://arxiv.org/html/2611.29223v1#S7), Sections 7.1.2 (further exact jumps) and 7.3 (algebraic step locations). Version 1, posted November 22, 2026, was still the version listed on November 28. Bounded searches on exact title/identifier, Bellec–Fritz, and the author certificate repository did not reveal the theorem below, or a certification of a θ₂/θ₃ jump. The exchangeability approximation itself is already known, as Bellec–Fritz Theorem 2.4 and Zaytsev–Bellec §3.3 explain. The new contribution here is its combination with an exact nonnegative spectral classification of finite thresholds, ruling out jumps at non-algebraic-integers and at algebraic numbers with a conjugate of larger modulus. This does not prove that either function is a step function or settle the requested nonterminal jump yet.

## Theorem: every jump is a bounded-degree nonnegative graph spectral radius

Let k≥1 be fixed, and set S_k(c)=sup_μ P(X₁+…+X_k<cX_{k+1}), for IID nonnegative draws and c>0. If Δ=S_k(c+)−S_k(c)>0, and n≥k+1 satisfies
  1−(n)_{k+1}/n^{k+1}<Δ,
then c is the spectral radius of a loopless directed 0/1 graph with at most n vertices and maximum outdegree at most k. It can be chosen strongly connected; each row then has at most k ones, and at least one for any relevant c>0. Consequently c is an algebraic integer of degree at most n, every complex conjugate has modulus at most c, and there are no jumps at nonintegral rational coefficients. The convenient sufficient bound n>k(k+1)/(2Δ) follows by a collision union bound.

Proof. For n labeled nonnegative real values, let U_n(c) be the maximum winning fraction over all ordered (k+1)-tuples of distinct indices. The maximum is attained: the possible fractions form a finite set. Averaging over n IID labeled draws from μ proves S_k(c)≤U_n(c). Taking a maximizing deterministic assignment and using its empirical law, IID sampled indices are all distinct with probability q=(n)_{k+1}/n^{k+1}, and all other contributions are nonnegative. Thus q U_n(c)≤S_k(c)≤U_n(c), and 0≤U_n(c)−S_k(c)≤1−q, uniformly in c.

Fix any finite collection of tuples we require to win. For each target index i, let R_i be the row vectors in {0,1}^n whose k ones mark the desired summand indices for one of its tuples; if there is no such tuple put R_i={0}. Every allowed row has zero diagonal component in its own position. Let A range over the finite independent row selections r_i∈R_i, and let F_i(x)=max_{r∈R_i} r·x. The desired tuples can all win strictly iff some x>0 has F(x)<cx componentwise. To allow positivity instead of mere nonnegativity, perturb any feasible finite assignment slightly by adding a common positive constant; its finitely many strict comparisons persist. Rows with no desired comparison impose 0<cx_i, automatic for positive x.

Writing ρ_* = max_A ρ(A), necessity follows since Ax≤F(x)<cx for each A: the row-sum ∞-norm of diag(x)⁻¹ A diag(x) is strictly less than c. For sufficiency, for ε>0 consider F_ε(x)=F(x)+ε(Σ_i x_i)1. On the closed probability simplex the normalized continuous map F_ε/Σ_i(F_ε)_i has a fixed point x_ε>0 by Brouwer; let λ_ε be its eigenvalue before normalization. Independently choosing each maximizing row at x_ε yields (A_ε+εJ)x_ε=λ_ε x_ε, with J the all-ones matrix. A positive eigenvector forces the eigenvalue to equal spectral radius, directly by the equality of every weighted row sum. For every other A, (A+εJ)x_ε≤λ_ε x_ε gives spectral radius at most λ_ε by the same weighted norm. Thus λ_ε=max_A ρ(A+εJ)→ρ_* by finiteness and continuity of matrix spectral radius. If c>ρ_*, choose ε small enough that λ_ε<c; then F(x_ε)≤F_ε(x_ε)<c x_ε. The exact strict feasibility threshold of the collection is therefore ρ_*, attained by an actual row-selection matrix.

Maximizing over all finite win collections represents U_n as a nondecreasing step function constant off the finitely many such thresholds, with each threshold itself on the lower side due to the strict comparisons. If U_n does not jump at c, then for h>0 small enough S_k(c+h)≤U_n(c+h)=U_n(c)≤S_k(c)+1−q, impossible for Δ>1−q. The adjacency matrix threshold thus has c as eigenvalue by Perron–Frobenius, and as its spectral radius. Retain a strongly connected component attaining the spectral radius, using block triangularization along the condensation DAG. The matrix remains integral, all eigenvalues are bounded in modulus by c, and the minimal polynomial of c divides its characteristic polynomial. This proves all the claims. Left continuity of S follows separately from monotone convergence for each μ followed by interchanging two suprema, so the right jumps treated here are all discontinuities.

Quantitative corollary at positive nonintegral rational c=a/b (lowest terms, b≥2): every n-vertex candidate spectral radius ρ has |c−ρ|≥b^(−n)(c+k)^(−n+1) for c+k>1, since the characteristic polynomial χ_A(c) is a nonzero integer divided by b^n, whereas factoring χ_A and bounding every other factor by c+k gives |χ_A(c)|≤|c−ρ|(c+k)^(n−1). Smaller matrices can be padded with zero isolated vertices to size n. On the resulting open interval around c, U_n is constant, and the one-sided uniform bounds imply oscillation of S_k at most 1−q. In particular S_k has an explicit O(1/log(1/h)) local modulus at every positive nonintegral rational c. This is an upper bound on oscillation; does not assert genuinely nonzero continuous part.

## Out-of-range easy endpoint (not a meaningful new nonterminal count)

For any k≥1, S_k(k)=k/(k+1) and S_k(c)=1 for c>k. At c=k success for target i is equivalent to X_i being strictly above the sample mean, possible for at most k of the k+1 indices. To approach k winners use X=1−r^J, J uniform on {1,…,M}, 0<r<1/k (also r<1). When the minimum sampled J is unique, each other target's deficit r^J times k is less than the maximal deficit contributed by the uniquely smallest X, so all k other indices win. The chance of any equality among sampled indices is at most binom(k+1,2)/M. Constant positive X gives probability one for c>k. Bellec–Fritz's [Example 3.2](https://arxiv.org/html/2412.15179v5) already contains the k=2 case via the reflected geometric deck. The c=k observation is outside the hard nonterminal range and should not inflate the campaign count.

## A nontrivial uniform terminal rate

For each fixed k≥2, write ε=k−c↓0, n=k+1 and D_k(ε)=k/(k+1)−S_k(k−ε). Then D_k(ε)=Θ_k(1/log(1/ε)). More quantitatively,
  log(k)/(k+1) ≤ liminf log(1/ε)D_k(ε)
      ≤ limsup log(1/ε)D_k(ε) ≤ 2k log(k)/(k+1)^2.
Bounded title/author/phrase searches found the known k=2 terminal construction but not this rate. The claim is for the one-sided terminal approach, not an exact new nonterminal jump.

Universal upper bound on S_k: it is sufficient to work with atomless laws. Given any other admissible law, independently add ε' times a uniform random perturbation to every draw, with ε'→0; strict winning tuples eventually still win and Fatou shows that atomless laws achieve at least the original success in the limit. For atomless laws, condition on the largest k−1 of k+1 draws; denote their smallest by b>0. The two remaining draws, before sorting, are two iid observations from the law truncated to values less than b. This follows by uniform quantile representation and the conditional uniform joint distribution of lower uniform order statistics, and does not require a density for the original law. If the second-smallest draw a' wins and the smallest is a, then in particular
  a+(k−1)b < c a'.
Let m=ceil(log((k−1)/ε)/log c) for c=k−ε>1 close to k. Put t_0=0 and t_j=(k−1)b sum_{l=1}^j c^(−l). Then t_m≥b, because (k−1)(1−c^(−m))/(c−1)≥1. Partition [0,b) into the intervals [t_j,t_(j+1)), j=0,…,m−1, truncated at b. Two draws from the same interval have a+(k−1)b≥c t_(j+1)>c a', making that win impossible. Their probability of sharing an interval is sum_j p_j²≥1/m conditionally. With c≤k at most k of all k+1 targets can win, and winners are an upper segment of the sorted values since success is (c+1)X_i>total. If the second-smallest fails then at most k−1 win. Exchangeability and averaging give S_k(c)≤k/(k+1)−1/((k+1)m). Taking ε→0 proves the liminf constant.

Constructive reverse bound: fix 0<r<1/k and take X=1−r^J with J in {1,…,M}, with M→∞ chosen as the largest integer satisfying (1−kr)r^M>ε, so M~log(1/ε)/log(1/r). Let H be the multiplicity of the minimum sampled J in n draws. For every target not at that minimum, its deficit r^J is at most r times the largest deficit d, while the sum of other deficits is at least d. Thus sum_other deficits − c·target deficit ≥(1−kr)d≥(1−kr)r^M>ε, which is exactly the needed original strict inequality. At least n−H win. Uniform J would already prove the order 1/log via a collision union bound. To get the stated constant take q_j=P(J>j)=(1−j/M)^(2/n), j=0,…,M. The probability that observation 1 belongs to the minimum is sum_{j=1}^M (q_(j−1)−q_j) q_(j−1)^(n−1), hence E H is n times that sum. Subtract 1 by telescoping the sum of q_(j−1)^n−q_j^n. With h=M−j+1 this yields
  E H−1 = M^(−2) sum_{h=1}^M [n h² (1−(1−1/h)^(2/n))−(2h−1)]
         = 2(n−1)/(nM)+O_n(log(M)/M²).
The bracket is 2−2/n+O_n(1/h) by the second-order Taylor expansion for h≥2, while h=1 contributes O_n(1). Thus D_k(ε)≤(E H−1)/n; first take ε→0, then let r increase toward 1/k. This proves the displayed limsup bound.
## Full new nonterminal jump at θ₂ (final exact checkpoint)

For c=θ₂, root of c³−c²−2c−3 in (2,3), our four-point PSD score bound is U=1182776089559220722978/2400000000000000000000, verified independently in Python integer arithmetic and JS BigInt arithmetic over 929 exactly enumerated full-dimensional chambers. Integer Gram factors are in [iid-linear-probability-theta2-gram.md](../replay/138/iid-linear-probability-theta2-gram.md), flag construction and exact chamber replay configuration #1 in iid-linear-probability-chamber-replay.md. The source lower formula F₂/(1−p⁴), valid uniformly for every coefficient to the right, uses p=0.371800532742, q=0.532743118398, r=0.095456348860, regarded as exact decimal rationals. Direct substitution (see source lower_thresholds.json) gives L=30213821960464367058145941480063244085267567064/61305681806185578272758887781728491364920051119. The strict separation L−U is exact, with decimal about 0.000015483275539078337. This settles one genuinely new instance of source §7.1.2 pending root independent audit. θ₃ and the infinite-family question remain unsettled.
