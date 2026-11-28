# Exact and asymptotic distance laws for uniformly random balanced assignments

## Primary source and result

Steve, [MO266237, Random Balanced Assignment](https://mathoverflow.net/questions/266237/random-balanced-assignment), Apr. 3, 2017. Let N=bK, with a fixed assignment τ of exactly b labels to each of K classes, and let σ be uniformly chosen from all balanced labeled assignments. The distance d is the number of mismatches minimized over relabelings of the K classes. The original question asks for its distribution. Below we give the exact finite law for all b,K, a formula not requiring an assignment maximization inside its terms, explicit simplifications for K=2 and b=2, and both principal limiting regimes.

- With K fixed and b→∞, [N(1−1/K)−d]/√N converges to the maximum of explicit correlated Gaussian permutation sums (a half-normal of scale 1/2 for K=2).
- With b fixed and K→∞, (b−1)K−d converges to Poisson((b−1)²/2). The sparse limit is not automatic from counting repeated entries; the perfect matching can collect all double entries simultaneously with high probability, as proved below.
- No asymptotic claim for an arbitrary joint growth of b and K is needed for the exact finite distribution.

## 1. Exact finite laws

Write A_ij=|τ⁻¹(i)∩σ⁻¹(j)|, so its row/column sums are all b. The known assignment reduction gives M=N−d=max_π Σ_i A_(i,π(i)). For any nonnegative integer table A with these margins, the mass is

    P(A) = (b!)^(2K)/(bK)! · ∏_(i,j) 1/A_ij!.

Indeed each left block independently has b!/(∏_j A_ij!) ways to label its members once its counts are specified. Then divide by the number N!/(b!)^K of balanced labeled assignments. The following polynomial-time method for fixed K computes the entire distance pmf: enumerate the (K−1)² upper-left entries from {0,...,b}, force the border from the margins, discard infeasible tables, compute the assignment maximum, and add the integer multinomial product to the distance bin. Divide once by N!/(b!)^K at the end. There are at most (b+1)^((K−1)²) candidate tables, which is polynomial rather than exponential in the number of labels when K is fixed.

Here is also an explicit coefficient formula for the cdf without a matching computation inside its terms. Let P_h be the finite set of integer pairs (u,v), with
−(K−1)b≤u_i≤b, 0≤v_j≤(K−1)b, Σ_i u_i+Σ_j v_j≤h.
For a nonempty subcollection S⊆P_h set c_ij(S)=min(b,min_(u,v∈S)(u_i+v_j)). Then

    P(M≤h) = (b!)^(2K)/(bK)! · [∏_i x_i^b ∏_j y_j^b]
       Σ_(∅≠S⊆P_h) (−1)^(|S|+1)
          ∏_(i,j) Σ_(l=0)^(c_ij(S)) (x_i y_j)^l/l!.

A negative cap gives an empty sum and hence zero; if P_h is empty its probability formula is zero. Differences give the pmf of M and thus d. The cdf formula follows by inclusion–exclusion once we show M≤h iff A_ij≤u_i+v_j for some pair in P_h. The backward implication is immediate by summing along a permutation. For existence, reorder columns so an optimal permutation is the diagonal. The directed edge i→j of weight A_ij−A_ii belongs to no positive-weight directed cycle, since such a cycle would improve the assignment. Let v_j be the maximum path weight over all paths ending at j and starting at any vertex (length-zero allowed). Removing nonpositive cycles shows a simple path suffices, hence 0≤v_j≤(K−1)b, and v_j−v_i≥A_ij−A_ii. Setting u_i=A_ii−v_i gives the bounds, inequalities and Σ(u_i+v_i)=M. Permute the v's back for the original column order. For each collection of inequalities, the coefficient in the formula sums exactly the table weights with those cell caps.

Special cases:
- K=2: with T~Hypergeom(2b,b,b), d=2 min(T,b−T), so for 0≤j≤floor(b/2),

      P(d=2j) = (2−1_(2j=b)) C(b,j)^2 / C(2b,b).

- b=2: if S=K−d, its exact probability generating polynomial is

      E[z^S] = Σ_(t=0)^K C(K,t)^2 t! 2^t (2K−2t)!/(2K)! · (z−1)^t.

  Indeed in the configuration representation in §3, every parallel pair is an isolated two-edge component, and the remaining regular graph has a perfect matching. Thus S is the number of parallel pairs. Choose t distinct left and right vertices and biject them in t! ways; each of their two stubs has two possible bijections with the opposite pair. This gives the displayed factorial moments E[C(S,t)].
- When K=1 or b=1, every assignment agrees up to labels and d=0.

## 2. Fixed number of blocks: Gaussian assignment maximum

Fix K≥2 and let N=bK→∞. Let Z=(A−(N/K²)J)/√N, where J is the all-ones matrix. Z lies in the real subspace H of matrices of zero row and column sums, of dimension (K−1)². Uniformly for Z in a fixed bounded set, Stirling in the exact law gives a mass proportional to

    (1+O_K,R(N^(−1/2))) exp(−K² ||Z||_F²/2),

where the proportionality constant depends on N,K but not the table. The linear terms in the log factorials cancel since the entry deviations sum to zero, and the leading quadratic term is Σ_(ij)(A_ij−N/K²)²/(2N/K²). Equivalently the constant is (2πN)^(−(K−1)²/2) K^(K²−K), by keeping the Stirling prefactors. The first (K−1)² free entries have a translate of the lattice of mesh 1/√N, and each bounded set of these coordinates gives feasible tables for large N, since the forced border deviations are O_K(√N) while the center cell size grows linearly in N. Thus Riemann sums give a Gaussian density proportional to the displayed exponential on H. Tightness follows also directly: each cell is hypergeometric with variance O_K(N), giving E||Z||²=O_K(1). Consequently

    Z ⇒ P W P / K,            P=I−J/K,

where W has independent standard Gaussian entries, since X↦PXP is the orthogonal projection onto H. Taking the continuous maximum over the finitely many permutations yields

    [N(1−1/K)−d]/√N ⇒ Y_K,
    Y_K = (1/K) [max_π Σ_i W_(i,π(i)) − (1/K) Σ_(i,j) W_ij].

This gives the complete non-Gaussian law beyond the informal scale in the MO comment. It has no atoms because an equality of a finite maximum to a value forces at least one nondegenerate Gaussian linear form to equal it. K=2 gives Y_2=|Normal(0,1)|/2. Uniform integrability of the normalized distances follows from max-permutation sum bounded by √K ||Z||_F and its uniform second moment, so
E[d]=N(1−1/K)−√N E[Y_K]+o(√N).

The fixed-K exponentially rare small-distance tail is also explicit. For α∈(1/K,1],

    lim_(N→∞) (1/N) log P(d≤N(1−α))
           = −D(Bern(α)||Bern(1/K)).

Indeed uniform Stirling for all tables, including zeros, gives log P(A)=−N Σ_ij (A_ij/N)log(K² A_ij/N)+O_K(log N). For any one permutation whose sum is at least αN, grouping its K cells versus the remainder gives an entropy lower bound by the binary relative entropy at α (log-sum and monotonicity); polynomially many tables and K! permutations leave the bound unchanged exponentially. For a matching lower bound choose every diagonal entry ceil(αb), and use a circulant off-diagonal table distributing b−ceil(αb) as evenly as possible across the K−1 cyclic offsets. It has exactly the margins and the limiting entropy equals the binary one.

## 3. Fixed block size: Poisson sparse assignment excess

A uniform perfect pairing of the bK labeled left stubs to bK labeled right stubs (b stubs per class) has exactly the law of A: grouping the right stubs by their classes gives the uniform balanced labeling. Forgetting parallel copies, its support always has a perfect matching (Hall, since the b stubs per left vertex must be accommodated by at least that many right vertices). Hence M≥K.

### 3.1 Classical collision limit

Let T=Σ_ij C(A_ij,2), the number of unordered parallel edge pairs. In the t-th factorial moment, count ordered lists of t distinct marked double-stub events. If their 2t vertices are all distinct across the events, there are
(K)_t² [2 C(b,2)²]^t
ways to specify the list and all its stubs. Its probability is 1/(bK)_(2t). Their contribution tends to ((b−1)^2/2)^t. In every other consistent pattern the number e of distinct prescribed paired edges exceeds its number v of distinct endpoints: each distinct cell requires at least two edges, and either two cells share an endpoint, or a single cell with two different marked list events requires at least three edges. For fixed b,t the finite pattern types with v endpoints have O(K^v) embeddings, each with probability O(K^−e), so the total is O(1/K). This standard factorial-moment argument proves convergence of T to Poisson((b−1)^2/2), and also shows that with probability 1−o(1) every repeated cell is double and their endpoints are disjoint (use the overlapping patterns for t=2). The case b=1 has T=0 identically.

### 3.2 Residual Hall lemma

For b≥3 fixed and any fixed L, a uniform bipartite configuration on n vertices per side, all degrees b except for an equal number ℓ≤L per side of degree b−1, has a perfect matching with probability 1−o(1) uniformly over the locations of the defects. Here are explicit details.

A Hall failure implies some set S of s vertices on one side whose neighbors lie in an (s−1)-set U on the other. We may assume s≤(n+1)/2 by switching to the complement of U if necessary. Put p=bs−a_S and q=b(s−1)−a_U, where a counts defective vertices. With total M_0=bn−ℓ stubs on each side, this event has probability C(q,p)/C(M_0,p), interpreted as zero if p>q.

For each bounded s, choices of S with a_S defects number O(n^(s−a_S)), choices of U number O(n^(s−1)), and individual probability is O(n^(−p)) since p,q are bounded. Thus the probability union over such S,U is O(n^(−(b−2)s−1)). For arbitrary s in the specified range, q−p≤L in any nonzero term, and
C(bn,bs)≤2^L(bn)^L C(M_0,p)
by splitting the choice among the ℓ deleted stub labels and comparing each adjacent binomial-coefficient ratio by at most bn. Consequently the union at any given s is at most
2^L(bn)^(2L) C(n,s)^2/C(bn,bs)≤2^L(bn)^(2L) C(n,s)^(2−b),
using C(n,s−1)≤C(n,s) and C(bn,bs)≥C(n,s)^b (choose s from each of b groups of n). Choose a fixed cutoff s_0 with (b−2)s_0>2L+2. For s≥s_0 up to (n+1)/2, monotonicity of C(n,s) up to the middle bounds the sum over these s by o(1); handle smaller s by the fixed-size estimate. Doubling the bounds for the two sides completes the lemma.

### 3.3 Collecting every double entry simultaneously

Condition on an arbitrary fixed list of t vertex-disjoint prescribed double-stub matches and delete the t endpoints on each side. Expose all remaining edges incident to the deleted vertices. There are at most t(b−2) cross edges in each direction. With probability 1−O(1/K), uniformly in such lists for bounded t, no surviving vertex loses more than one stub: the mates of any two given exposed stubs on one side are uniformly chosen distinct opposite stubs, and the chance their surviving vertex agrees is O(1/K). After exposure the remaining pairing is uniform conditional on the exposed pairs, and its numbers of degree b−1 vertices agree on the two sides since they originally have equal total degree and each internal removed edge is counted on both sides. The lemma therefore gives a residual perfect matching with conditional probability 1−o(1).

The total union probability over all possible lists of t specified disjoint double events is at most o(1) times the expected total number of occurring such lists, bounded O(1) for any fixed t by the preceding factorial-moment computation. Restrict first to T below a fixed large constant, and then let that constant grow, using tightness of T. On the disjoint-double event the actual list of all parallel pairs is one of the lists considered. It follows that with probability 1−o(1), there is a full assignment attaining K+T by using all double cells and a support perfect matching on the remainder. The converse bound M≤K+T holds always, since the contribution beyond weight 1 in any cell is at most its unordered parallel-pair count. Thus M−K=T with high probability. For b=2 all parallel pairs are isolated components and the same equality holds exactly. This proves the sparse limit, as well as mean
E[d]=(b−1)K−(b−1)^2/2+o(1) and variance tending to (b−1)^2/2, by domination by T and bounded moments of higher order from the factorial moment estimates.

## Priority and replay

The canonical MO page and independent official Stack Exchange API confirm zero posted answers; the only comment (Ben Barber, #689552) gives informal fixed-K concentration at the scale N(1−1/K)+O(√N), not the limiting law. Full private project, exact source/title searches, and LeftToSolve had no duplicate. The overlap-to-assignment reduction is classical, see [Konovalov–Litow–Bajema, Partition-distance via the assignment problem](https://academic.oup.com/bioinformatics/article/21/10/2463/208566). [Denœud, Transfer distance between partitions (2008)](https://doi.org/10.1007/s11634-008-0029-0) formally studies the general metric and uses experimental distribution comparisons; [Felipe et al. (2019)](https://link.springer.com/content/pdf/10.1007/s00285-019-01365-0.pdf) explicitly describes that work as simulation and has a different phylogenetic min-over-splits null problem. The classical Poisson parallel-edge component of §3.1 is credited, cf. [Angel–van der Hofstad–Holmgren, Limit laws for self-loops and multiple edges in the configuration model](https://arxiv.org/abs/1603.07172); what matters here additionally is a matching that collects them all. No exact balanced result or these two limiting assignment laws surfaced in the targeted screen, not a guarantee of novelty.

This standard-library Python verifies the finite table law against 117,876 directly enumerated balanced assignments, including the explicit two-block and two-per-block formulas. The limiting laws are proved independently above.

```python
from collections import Counter
from itertools import combinations,permutations
from math import comb,factorial,prod
from fractions import Fraction as F

def compositions(b,k):
    if k==1:
        yield (b,)
    else:
        for x in range(b+1):
            for r in compositions(b-x,k-1):
                yield (x,)+r

def tables(b,k):
    rows=list(compositions(b,k))
    def rec(left,m):
        if left==1:
            yield (m,)
            return
        for row in rows:
            if all(x<=y for x,y in zip(row,m)):
                for T in rec(left-1,tuple(y-x for x,y in zip(row,m))):
                    yield (row,)+T
    yield from rec(k,(b,)*k)

def lists(b,k):
    def rec(available,j,s):
        if j==k:
            yield tuple(s)
            return
        for I in combinations(available,b):
            ss=s.copy()
            for i in I: ss[i]=j
            yield from rec([v for v in available if v not in I],j+1,ss)
    yield from rec(list(range(b*k)),0,[-1]*(b*k))

total=0
for b,k in [(1,4),(5,2),(3,3),(2,4),(2,5)]:
    n=b*k
    PP=list(permutations(range(k)))
    A=Counter(); B=Counter()
    for T in tables(b,k):
        M=max(sum(T[i][p[i]] for i in range(k)) for p in PP)
        wa=prod(factorial(b)//1 for _ in range(k))
        wa//=prod(factorial(v) for row in T for v in row)
        A[n-M]+=wa
    for s in lists(b,k):
        d=min(sum(s[i]!=p[i//b] for i in range(n)) for p in PP)
        B[d]+=1
        total+=1
    assert A==B and sum(A.values())==factorial(n)//factorial(b)**k
    if b==2:
        C=[sum(F(comb(k,t)**2*factorial(t)*2**t*factorial(2*k-2*t),
                 factorial(2*k)) * comb(t,j) * (-1)**(t-j)
               for t in range(j,k+1)) for j in range(k+1)]
        assert all(C[j]==F(B[k-j],sum(B.values())) for j in range(k+1))
    if k==2:
        assert all(F(B[2*j],sum(B.values()))==
                   F((2-(2*j==b))*comb(b,j)**2,comb(2*b,b))
                   for j in range(b//2+1))

print(total,"balanced assignments replayed against the exact table law")
```
