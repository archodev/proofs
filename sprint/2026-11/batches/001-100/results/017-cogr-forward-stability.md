# Sharp forward-stability asymptotics for cograssmannian permutations

**Primary source:** [original statement](https://arxiv.org/html/2604.02964#S7).

**Scope:** Conj. 7.7(b): E FS=n+√(n/π)−1/2+O(n^(−1/2)), with the limit law for the scaled offset.

Source: Hardt, Hodges and Yin, [arXiv:2604.02964v2, Conjecture 7.7(b)](https://arxiv.org/html/2604.02964#S7). **Full proof**, with stronger error term:

    E[FS(u,v)] = n + sqrt(n/π) − 1/2 + O(n^(−1/2))

for independent uniform coGrassmannian permutations of size n. The normalized offset also converges in distribution to |N(0,1/2)|. A public exact-phrase search found the primary conjecture and cross-linked restatements, not a separate solution; no priority claim.

## 1. Encode inverses by fair Bernoulli subsets

A Grassmannian permutation is the concatenation of the increasingly sorted subset V of [n] and its increasingly sorted complement. Every nonidentity permutation has exactly one such representation (cut at its unique descent). The identity has n+1 subset representations V=[k], 0≤k≤n. Thus a uniformly random subset, followed by inverse permutation, gives every nonidentity coGrassmannian permutation weight 2^(−n) and gives the identity weight (n+1)2^(−n). This differs from the uniform law by O(n2^(−n)) in total variation. Since the stability formula gives FS≤2n, the difference in expectations for independently sampled pairs is O(n²2^(−n)). We work in the subset model until the end.

For a subset V let its indicator word be B_1,...,B_n. The inverse permutation has entries rank_V(j) at positions j∈V and |V|+rank_{V^c}(j) at positions j∉V. Consequently every zero bit is a record, and a one bit is a record exactly when no earlier zero has occurred. If L_B is the length of the initial run of ones, the nonrecord indicator is exactly χ_j=B_j−1_{j≤L_B}. These facts also hold for identity representations.

For the two independent words B,C, define, in reverse order,

    S_t = sum_{j=n−t+1}^n (B_j+C_j−1),
    S'_t = sum_{j=n−t+1}^n (χ_j(u)+χ_j(v)−1),
    M_n = max_{0≤t≤n} S_t,   M'_n = max_{0≤t≤n} S'_t.

Thus S is an iid lazy symmetric walk with probabilities (1/4,1/2,1/4) at increments (−1,0,1), and S' only subtracts the leading-one corrections at the end of that reversed walk.

Let D be the number of common terminal zeros in the two words: P(D≥d)=4^(−d) for d≤n. Outside the event that either sampled permutation is identity (probability O(n2^(−n))), their maximum individual support size is n−D. Indeed, if J is the last one in a nonidentity word, then positions >J of its corresponding Grassmannian permutation are fixed, but position J is moved: J>|V|, and the increasing complement contributes its last entry below J there. The inverse has the same set of fixed positions. The source stability formula at i=n+1−t now gives the **actual** offset H_n=FS−n as max_{D≤t≤n}S'_t, rather than M'_n, off that exponentially rare event.

## 2. Exact reflection mean and a useful local bound

For the lazy walk use the usual discrete reflection bijection: on paths which hit positive integer k but finish below k, reverse all increments strictly after the first hit. This maps them bijectively to paths finishing strictly above k and preserves probability, including when increments are zero. Thus P(M_n≥k)=P(S_n≥k)+P(S_n>k). By symmetry, summing over k yields

    E M_n = E|S_n| − (1−P(S_n=0))/2.

Here S_n has the distribution Binomial(2n,1/2)−n. The elementary identity E|S_n|=n binom(2n,n)4^(−n) follows by summing the telescoping terms (j−n) binom(2n,j)=n[binom(2n−1,j−1)−binom(2n−1,j)] for j>n. Therefore

    E M_n = (n+1/2) binom(2n,n) 4^(−n) − 1/2
           = sqrt(n/π) − 1/2 + O(n^(−1/2))

by the central binomial estimate. Also, for every m≥0 and N≥0, reflection gives P(M_N≤m)=P(−m−1≤S_N≤m), which is at most c(m+1)/sqrt(N+1) by the largest binomial point probability. The drawdown M_N−S_N has the same law as M_N, by reversing and negating the iid steps.

## 3. The leading-one correction has expectation only O(n^(−1/2))

Let L=max(L_B,L_C). The raw and corrected walks agree through time n−L, and the maximal loss is ≤L_B+L_C≤2L. Conditional on L=ell<n, that condition is determined by the first ell+1 bits of both original words, so the first N=n−ell−1 reverse steps remain iid. A nonzero loss M_n−M'_n implies that the maximum must beat the first-N maximum during the remaining ell+1 reverse steps, each of size at most 1. In particular the drawdown M_N−S_N≤ell+1. Consequently for ell≤n/2 the conditional probability of positive loss is ≤c(ell+2)/sqrt(n) by §2. Since P(L≥ell)≤2·2^(−ell), the expectation bound follows by summing 2ell times that probability and discarding ell>n/2 with exponentially small error.

## 4. Removing the unsupported final-size padding also costs only O(n^(−1/2))

On the nonidentity-pair event, S'_t=−t for t≤D, so 0≤M'_n−H_n≤D, and this loss can be positive only if S'_t<0 for all t≥D. Set N=⌊n/2⌋. Except when L>n−N (exponentially unlikely), S'_t=S_t for t≤N. For D=d≤n/4, condition on the d initial reversed 00 pairs and then the first non-00 pair. The latter contributes a step β∈{0,1}, so S_{d+1}=−d+β; the remaining steps up to N are iid, unaffected by this conditioning. If all values from t=d through N are negative, the subsequent walk starting at d+1 must have maximum at most d. Thus the probability of this necessary event is at most c(d+1)/sqrt(n) by §2. Summing against d and the geometric tail 4^(−d) proves the expected loss is O(n^(−1/2)). Cases D>n/4, L>n−N or an identity permutation have exponentially small probability and contribute at most O(n) times their probability. Conditioning on the no-long-leading-run event is not required inside the bound: simply bound the raw necessary event without that extra condition and separately discard its exponentially rare complement.

Therefore E H_n=E M_n+O(n^(−1/2)). Uniform transfer gives the stated expansion, proving the original conjecture with an explicit constant term. Reflection plus the binomial central limit theorem gives M_n/sqrt(n)→|N(0,1/2)|; the boundary corrections vanish at that scale in probability, and uniform transfer applies to the limiting distribution also.


## 5. Sharper exact middle-walk decomposition and third asymptotic term

A stronger observation gives an exponentially accurate finite expression and an easier route to all stated asymptotics. Keep L=max(L_B,L_C), and define K=L+D+2. The final L+1 increments of the corrected reverse walk, corresponding to original j≤L+1, are all nonpositive: for j≤L at least one word has its leading-one bit subtracted, while at j=L+1 a word with leading run of length L has its first zero. In either case at most one of the two nonrecord marks can be 1. Therefore the maximum can ignore that final block.

At the other end, for t≤D the corrected path equals −t. On the event K≤n, the next increment, at t=D+1, is an uncorrected step β∈{0,1}, because its pair is the first non-00 pair and it lies before the discarded tail. It never decreases the path. With the unsupported region t<D omitted, the exact true offset for a nonidentity pair is consequently

    H_n = −D + β + M_{n−K}^{middle}.

The middle steps are independent lazy steps conditional on the inspected boundary bits. Indeed, the original first L+1 pairs determine L, and the last D+1 pairs determine D and β; when K≤n these blocks are disjoint. Their joint law at any lengths with K≤n is exactly the corresponding part of the product law of independent infinite boundary scans. In that product law L is the maximum of two iid geometric zero-based lengths with tail 2^(−ℓ); D is geometric zero-based with tail 4^(−d); and β is Bernoulli(1/3), independent of D and of L. Their pmfs are

    P(L=ℓ)=2^(−ℓ)−(3/4)4^(−ℓ),  P(D=d)=(3/4)4^(−d).

The probability K>n is O(2^(−n)) since L has that geometric tail and E[2^D] is finite. On identity or overlap the original bounded offset contributes at most O(n²2^(−n)); the modeled variables on K>n contribute at most O(n2^(−n)) in expectation by the same geometric bounds. Since E[−D+β]=−1/3+1/3=0, writing h_m=E[M_m] and h_0=0 gives

    E[FS]−n = E[h_{max(0,n−K)}] + O(n²2^(−n))

also for the uniform law. Analogously the offset distribution is within O(n2^(−n)) in total variation of −D+β+M_{max(0,n−K)}, sampled by first drawing independent boundary variables and then a fresh lazy walk. This distribution strengthens the coupling; the preceding Sections 3–4 are an independent way to bound expectation corrections.

Now E L=2−1/3=5/3 (the minimum of the two leading runs has tail 4^(−ℓ)), so E K=4. Stirling's expansion of the exact reflection mean gives h_m=√(m/π)−1/2+3/(8√(π m))+O(m^(−3/2)). Expanding for K≤n/2 and using finite moments of K, with complementary event exponentially small, proves the still sharper result

    E[FS] = n + √(n/π) − 1/2 − 13/(8√(π n)) + O(n^(−3/2)).

The middle-length formula can be expanded further to any fixed order if desired. Its generating function before the exponentially small correction is the product of the K probability generating function z²[1/(1−z/2)−(3/4)/(1−z/4)]·[(3/4)/(1−z/4)] and the lazy-maximum expectation function (1/2)[(1−z)^(−3/2)−(1−z)^(−1)]. In particular the mean conjecture follows without invoking a functional limit theorem.


## 6. Exact finite expectation for every n

The disjoint-block formula covers every pair of nonidentity words: the word attaining L needs at least one zero followed by a later one, so L+2≤n−D automatically. Here is an exact finite integer formula, including identity bookkeeping. Let m=n−ℓ−d−2, C_m=binom(2m,m), and sum over ℓ,d≥0 with ℓ+d≤n−2. Define

    Z_n = ∑ (4·2^ℓ−3) [3(2m+1)C_m−(6d+1)4^m]/2.

This is exactly the sum of the boundary-model offset −D+β+M_m over all original bit-word pairs with nonoverlapping inspected ends, by multiplying the boundary probabilities and reflection mean by 4^n. It includes some pairs represented by one identity word 1^k 0^(n−k). Paired with a nonidentity word of support j, the inspected ends are disjoint exactly when k≤j−2, giving j−1 identity representations, each with model offset j−n. Indeed D=n−j in these cases, and with just one nonidentity permutation the corrected increments never increase. Two identity words never have disjoint blocks. There are N_j=2^(j−1)−1 nonidentity words of support exactly j, each uniquely representing its permutation. To obtain the true uniform sum, remove those j−1 pseudo-representations per nonidentity word and add the actual single identity pairing each way, plus the both-identity offset 1−n. Therefore

    E[FS]−n = [Z_n + 2∑_{j=2}^n (2^(j−1)−1)(2−j)(j−n) + 1−n] / (2^n−n)^2.

Independent direct enumeration of distinct inverse permutations and exact record maxima agrees through n=11; offset numerators from n=1 to 11 are 0, 0, 8, 68, 407, 2130, 10436, 49163, 225391, 1012315, 4473886.
