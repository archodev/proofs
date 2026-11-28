# Uniform padding and shuffling of k-wise independent variables

**Primary:** untitled459, [MO248118, “Can one ‘smooth over’ k-wise independence to get actual independence?”](https://mathoverflow.net/questions/248118/can-one-smooth-over-k-wise-independence-to-get-actual-independence), August 2016. The first n coordinates have uniform k-wise marginals on an alphabet of size a. The remaining m−n are iid uniform, mutually independent of the first block, and all m coordinates are uniformly randomly permuted. The post asks for total-variation smoothing and suggests the group parity example when k=n−1 and the alphabet is exponentially large.

**Complete answer to the question as posed.** For every input law, \(1\le k<n<m\),
\[
d_{\rm TV}(\text{shuffled law},\,\text{uniform})\le
\frac12\left[(a^{n-k}-1)\frac{\binom n{k+1}}{\binom m{k+1}}\right]^{1/2}.
\tag{1}
\]
The bound can be capped by 1. At \(k=n-1\) the sharp worst-case chi-square divergence is \((a-1)/\binom mn\). In the same \(k=n-1\) case, for arbitrary sequences \(2\le n<m\), \(m\to\infty\), the worst-case TV tends to zero **if and only if** \(a=o(\binom mn)\). More precisely, the source's parity example generalized to any finite abelian group of order a has an exact critical limiting TV for \(\lambda=\lim\binom mn/a\in(0,\infty)\):
\[
d_{\rm TV}\longrightarrow \Pr(\mathrm{Poi}(\lambda)=\lfloor\lambda\rfloor).
\tag{2}
\]
In the subcritical range \(\binom mn/a\to0\) this example instead has TV tending to 1. Exact rather than approximate independence occurs precisely when the original n-block is uniform after symmetrizing its own coordinates.

**Priority screen.** Parent independently checked the live official Stack Exchange API: zero answers and four comments clarifying the alphabet and independent padding, no proof. Exact public source/ID and Left To Solve searches found no earlier solution. The variance/decomposition identity for symmetric kernels is classical [Hoeffding, 1948](https://doi.org/10.1214/aoms/1177730196); the application to likelihood and the elementary density cap give the smoothing result. [Ma and Tang, arXiv:2602.05768, §3](https://arxiv.org/html/2602.05768v1#S3) independently use support-incidence ranks and factorial moments for Poisson-like missing probabilities of subset sums over prime fields, counting all nonempty supports rather than a fixed-cardinality slice. This is close prior for the proof *method*, not the same fixed-cardinality, arbitrary abelian-group critical law or its application to the posed shuffling question. No exhaustive priority claim.

## 1. Exact finite-square likelihood decomposition

Let \(Q_j\) be the iid uniform law on j coordinates. We may symmetrize the n-block before padding, as the final shuffle means this has no effect. Denote its symmetric density relative to \(Q_n\) by f. After the shuffle the n special coordinates occupy an independent uniformly random n-subset S of [m]. Thus the output likelihood is
\[
L(x)=\frac1{\binom mn}\sum_{|S|=n} f(x_S).
\tag{3}
\]
Symmetry of f means order on \(x_S\) is immaterial. Write the product ANOVA/Hoeffding expansion
\[
f(x)=1+\sum_{\varnothing\ne T\subset[n]} h_{|T|}(x_T),
\qquad
h_{|T|}=\sum_{J\subseteq T}(-1)^{|T|-|J|} E_{Q_n}[f\mid x_J].
\]
The second formula expresses it for a specific subset T; the kernel depends only on its size by symmetry. Inclusion–exclusion verifies that the components sum to f and that integrating any one coordinate of a nonconstant component gives zero. Components on different coordinate sets are orthogonal by integrating a coordinate that occurs in only one set. Uniform k-coordinate marginals make every indicated conditional expectation with \(|J|\le k\) equal 1, so \(h_j=0\) for \(1\le j\le k\). In (3) each j-subset occurs in proportion \(r_j=\binom nj/\binom mj\) of the summands. Orthogonality in \(L^2(Q_m)\) therefore gives the exact equality
\[
\chi^2(L\,Q_m\|Q_m)
=\sum_{j=k+1}^n r_j\binom nj\|h_j\|^2_{L^2(Q_j)} .
\tag{4}
\]
All \(r_j>0\), giving the exact-independence characterization. For k=0 if interpreted as permitted in the post, the additional stipulated uniform one-coordinate marginals let us use k=1 instead; k≥n is already independent.

For any fixed atom of the original block (and likewise after its symmetrization), its mass is at most the mass \(a^{-k}\) of a specified k-marginal atom. Hence \(0\le f\le a^{n-k}\), and \(\|f-1\|_2^2=E f^2-1\le a^{n-k}-1\). The ratios \(r_j\) are decreasing because \(r_{j+1}/r_j=(n-j)/(m-j)\). Finally TV is \(\frac12 E_{Q_m}|L-1|\), at most half the square root of (4), giving (1). In particular, with \(k=n-1\), \(m\ge n^{1+\epsilon}\), \(a\le e^{Cn}\) for fixed positive \(\epsilon,C\), the bound is \(e^{-\epsilon n\log n/2+O(n)}\), so the claimed negligible error does hold in a polynomial padding regime. Not every polynomial choice is implied; for example, a small linear enlargement can leave \(\binom mn\) below an exponential alphabet.

For an example of nonproduct inputs becoming exactly independent, take \(a\ge3,n\ge2\), linearly independent centered one-symbol functions \(u,v\), and likelihood
\[
1+\eta\big(u(x_1)v(x_2)-v(x_1)u(x_2)\big)\prod_{i=3}^n u(x_i)
\]
for sufficiently small nonzero \(\eta\). It has uniform \((n-1)\)-coordinate marginals, is not product, and its antisymmetric perturbation symmetrizes to zero. In the binary case k=n−1, all admissible input densities are \(1+c\prod_{i=1}^n(-1)^{x_i}\), \(|c|\le1\), because the one-coordinate centered space is one-dimensional. Thus the exact worst-case binary TV is
\[
\frac{1}{2\binom mn}\,E\left|\sum_{j=0}^n(-1)^j\binom{W}{j}\binom{m-W}{n-j}\right|,
\qquad W\sim\operatorname{Bin}(m,1/2),
\]
attained at either parity \(c=\pm1\). This exact finite special case follows immediately by averaging the binary parity product over subsets.

## 2. Parity example and sharp divergence

Let the alphabet be any finite abelian group G of order a, and condition its iid uniform n-block on total sum zero. Given any n−1 coordinates there is exactly one completion and the marginals remain uniform, so this meets k=n−1. Its likelihood before padding is \(f(x)=a\,1_{\sum_{i=1}^n x_i=0}\). Under the uniform output law write \(Y_1,\ldots,Y_m\) for its iid uniform coordinates, \(M=\binom mn\), and set
\[
Z=\#\{S\subset[m]:|S|=n,\ \sum_{i\in S}Y_i=0\},\qquad
\lambda_m=M/a.
\]
The output likelihood is \(L=Z/\lambda_m\). For two distinct equal-size subsets, each has a coordinate missing in the other. Conditioning on the rest, those two coordinates make the two sum constraints independent uniform on G, so the two indicator variables are pairwise independent. Therefore \(EZ=\lambda_m\), \(\operatorname{Var}Z=\lambda_m(1-1/a)\), and exact output chi-square is \((a-1)/M\), attaining (4)'s upper bound. Its TV is exactly
\[
\tfrac12 E|Z/\lambda_m-1|.
\tag{5}
\]
In particular, if \(\lambda_m\to0\), the parity case places output mass 1 on \(\{Z>0\}\), while \(Q_m(Z>0)\le EZ\to0\); hence TV tends to 1. If \(\lambda_m\to\infty\), (1) tends to zero uniformly over all inputs.

## 3. The critical count is Poisson throughout the range of n

Assume \(m\to\infty\), \(2\le n<m\), and \(\lambda_m\to\lambda\in(0,\infty)\), with no additional relation between n and m. Incidence rows \(v_S=1_S\) are binary vectors of length m. Fix r, the order of the factorial moment.

**Typical span lemma.** For fixed \(l\le r\), all but \(o(M^l)\) ordered l-tuples of n-subsets have incidence rank l over every prime field and have no further binary n-incidence row in their span over any prime field or over \(\mathbb Q\). It suffices to prove probability \(1-o(1)\) under independent uniform n-subsets; repetitions are allowed in this sampling and occur with probability \(o(1)\), since \(M\ge m\to\infty\). We use three regimes (any contrary sequence has a subsequence on which \(n/m\) has a limit):

* If \(n/m\to0\), each chosen set has more than n/2 private coordinates (coordinates in that row only), with probability \(1-o(1)\). Indeed the expected fraction of one row covered by any other is at most \((l-1)n/m\), so this is Markov plus a union bound. The private columns give an identity minor and force coefficients of any binary row in the span to lie in \(\{0,1\}\). Selecting two or more coefficients gives more than n ones just on their private coordinates, impossible.
* If \(n/m\to1\), put \(h=m-n\ge1\) and apply the same argument to the complements, obtaining more than h/2 private complement coordinates for each row. Because \(lh<m\) eventually, there is also a column belonging to every original row. The column \(\mathbf1\) together with any \(l-1\) of the complement-private columns \(\mathbf1-e_i\) gives a unimodular minor. For a binary n-row in the span, the sum of its coefficients is 0 or 1 by evaluation on the common all-one column. If 0, the row vanishes outside the union of the complements and has at most \(lh<n\) ones, impossible. If 1, its complement is the same coefficient combination of the complement rows; those have private coordinates and the preceding sparse argument forces a single coefficient 1.
* If \(n/m\to c\in(0,1)\), every one of the \(2^l\) patterns of an incidence column appears with probability \(1-o(1)\). Each fixed pattern with r₁ ones has expected count \(m(n/m)^{r_1}(1-n/m)^{l-r_1}\), bounded below by a positive multiple of m. Its indicators at distinct coordinates are pairwise nonpositively correlated: for each row, either joint inclusion or joint exclusion has probability at most the square of the relevant one-coordinate probability, and the rows are independent. Thus its variance is at most its mean; use Chebyshev and finitely many patterns. The private columns again give an identity minor and coefficients in \(\{0,1\}\). Over \(\mathbb Q\) or any odd characteristic, selecting two coefficients creates value 2 on the column belonging to exactly those two selected rows, contradicting binary values. Over \(\mathbb F_2\), for any fixed selection of j≥2 rows, condition on the XOR T of the first j−1 supports. With probability \(1-o(1)\), \(|T|\) and \(m-|T|\) are both at least \(\delta m\) for some \(\delta>0\): among the first j−1 rows, a first-row-only column and an empty column each occur a positive linear number of times by the same mean-variance estimate. The final selected row U is independently uniform of size n, and \(|T\triangle U|=n\) requires \(|T\cap U|=|T|/2\). This conditional hypergeometric point probability is \(O(m^{-1/2})\) uniformly in the specified range (details below). Hence no selection of at least two rows yields an extra n-row.

For the hypergeometric bound: for fixed \(|T|=o\) and n, its probability at j is \(\binom oj\binom{m-o}{n-j}/\binom mn\). The adjacent probability ratio locates a mode within \(O(1)\) of \(on/m\); indeed the changeover occurs at \((o+1)(n+1)/(m+2)\) within one rounding unit. When o/m and n/m stay bounded away from 0 and 1, all four cells at this mode remain bounded below by a positive multiple of m. Stirling's formula contributes a prefactor \(O(m^{-1/2})\), and entropy concavity gives
\(oH(j/o)+(m-o)H((n-j)/(m-o))\le mH(n/m)\), so the exponential factor is at most 1. This establishes the uniform bound and completes the span lemma.

**Atypical tuples.** For a fixed field and \(l<r\), any r-tuple of *distinct* n-subsets of row rank l must have an atypical basis: a typical basis has no extra n-row in its span. Choose l row positions as basis (at most \(\binom rl\) choices) and retain a system of l pivot columns; every additional row in that span is determined by its l binary entries on those pivot columns, at most \(2^l\) choices each. Thus the number of rank-l r-tuples is \(o(M^l)\). This bound holds uniformly over the fields needed: an integer 0/1 matrix with r rows has all minors of absolute value at most \(r!\); for primes \(p>r!\) its rank equals rational rank. It is enough to union over \(\mathbb Q\) and the finitely many primes ≤r!.

**Group probabilities.** Write \(G=\prod_{p\mid a}G_p\) as the product of its primary components. For an incidence matrix of rank \(l_p\) modulo p, choose a minor of size \(l_p\) with determinant coprime to p. After conditioning on coordinates not in the minor, there is at most one solution of its selected equations on these \(G_p\)-coordinates: using the adjugate, a determinant coprime to p acts invertibly on \(G_p\), so the minor gives an automorphism. Thus the probability all constraints hold is at most \(\prod_{p\mid a}|G_p|^{-l_p}\le a^{-\min l_p}\). If each \(l_p=r\), there are no extra equations and the exact probability is \(a^{-r}\), even if pivot minors differ by prime.

Now compute \(E[(Z)_r]\) by summing the joint probability over ordered distinct r-tuples. Typical full-rank tuples, and all other tuples with full ranks at every prime dividing a, contribute \((1+o(1))M^r/a^r\). For rank minimum \(l<r\), the count \(o(M^l)\) and probability at most \(a^{-l}\) give \(o(1)\) along the assumed scaling. (Rank zero is impossible for nonempty support.) Hence \(E[(Z)_r]\to\lambda^r\) for every fixed r. This implies \(Z\Rightarrow\mathrm{Poi}(\lambda)\) by the ordinary method of moments: ordinary moments are linear combinations of factorial ones, a bounded next moment gives uniform integrability of each lower moment, and the Poisson law is moment-determinate by its finite exponential moments. The argument also gives independent Poisson limits for counts targeting any fixed number of distinct group elements, by mixed factorial moments: the same support cannot hit two targets, and the same rank estimates apply to distinct supports with arbitrary right-hand sides.

The uniform second moment bound from §2 implies uniform integrability of \(|Z/\lambda_m-1|\). Substituting the limit into (5) and putting \(b=\lfloor\lambda\rfloor\), for \(P\sim\mathrm{Poi}(\lambda)\) we have
\[
(2\lambda)^{-1}E|P-\lambda|
=\lambda^{-1}E[(P-\lambda)_+]
=\Pr(P=b),
\]
using \(j\Pr(P=j)=\lambda\Pr(P=j-1)\) on \(j\ge b+1\). This proves (2), including integer λ. Necessity of \(a=o(M)\) for uniform worst-case convergence follows: if \(\lambda_m\) does not go to infinity, pass to a subsequence with \(\lambda_m\) bounded, then to one with a limit in \([0,\infty)\). The parity example has a positive limiting TV there by either §2 or this section.

## 4. Exact replay

This Python script checks the full finite Hoeffding variance transform for several exact rational distributions, and enumerates subset-sum count distributions for small cyclic and noncyclic abelian groups. The asymptotic result is analytic, not numerical.

```python
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod

def make_words(a,n): return list(product(range(a),repeat=n))
def mixed_law(a,raw,eps=F(1)):
    """Uniform on raw words, mixed with iid uniform."""
    Ct=Counter(raw); n=len(raw[0]); N=len(raw)
    return {w: (1-eps)/a**n+eps*F(Ct[w],N) for w in make_words(a,n)}

def chi2_and_tv(a,n,m,mu,k):
    masses=defaultdict(F)
    for w,p in mu.items(): masses[tuple(sorted(w))]+=p
    def f(w):
        h=tuple(sorted(w))
        orbit=factorial(n)//prod(factorial(v) for v in Counter(h).values())
        return masses[h]*a**n/orbit
    # Uniform-integrated marginals of the original and symmetrized laws.
    g=[defaultdict(F) for _ in range(n+1)]
    for w,p in mu.items():
        for j in range(n+1): g[j][w[:j]]+=f(w)*F(1,a**(n-j))
    for j in range(k+1):
        assert all(g[j][w]==1 for w in make_words(a,j))
        if j:
            for I in combinations(range(n),j):
                margin=defaultdict(F)
                for w,p in mu.items(): margin[tuple(w[i] for i in I)]+=p
                assert all(margin[w]==F(1,a**j) for w in make_words(a,j))
    old_chi=sum((f(w)-1)**2 for w in mu)/a**n
    energies=[F(0)]
    for j in range(1,n+1):
        val=F(0)
        for w in make_words(a,j):
            h=sum((-1)**(j-l)*g[l][tuple(w[i] for i in I)]
                  for l in range(j+1) for I in combinations(range(j),l))
            val+=h*h
        energies.append(val*comb(n,j)/a**j)
    assert old_chi==sum(energies)
    I=list(combinations(range(m),n)); M=len(I)
    # Sum over all distinct histograms, keeping the exact multinomial multiplicity.
    chi=tv=norm=F(0)
    from itertools import combinations_with_replacement
    for w in combinations_with_replacement(range(a),m):
        L=sum(f(tuple(w[i] for i in J)) for J in I)/M
        wt=F(factorial(m)//prod(factorial(v) for v in Counter(w).values()),a**m)
        norm+=wt*L; chi+=wt*(L-1)**2; tv+=wt*abs(L-1)/2
    assert norm==1
    assert chi==sum(F(comb(n,j),comb(m,j))*energies[j] for j in range(1,n+1))
    assert 4*tv*tv<=chi
    assert chi<=F(comb(n,k+1),comb(m,k+1))*(a**(n-k)-1)
    return chi,tv

def mod_group_examples():
    counts=0
    for G in [(2,),(3,),(4,),(2,2),(2,3)]:
        elements=list(product(*(range(g) for g in G))); a=len(elements)
        for m in range(3,7):
            for n in range(2,m):
                sets=list(combinations(range(m),n)); M=len(sets)
                dist=Counter()
                for xs in product(range(a),repeat=m):
                    Z=sum(all(sum(elements[xs[i]][j] for i in S)%g==0
                              for j,g in enumerate(G)) for S in sets)
                    dist[Z]+=1
                assert sum(z*c for z,c in dist.items())*a==M*a**m
                assert sum(z*(z-1)*c for z,c in dist.items())*a*a==M*(M-1)*a**m
                tv=sum(abs(a*z-M)*c for z,c in dist.items())*F(1,2*M*a**m)
                assert 4*tv*tv<=F(a-1,M)
                assert tv>=max(0,1-F(M,a))
                counts+=1
    return counts

if __name__=='__main__':
    checked=0
    for a in range(2,5):
        for n in range(2,5):
            for m in range(n+1,8):
                for eps in (F(1),F(3,7)):
                    supp=[w for w in make_words(a,n) if sum(w)%a==0]
                    chi,tv=chi2_and_tv(a,n,m,mixed_law(a,supp,eps),n-1)
                    assert chi==F(a-1,comb(m,n))*eps**2
                    checked+=1
                supp=[(i,)*n for i in range(a)]
                chi2_and_tv(a,n,m,mixed_law(a,supp),1)
                checked+=1
    for m in range(3,8):
        u=(1,-1,0); v=(1,1,-2)
        mu={(i,j):F(1,9)*(1+F(u[i]*v[j]-v[i]*u[j],3))
            for i in range(3) for j in range(3)}
        assert any(x!=F(1,9) for x in mu.values())
        assert chi2_and_tv(3,2,m,mu,1)==(0,0)
        checked+=1
    print('exact Hoeffding / likelihood replay:',checked,flush=True)
    print('exact parity distribution cases:',mod_group_examples(),flush=True)
```

Replay passed: 113 exact rational comparisons for finite Hoeffding identities, including nonuniform antisymmetric densities that shuffle to uniform, and 50 independently enumerated parity-statistic laws across cyclic and noncyclic groups (first two factorial moments and finite TV bounds exact).
