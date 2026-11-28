# Correct forward-stability offset for Boolean permutations

**Primary source:** [original statement](https://arxiv.org/html/2604.02964#S7).

**Scope:** Conj. 7.7(a): limiting mean offset is about 1.68224684018, not 3, and an exact law is given.

Primary source: Hardt, Hodges and Yin, *The record statistic and forward stability of Schubert products*, [arXiv:2604.02964v2, §7, Conjecture 7.7(a)](https://arxiv.org/html/2604.02964#S7). The conjecture is E[FS(u,v)]=n+3+o(1) for independent uniform Boolean permutations of size n. **The constant is instead approximately 1.682246840178865**, with the exact expression below. This is an analytic result, not evidence from sampling. The public search found the primary conjecture and a restatement, not a separate proof; this is not a comprehensive priority determination.

## Statement

Let φ=(1+√5)/2, λ=φ², let r be the larger root of r²−φr+φ⁻²=0, and set a=φ⁻⁴. If H_n=FS(u,v)−n, then H_n converges in distribution to an integer-valued H satisfying, for every integer k≥1,

    P(H≥k) = r^(1−2k),
    P(H≤−k) = (1−1/r) a^k.

The means converge to

    C = r/(r²−1) − (1−1/r) a/(1−a)
      = 1.682246840178865... .

In particular C<20/9<3: the quadratic at 5/4 equals 57/16−9φ/4<0 (φ>19/12), so r>5/4, and r/(r²−1) is decreasing for r>1. Thus C differs rigorously from the conjectured constant.

## 1. Exact reversed bridge

By source Lemmas 5.4–5.5, uniform Boolean permutations correspond bijectively to uniform legal tag words T_1,...,T_{n−1} in {0,S,C}: C can follow only a nonzero tag, and T_0=T_n=0. Presence bit at j is 1 exactly for a nonzero tag; the nonrecord indicator χ_j is 1 exactly when the presence at j−1 is 1 and T_j is not S. For reverse movement from presence y at j to presence x at j−1, the two matrices of multiplicities for marks χ=0 and χ=1 are

    A = [[1,0],[1,1]],    B = [[0,1],[0,1]],    M=A+B=[[1,1],[1,2]].

For example, the reverse 1→1 transition offers two choices, S and C, one of each mark; reverse 0→1 has only symbol 0, of mark 1. All valid tag words are exactly marked paths of n reverse transitions from 0 to 0.

Let h=(1,φ), so Mh=λh. Give an individual marked transition y→x with mark e probability (M_e)_{yx} h_x/(λ h_y), where M_0=A, M_1=B. The probabilities sum to one. Each marked closed path of length n has the same probability λ^(−n), by telescoping. For the two permutations, use independent homogeneous chains and start at joint phase (0,0). The law conditioned on joint phase (0,0) after n transitions is **exactly** the pair of independent uniform tag words, not an assumption of stationarity. Write X_t for the joint phase in the homogeneous chain and S_t for its accumulated increments e_u+e_v−1, with S_0=0. For the finite bridge, the stability formula (source Eq. (1.2)) at i=n+1−t reads Y_i−n=S_t.

Let T_n be the number of initial consecutive (0,0)→(0,0) transitions in that bridge. The jointly leading reverse zero tags occur exactly where both permutations fix the corresponding trailing positions: if the last present generator is s_j, all positions >j+1 are fixed, and position j+1 is moved by s_j without any later reflection capable of restoring it. If at least one nonzero tag is present, the maximum individual support size is n−T_n. Therefore the actual offset is max_{T_n≤t≤n} S_t. For the all-zero path both permutations are the identity and the offset is 1−n. In particular one must **not** simply include S_0=0 in the maximum for the true forward stability.

## 2. Exact upward ladder probability in the homogeneous chain

The unmarked single-phase transition kernel is K=diag(h)^{-1} M diag(h)/λ. It has stationary weights proportional to h_i², as M is symmetric. Its stationary mean mark is h^T B h/(λ h^T h)=φ/(1+φ²)=1/√5. The finite-state ergodic theorem (or its application to the finite Markov chain of marked transitions) gives S_t/t→2/√5−1<0 almost surely from every initial phase.

For z=r², let W=A+zB=[[1,z],[1,1+z]]. It has determinant 1 and trace 2+r². The equality that λr is an eigenvalue is

    r³−λr²+2r−λ⁻¹ = (r−1)(r²−φr+φ⁻²)=0.

Because λr>1, this is the larger eigenvalue, with positive eigenvector g=(1,φ/√r): the first row identifies g_1=(λr−1)/r² and (λr−1)²=λr³ from the trace identity. The increment-tilted joint kernel (multiply each marked transition by z^{increment}) is the diagonal conjugate of W⊗W divided by λ² z. Hence it has eigenvalue 1 and positive right eigenvector

    v_{ab}=g_a g_b/(h_a h_b) = r^(−(a+b)/2),  a,b∈{0,1}.

Therefore z^{S_t} v_{X_t} is a martingale. From any phase x, stop at the first hit of S=1, or at time t if not yet hit. The walk is skip-free; on a hit both marks are 1, so the new phase is (1,1) (matrix B has only column 1 nonzero). On no hit, S_t≤0; the stopped martingale is uniformly bounded, and by the negative drift its value tends to 0 on paths that never hit. Optional stopping at the bounded times and dominated convergence give probability v_x/(z v_{11}) of ever hitting 1. In particular it is 1/r when starting at 00 and 1/r² when starting at 11. Each higher ascending ladder crossing again lands in 11. By the strong Markov property the padded infinite maximum M_inf=sup_{t≥0} S_t therefore satisfies P(M_inf≥k)=r^(1−2k) for k≥1.

## 3. True negative offsets and the limiting law

In the infinite chain let T count initial 00→00 loops. The loop has probability a=λ⁻² and increment −1, so P(T≥j)=a^j. After these loops, the path viewed from phase 00 just before its first exit has first transition conditioned not to stay in 00. Its padded maximum W_exit is independent of T by the Markov property. Thus the true infinite offset is H=W_exit−T, while M_inf=max(0,H). It follows that positive tails of H agree with those already computed. For k≥1,

    P(H≤−k) = E[a^(W_exit+k)] = a^k P(M_inf=0) = a^k(1−1/r).

Both sums are geometric and give the formula for the mean.

## 4. Transfer from the homogeneous chain to finite bridges

The phase kernel is strictly positive. For the chain started at 00, P(X_n=00) is uniformly bounded away from zero for n≥1, e.g. by the minimum one-step transition probability to 00. Consequently bridge probabilities of **all** events on the first n steps are bounded above by a common constant times their unconditioned probabilities. For any fixed prefix length L its law under the bridge converges in total variation to the homogeneous prefix law: the likelihood ratio on that prefix is P_{X_L}(X_{n−L}=00)/P_{00}(X_n=00), uniformly converging to one by finite-state ergodicity.

For any fixed integer level b, restricting the offset maximum to t≤L, with the initial zero-loop prefix still omitted, can only affect the comparison with b if no exit occurs by L, or if S_t≥b for some t>L. The first event's homogeneous probability is a^L and the second tends to zero as L→∞ by negative drift. Under every bridge of length n>L their probabilities (restricted to t≤n as appropriate) are bounded by the common comparison factor. The identity exception belongs to the first event. Combining with fixed-prefix convergence proves H_n converges in distribution to H. Further, under either bridge the positive tail of H_n is bounded by a constant times the homogeneous P(M_inf≥k); its negative tail is bounded by a constant times P(T≥k), since the offset is at least −T_n, also in the all-zero case when T_n=n. Both bounds are summable, so the positive and negative tail-sum formulas justify convergence of expectations.

## 5. Independent exact finite checks

No results above depend on computation. A raw-integer marked-path DP and separately an enumeration of actual adjacent-transposition permutations agree for n=1,...,8, including their exact expectation-offset numerators over |B_n|²:

    n:           1  2  3   4    5     6      7       8
    numerator:   0  0  8  87  735  5733  43121  317668
    denominator: 1  4 25 169 1156  7921  54289  372100

The same exact tag DP gives offsets approximately 1.464167173562 at n=40, 1.612099749745 at n=80, 1.655675427425 at n=120, 1.671344666022 at n=160, and 1.677549615403 at n=200. The finite expectation varies slowly enough that small examples alone do not establish the limiting constant. Proof and raw exact replays are private only.


## 6. Exponential remainder (optional strengthening)

In fact E[FS]=n+C+O(θ^n) for some θ<1, and the offset distributions converge in total variation at such a rate. To see this let r0=5/4 and z0=r0². Since 1<r0<r and r²−φr+φ⁻² has its smaller root below 1, the trace 2+r0² of A+z0 B is strictly less than λr0+(λr0)⁻¹ (multiply the difference by r0 and use the factorization from §2). Its determinant is 1 and λr0>1, so its positive Perron eigenvalue η0 is strictly smaller than λr0. Therefore the phase operator tilted by z0 has positive Perron eigenvalue μ=η0²/(λ² z0)<1 and strictly positive right eigenvector. Comparing the all-ones vector with a multiple of that eigenvector gives E[z0^{S_t}]≤c μ^t from every starting phase for S_0=0.

Take a fixed sufficiently small ε>0 with z0^ε μ<1. The probability that any t>L has S_t≥−εL is at most c z0^{εL} ∑_{t>L} μ^t, exponential in L. Also P(T>εL) is exponential. Off the union of these two events, the maximum after T is already realized within the first L steps, since S_T=−T≥−εL. The same statement holds for the n-step bridge and its maximum when n>L, with at most the uniformly bounded likelihood multiplication from §4 (restrict the late event to t≤n). Define the first-L maximum after the initial loop block to be 0 if that block fills the entire prefix. This convention only changes outcomes on the stated exceptional events.

The stochastic phase matrix is diagonal conjugate to M⊗M divided by λ², and M has eigenvalues λ and λ⁻¹. Thus the fixed-prefix likelihood ratio to the unconditioned law differs from one by O(λ^(−2(n−L))), uniformly over the prefix. With L=⌊n/2⌋ this gives exponential total variation convergence. The truncated variable has absolute value ≤L; its mean changes across the likelihood comparison by O(L λ^(−2(n−L))). For actual versus truncated maxima, uniform geometric two-sided tail bounds from §4 (also valid for the truncation) give uniform second moments, so Cauchy–Schwarz bounds the mean changes by a constant times the square root of the exponentially small exceptional probabilities. Their sum is O(θ^n) after increasing θ within (0,1).
