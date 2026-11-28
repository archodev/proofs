# A sign-balancing conjecture fails for a doubled Mersenne sequence

**Exact source and result.** John C, [When can a sequence of positive integers be signed to give eventually at most 1?](https://mathoverflow.net/questions/515847/when-can-a-sequence-of-positive-integers-be-signed-to-give-eventually-at-most-1), October 8, 2026. The primary conjecture assumes a positive-integer sequence (no distinctness requirement), divergence of Σ_n dist(a_n,λZ) for every real λ>1, and limsup a_n/(Σ_{i<n}a_i)<1. It predicts that the minimum absolute signed sum M(n) of each sufficiently long prefix is at most 1. **False**, even for a nondecreasing sequence with limsup exactly 1/2 and linearly divergent distance sums for each fixed λ.

## Counterexample

Take
a = 2, 3,3, 7,7, 15,15, 31,31, …
with an initial 2 followed by a pair of copies of each w_j=2^j−1 for j=2,3,….

The sum S before the pair at level j is
S=2+2Σ_{l=2}^{j−1}(2^l−1)=2^(j+1)−2j−2,
so **2w_j−S=2j≥4**. The first term in each pair has growth ratio w_j/S→1/2; the second's ratio is w_j/(S+w_j)→1/3. Thus the required limsup is 1/2, not merely the boundary value 1 considered in the source.

A sign choice for the two new copies contributes either 0 or ±2w_j. The latter possibilities have total absolute size at least 2w_j−S≥4, whatever the old signs. The former leave exactly the old set of signed sums. Starting from the singleton 2, induction gives M(n)=2 at the end of **every** pair. In fact M(n)=1 at every intermediate one-copy prefix: all sums there are odd, and for j≥3, choosing the initial +2, the two +w_{j−1}, and the new −w_j, with all earlier pairs cancelling, gives 2+2w_{j−1}−w_j=1. For j=2, choose −2+3=1. Hence M(odd n)=2 and M(even n)=1 exactly.

For every λ>1, let d_λ(t)=dist(t,λZ). Then d_λ(1)=min(1,λ−1)>0. The relation w_{j+1}−2w_j=1 and the triangle inequality give
d_λ(w_{j+1})+2d_λ(w_j) ≥ d_λ(1).
Summing over j=2,…,J−1 gives Σ_{j=2}^J d_λ(w_j)≥(J−2)d_λ(1)/3. With two copies each, the required divergence follows, even with a positive linear rate depending on λ. All hypotheses of the posted conjecture hold, but the conclusion fails at every odd n.

The same mechanism starts with any fixed integer D≥2 and doubles w_j from a sufficiently large level J with w_J≥D. Before the pair at j, 2w_j−S=2^(J+1)+2(j−J)−2−D≥D. Thus M remains D at all completed-pair prefixes, with the same ratio limits and distance argument. In particular no universal finite eventual discrepancy bound can replace 1 under the same hypotheses.

## Scope and priority

The direct canonical page displayed no answers. Its comments connect the divergence hypothesis to [Erdős problem 254](https://www.erdosproblems.com/forum/thread/254), a different question about completeness of the infinite finite-sums set; the example here is a counterexample to the explicitly posed signed-prefix criterion, not a claimed resolution of Erdős 254. The source itself only gives a failing example at limsup=1 (outside its conjectural range), not this witness at 1/2. Exact-ID, title, and distinctive mathematical terms produced no earlier exact result; a private numeric-ID search hit only unrelated digits, not work on the post. The auxiliary examples involving consecutive prime powers or nearby primes are not claimed resolved. One exact main-conjecture count.
