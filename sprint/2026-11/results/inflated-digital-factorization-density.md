# The density of inflated integers is zero

**Exact target solved.** Nilotpal Kanti Sinha, [MathOverflow 417062, Question 2](https://mathoverflow.net/questions/417062/numbers-n-whose-representation-as-the-product-of-two-divisors-require-more-dig), February 2022, and its [MSE 4383566 crosspost, Question 1](https://math.stackexchange.com/questions/4383566/numbers-n-whose-representation-as-the-product-of-two-divisors-require-more-dig). An integer n is inflated if every factorization n=ab has f(a)+f(b)>f(n), where f is decimal length. Does it have a natural density despite the apparent oscillation between 0.2 and 0.4 up to 10^9? Yes: the density is 0. The proof works in every fixed integer base b≥2. With the classical quantitative PNT and truncated inclusion–exclusion it moreover gives W_b(X) ≪_b X log log log X / log log X, where W_b(X) counts inflated n≤X.

## Exact elementary reduction and proof of density zero

Write n=b^j u with 1≤u<b, calling u the mantissa. If a|n and a=b^i v, the quotient is b^(j−i)u/v. If v≤u, its digit count is j−i+1; if v>u, its digit count is j−i. So f(a)+f(n/a) equals f(n)+1 or f(n), respectively. Therefore **n is inflated iff no divisor has strictly larger mantissa than n**. This agrees with the lexicographically greatest divisor criterion established in the existing MathOverflow answer; we do not claim new priority for that result.

Fix 0<δ<b−1. Let P_δ be all primes with mantissa in (b−δ,b). The prime number theorem in each geometric block ((b−δ)b^i,b^(i+1)) supplies asymptotically δb^i/(i log b) primes there as i→∞. Each contributes at least b^(−i−1) to the reciprocal sum, so Σ_{p∈P_δ}1/p=∞. If an inflated n has mantissa ≤b−δ it avoids divisibility by every prime of P_δ. For every finite subset F of P_δ this avoider set is periodic with exact density ∏_{p∈F}(1−1/p) by the Chinese remainder theorem. Let F grow; divergence makes the product tend to zero. Thus for every fixed δ, inflated numbers with mantissa ≤b−δ have density zero.

The remaining integers with mantissa >b−δ lie in the geometric union of intervals ((b−δ)b^i,b^(i+1)). Up to X those contain at most Σ_{0≤i≤⌊log_b X⌋}(δb^i+1) ≤ δ bX/(b−1)+O(log X) integers. The upper density of all inflated integers is at most δ b/(b−1). Let δ→0.

## Optional uniform upper bound

Use the de la Vallée Poussin PNT π(t)=li(t)+O(t e^(−c√log t)); a self-contained modern proof is [arXiv:2105.05317](https://arxiv.org/abs/2105.05317). In the i-th complete geometric block, partial summation gives
Σ_{(b−δ)b^i<p<b^(i+1)}1/p = ∫_{(b−δ)b^i}^{b^(i+1)} dt/(t log t)+O_b(e^(−c_b√i)).
Endpoints do not affect the summable error. The integral is log(((i+1)log b)/(i log b+log(b−δ))) = κ(δ)/i+O_b(i^−2), where κ(δ)=log(b/(b−δ))/log b; all errors are uniform for 0≤δ≤(b−1)/2. The last incomplete block contributes O_b(1), so uniformly in δ and Y≥3,
λ=Σ_{p≤Y,p∈P_δ}1/p = κ(δ) log log Y+O_b(1).
The same PNT by partial summation gives Σ_{p≤Y}1/p=log log Y+O(1).

Write T=log log X for X large. Choose an even k with 10T≤k<10T+2 and put Y=X^(1/(4k)). For n≤X avoiding P=P_δ∩[2,Y], the even Bonferroni truncation gives their number at most
Σ_{S⊆P,|S|≤k} (−1)^|S| floor(X/∏_{p∈S}p).
Upon replacing floors by their arguments, absolute error is at most (k+1)Y^k=(k+1)X^(1/4). The normalized truncated sum differs from the full product ∏_{p∈P}(1−1/p) by at most Σ_{j>k} λ^j/j!, since each elementary symmetric sum is at most λ^j/j!. Now λ≤T+O(1); Stirling's elementary lower bound j!≥(j/e)^j and a ratio bound show this tail is O(e^(−5T)) (for large T, eλ/(k+1)<1/2 and k≥10T). The product itself is ≤e^(−λ). Also log log Y=T−log(4k)≥T/2 for large X, and κ(δ)≥δ/(b log b). Choose δ=4b(log b)(log T)/T, which is eventually ≤(b−1)/2. Then λ≥2 log T−O_b(1). Thus the avoider count is O_b(X/T²) plus the two negligible displayed errors. The integers with mantissa >b−δ contribute O_b(δX+log X), giving the announced upper bound.

## Priority screen

The [existing MathOverflow answer](https://mathoverflow.net/questions/417062/numbers-n-whose-representation-as-the-product-of-two-divisors-require-more-dig/417093) proves only the equality to the lexicographically greatest-divisor sequence. The MSE crosspost has comments, including a qualitative heuristic relating finite oscillation to leading digits, but no density proof found. [OEIS A122427](https://oeis.org/A122427), its complement A122426, and the exact ID/title/sequence/density searches did not supply this limit. The related A072227 asks about reversing digits and is a distinct sequence/question. The finite 20–40% range is empirical, not an asymptotic bound. This is one independently posed density question, not a second count for the already answered equivalence or for the quantitative strengthening.

## Stronger optional bound using products of prime divisors
The logarithmic-strip bound above can in fact be sharpened to
**W_b(X) ≪_b X/(log X)^(1/16)** for every fixed base b. This is not a sharp asymptotic claim.

For each integer n let θ_p={log_b p} and put μ_n equal to the probability distribution on the circle R/Z of the sum of independent choices 0 or θ_p, probability 1/2 each, over the distinct primes p|n. The support consists of logarithmic mantissas of squarefree divisors of n. Therefore inflated n with {log_b n}≤1−w has μ_n((1−w,1))=0. Also
|μ̂_n(h)|=∏_{p|n}|cos(πhθ_p)|.
Let T, k, and Y be as in the Bonferroni argument above. For integers 1≤h≤H=⌊(log X)^(1/4)⌋, let P_h consist of primes p≤Y with fractional part of hθ_p in [1/3,2/3]. Then |μ̂_n(h)|≤2^(−ω_{P_h}(n)), where ω_{P_h}(n) counts distinct dividing primes in this set.

We claim Σ_{p∈P_h}1/p ≥ T/4 uniformly in h for all sufficiently large X. In a complete b-adic block [b^j,b^(j+1)), the good phase set for θ_p consists of h subintervals of [0,1) of total length 1/3. Quantitative PNT and partial summation, as above, give total reciprocal prime mass ≥1/[3(j+1)]−O_b(h exp(−c_b√j)): indeed the main integral under t=b^(j+s) is ∫ ds/(j+s) over the good phase set. Phase endpoints cost at most another O(h b^(−j)), covered by the same error. Sum only over complete j between J₀=⌈K_b(T+1)^2⌉ and J₁=⌊log_b Y⌋−1. Their main terms sum to T/3−O_b(log T), since log J₀=O_b(log T) and log J₁=T−O_b(log T). The total bin error is O_b(h(√J₀+1)exp(−c_b√J₀)), uniformly bounded if K_b is large, since h≤exp(T/4). This proves the claim.

To estimate the average of 2^(−ω_{P_h}(n)), independently retain each p∈P_h with probability 1/2 and average the avoidance count over the retention. Weighted even Bonferroni then has factors 2^(−|S|) in the subset sum. The same argument bounds its normalized count by ∏(1−1/(2p))+O(e^(−5T)+T X^(−3/4)), uniformly in h. The product is ≤exp(−T/8), so the average of |μ̂_n(h)| over 1≤n≤X is O_b((log X)^−1/8), uniformly for 1≤h≤H.

For w=(log X)^−1/16 and X large, take the symmetric unit-height triangular tent on (1−w,1), zero outside, centered at 1−w/2. Its constant Fourier coefficient is w/2. Its Fourier coefficient at h≠0 has magnitude at most min(w/2,2/(π² w h²)); this follows by writing it as the convolution of two interval indicators of length w/2, dividing by w/2 and translating. Thus their absolute sum over all h is O(1), and their tail sum for |h|>H is O(1/(wH)). These bounds also imply absolute convergence, so integration against μ_n is valid termwise. On any inflated integer with {log_b n}≤1−w the tent integral is zero. If their proportion is E, the Fourier bound averaged over all n yields
E w/2 ≤ O_b((log X)^−1/8+1/(wH)),
hence E ≪_b (log X)^−1/16. The excluded top strip {log_b n}>1−w is covered by the earlier geometric count with δ=b−b^(1−w)=O_b(w), giving the same order. This proves the asserted power saving.
