# Five colors suffice and are necessary for the monochromatic fourth-moment threshold

**Primary source:** [original statement](https://arxiv.org/html/2205.04285v2#S1.SS1).

**Scope:** Theorem 1.5 / Remark 1.6 optimization: least uniform color threshold over all connected H is 5, preserving the quantitative exponent for H on at least three vertices; no all-shape optimum claimed.

**Replay:** [074-proof-block-1.py](../replay/074-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Theorem.** Let \(H\) be any fixed simple connected graph on \(r\ge2\) vertices. On an arbitrary graph sequence \(G_n\), color vertices iid uniformly with a fixed integer \(c\ge5\). Write \(Z\) for the centered, variance-standardized monochromatic \(H\)-count and assume the variance is positive. Then \(Z\Rightarrow N(0,1)\) if and only if \(E[Z^4]\to3\). For \(r\ge3\) the original exponent is retained: \(d_{\rm Kol}(Z,N(0,1))\lesssim_{r,c}(E Z^4-3)^{1/20}\). The least uniform threshold over all connected \(H\) is exactly 5. This answers the uniform version of the optimization raised in [Das–Himwich–Mani 2205.04285v2, Theorem 1.5 and Remark 1.6](https://arxiv.org/html/2205.04285v2#S1.SS1), which proved 30 and explicitly raised optimizing the threshold for particular \(H\). It does not determine the threshold separately for every shape, and it does not answer Mani–Mikulincer Question 1.6 for a two-color source.

**Literature comparison.** [Bhattacharya–Fang–Yan 2004.05732, Theorem 1.2 and §4.2](https://arxiv.org/html/2004.05732#S4.SS2) prove the triangle theorem at \(c\ge5\) and counterexamples at each \(c=2,3,4\), which give sharpness uniformly over \(H\). [Bhattacharya–Diaconis–Mukherjee 1310.2336](https://arxiv.org/abs/1310.2336) handle edges for all fixed \(c\ge2\). The later [Athreya et al. 2610.29215v1, Abstract/Theorem 1.1](https://arxiv.org/html/2610.29215v1#S1) handles monochromatic **edges** under a **biased binary** coloring; it does not treat an arbitrary connected \(H\) and \(c\ge5\) uniform colors. The 2026 [monochromatic multiplex paper](https://repository.upenn.edu/server/api/core/bitstreams/803b6f2a-cbd2-46a4-be28-b7c6d6d7b7a5/content) still states the split between the existing triangle 5 and general 30 bounds. Exact indexed searches and a direct [Diderot submissions search](https://projectdiderot.com/) for the exact theorem/authors found no matching proof; these are bounded, not a novelty guarantee.

## Proof

Let \(T\) be the count, \(Y=T-ET\), and \(\sigma^2=\operatorname{Var}Y\). Identify colors with \(\mathbb Z/c\). For a nonzero frequency vector \(u\) with \(\sum_vu_v=0\), its character \(\chi_u\) has coefficient \(b_u=c^{1-r}D_{\mathrm{supp}(u)}\) in \(Y\), where \(D_S\) counts the copies containing \(S\); all other coefficients vanish. Indeed summing \(\chi_u\) over the \(c\) diagonal colors of a single copy gives its stated Fourier expansion. A nonzero support always has size at least 2, and \(b_u=b_{-u}\). By independence, a product of characters has expectation 1 if its vectors sum to zero, otherwise 0. Therefore the coefficient of \(b_{u_1}b_{u_2}b_{u_3}b_{u_4}\) in \(\kappa_4(Y)\) is the all-vector-sum-zero indicator minus the number of perfect pairings pairing opposite vectors. Any pairing forces total zero; at least two different pairings force all four vectors equal up to sign, so every negative term lies in a group with all four supports identical.

For a support \(S\) of size \(d\), that entire identical-support group is \((c^{1-r}D_S)^4 \kappa_4(K_S)\), where \(K_S=\sum_{u\in\Omega_d}\chi_u\) and \(\Omega_d\) is the \(d\)-tuples of nonzero residues summing to zero. Put \(N=|\Omega_d|\). Its variance is \(N\); by symmetry its fourth moment \(\sum_x r(x)^2\) is additive energy, where \(r(x)=\#\{(u,v)\in\Omega_d^2 : u+v=x\}\). Thus Cauchy on the zero-sum subgroup of size \(c^{d-1}\) gives \(\kappa_4(K_S)\ge N^4/c^{d-1}-3N^2>0\). For \(d=2\), \(N^2=(c-1)^2>3c\). For \(d\ge3\), choose \(d-2\) nonzero residues freely and then the next nonzero residue avoiding the at most one value forcing the final residue zero. Hence \(N\ge(c-2)(c-1)^{d-2}\); the ratio \(N^2/c^{d-1}\) is bounded below by \(((c-2)(c-1)/c)^2((c-1)^2/c)^{d-3}\ge (12/5)^2>3\).

We show \(\kappa_4(Y)\gtrsim_{r,c}\) the ordered count of good joins. For a good copy quadruple, retain an inclusion-minimal submultiset of **shared** host vertices satisfying both requirements: every row meets at least two retained vertices, and every split of rows into two pairs is crossed by at least two retained vertices. These are precisely the good-join conditions of Das–Himwich–Mani. Encode each retained vertex by the bitmask of the rows containing it, with row bits \(1,2,4,8\). No mask has multiplicity \(\ge3\), since all checks have threshold 2.

If its minimal mask pattern is \((15,15)\), the good quadruple has a common pair. The total number of such ordered tuples is at most \(\sum_{|S|=2}D_S^4\), controlled by the positive identical-support groups just proved.

Every other minimal pattern has one of the 20 explicit integer circulations in the certificate below. It assigns each incidence a nonzero integer of absolute value at most 4, with all row and column sums zero. Reducing these labels modulo \(c\ge5\) preserves every incidence, and gives four legitimate character frequencies (row sums zero) whose product has mean 1 (column sums zero). There is **no opposite pairing**: any such pairing would require two equal-support row pairs, and the split into these pairs would then force two common columns (or else it violates the two-crossing condition). Two common columns in a minimal pattern force the entire pattern to be \((15,15)\), excluded here. Thus the witness contributes positively with coefficient 1, in a non-identical-support group. Expand the factors \(D_{S_i}\) into choices of ordered \(H\)-copies: for each good tuple fix one witness and count that tuple once inside its selected Fourier configuration. Distinct tuples are distinct terms in this expanded sum, even if they selected the same frequencies. No negative terms occur in these groups; common-pair and no-common-pair bounds use disjoint groups. Including the constant \(c^{4(1-r)}\) proves the claimed control.

For fixed \(H,c\), \(\sigma^2\asymp\sum_{|S|=2}D_S^2\), either by the [DHM variance estimate](https://arxiv.org/html/2205.04285v2#S2) or by using the pair terms for the lower Fourier bound and \(\sum_{S\supseteq e}D_S^2\le D_e\sum_{S\supseteq e}D_S\le2^rD_e^2\) for the upper. The count of 2-shared 2-joins in DHM is comparable to this pair square sum; each copy pair with intersection size at least two is counted between 1 and \({r\choose2}\) times, and fixed-size graph versus ordered-copy multiplicities are bounded. Their Theorem 1.4 now gives \(d_{\rm Kol}\lesssim(\kappa_4(Y)/\sigma^4)^{1/20}\) for \(r\ge3\), and their Theorem 1.7 gives necessity. For \(H=K_2\), the already-cited edge theorem applies when \(e(G_n)\to\infty\); the local pair groups above force this divergence if \(\kappa_4(Z)\to0\) because \(D_S=1\) for edges and the variance is proportional to \(e(G_n)\). The CLT also requires divergence and its necessity for fourth moments follows by degree-two finite-product hypercontractivity. The triangle examples give the lower bound on the uniform threshold.

## Exact finite certificate

The column tuple lists masks in canonical order. The values list incidence labels column-by-column, rows increasing within each column. The verifier enumerates every minimal multiset (only eleven masks with multiplicities in \(\{0,1,2\}\)), quotients by permutations of four rows, asserts the exact pattern set, and checks the signed integer row/column sums and nonzero absolute range. Python 3.10+, no external package.

```python
from itertools import product, permutations

rows = (1, 2, 4, 8)
masks = tuple(m for m in range(1, 16) if m.bit_count() >= 2)
splits = (3, 5, 9)
sig = {m: tuple(int(bool(m & r)) for r in rows)
          + tuple(int(bool(m & r) and bool(m & (15 ^ r))) for r in splits)
       for m in masks}
relab = [{m: sum(1 << p[i] for i in range(4) if m >> i & 1)
          for m in masks} for p in permutations(range(4))]
patterns = set()
for counts in product(range(3), repeat=len(masks)):
    w = tuple(m for m, c in zip(masks, counts) for _ in range(c))
    d = [sum(sig[m][j] for m in w) for j in range(7)]
    if min(d) < 2:
        continue
    if any(all(d[j] > 2 or not sig[m][j] for j in range(7)) for m in w):
        continue
    patterns.add(min(tuple(sorted(p[m] for m in w)) for p in relab))

F = {
(3, 13, 14): (4, -4, -4, 2, 2, 4, -2, -2),
(3, 13, 15): (2, -2, 1, 1, -2, -3, 2, -1, 2),
(7, 11, 13): (2, -1, -1, 1, 1, -2, -3, 1, 2),
(7, 11, 15): (4, -3, -1, -1, 2, -1, -3, 1, 1, 1),
(3, 3, 13, 13): (-2, 2, 2, -2, -1, -1, 2, 1, 1, -2),
(3, 5, 9, 14): (-1, 1, 2, -2, -1, 1, -1, 2, -1),
(3, 5, 9, 15): (2, -2, 1, -1, -1, 1, -2, 2, 1, -1),
(3, 5, 10, 12): (-1, 1, 1, -1, -1, 1, 1, -1),
(3, 5, 10, 13): (-1, 1, -1, 1, -1, 1, 2, -1, -1),
(3, 5, 10, 15): (3, -3, -2, 2, 1, -1, -1, 2, -2, 1),
(3, 5, 11, 13): (2, -2, 2, -2, -1, 2, -1, -3, 2, 1),
(3, 5, 14, 14): (-3, 3, 3, -3, -1, 2, -1, -2, 1, 1),
(3, 7, 12, 13): (1, -1, -3, 1, 2, -1, 1, 2, -1, -1),
(3, 7, 13, 13): (1, -1, -2, 1, 1, 4, -2, -2, -3, 1, 2),
(7, 7, 11, 11): (4, -2, -2, -1, -1, 2, -4, 2, 2, 1, 1, -2),
(3, 3, 5, 9, 12): (-1, 1, 1, -1, -1, 1, 1, -1, -1, 1),
(3, 3, 5, 9, 13): (-1, 1, 1, -1, 1, -1, -2, 2, 1, 1, -2),
(3, 3, 5, 12, 13): (1, -1, -1, 1, 3, -3, 1, -1, -3, 2, 1),
(3, 3, 5, 5, 9, 9): (2, -2, -2, 2, -1, 1, 1, -1, -1, 1, 1, -1),
(3, 3, 5, 5, 10, 10): (-2, 2, 2, -2, 2, -2, -2, 2, 2, -2, -2, 2),
}
assert patterns == {(15,15)} | F.keys()
for ms, ws in F.items():
    k = 0
    rs = [0]*4
    for m in ms:
        cs = 0
        for i in range(4):
            if m >> i & 1:
                t = ws[k]
                k += 1
                assert 1 <= abs(t) <= 4
                rs[i] += t
                cs += t
        assert cs == 0
    assert k == len(ws) and rs == [0]*4
print(len(patterns), len(F))

```

## Specific-shape sharpness: the threshold is 5 for every clique \(K_r\), \(r\ge3\)

For fixed \(r\ge3\) use the disjoint union of a book of \(L\) copies of \(K_r\) glued along a common edge and a complete graph on \(N\) vertices. There are exactly \(L\) copies in the book: a clique cannot use non-anchor vertices on two distinct pages. Given the two anchor colors agree, the book count is \(\mathrm{Bin}(L,c^{-(r-2)})\); otherwise it is zero. Thus the centered book count divided by \(L\) converges in every fixed moment to \(B=c^{-(r-2)}(\mathrm{Bernoulli}(1/c)-1/c)\). Its fourth cumulant is negative for each integer \(c=2,3,4\), by \(p(1-p)(1-6p(1-p))<0\) at \(p=1/c\).

For the complete component, write its color class sizes as \(N_a=N/c+\sqrt N\,U_a\). Its clique count is \(\sum_a\binom{N_a}{r}\). Expand the degree-\(r\) polynomial at \(N/c\); the linear term cancels exactly since \(\sum_aU_a=0\), and the centered count divided by \(N^{r-1}\) tends to a positive constant times \(\chi_{c-1}^2-(c-1)\). In detail, the leading quadratic coefficient after division is \(c^{-(r-2)}/(2(r-2)!)\) multiplying the centered sum of \(U_a^2\); all higher terms vanish in every fixed \(L^p\), by uniform moments of the fixed-dimensional multinomial CLT. The multinomial covariance is \(c^{-1}\) times orthogonal projection onto the zero-sum subspace, giving the stated chi-square limit. Call this limit \(D\); its fourth cumulant is strictly positive.

Take \(L=\lfloor\lambda N^{r-1}\rfloor\) with \(\lambda=(-\kappa_4(D)/\kappa_4(B))^{1/4}\). Independence of the components gives independent limits, moment convergence, and \(\kappa_4(\lambda B+D)=0\). The variance is positive and the limit is not Gaussian (Cramér decomposition theorem, or the finite lower bound on this sum's support). This gives explicit fourth-moment counterexamples for every clique and \(c=2,3,4\), not just triangles. No claim is made that the optimal floor for every fixed shape is 5.
