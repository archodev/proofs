# Sharp upper tail for sparse marked boards and a uniform random permutation

## Exact source and result

David Harris, [MO374584, Number of cells in array covered by a random permutation](https://mathoverflow.net/questions/374584/number-of-cells-in-array-covered-by-a-random-permutation), Oct. 21, 2020. For a marked board A contained in [n]×[n], with a=|A|=αn and fixed 0≤α≤1, let X count marked cells occupied by a uniform permutation π. For each fixed integer r≥2 the question asks whether the asymptotic maximum of P(X≥r) is the upper tail of a Poisson(α), as suggested by a partial diagonal.

**Yes.** Uniformly in all boards with a≤n, and all integers r≥2,

    P(X≥r) ≤ P(Poi(a/n)≥r) + e²/n.

A partial diagonal attains that Poisson tail to absolute error at most (e²+1)/n. In particular for a/n→α the sharp limiting maximal probability is the Poisson(α) tail; for α>0 this implies the asked multiplicative bound. The theorem is asymptotic: for every odd n≥3, a board with n cells beats the full diagonal at r=2 by exactly 1/n!, as shown below.

## 1A. Uniform O(1/n) comparison using the matching polynomial

Let R(t)=Σ_k R_k t^k, where R_k counts k matchings of marked cells viewed as row-column edges. The classical [Heilmann–Lieb theorem](https://doi.org/10.1007/BF01877590) says the graph's matching polynomial x^(2n)R(−1/x²) is real-rooted, so all roots of R are negative and R(t)=∏_i(1+q_i t) with q_i≥0 (pad to n entries with zeros). Its coefficient of t is Σ_i q_i=a; thus p_i=q_i/n are probabilities summing to λ=a/n≤1. The independent sum Y of Bernoulli(p_i) has E C(Y,k)=R_k/n^k exactly, whereas X has E C(X,k)=R_k/(n)_k. The birthday-bound and coefficient inversion below apply with B=0, giving d_TV(X,Y)≤e²/n. In particular, no bound on individual row or column degrees is needed. Sections 1B and 2 also give an elementary standalone proof with slightly weaker error.

## 1B. Elementary O(1/√n) comparison without matching-polynomial real-rootedness

Regard each marked cell as an edge between the row and column vertices of a simple bipartite graph. Assign every edge to its endpoint with higher degree; make ties by assigning to the row. The groups of edges assigned to any given vertex are stars and partition the board. For each group of size s_i let Y_i be an independent Bernoulli(s_i/n) and set Y=sum Y_i. The mean of Y is λ=a/n≤1.

Let R_k be the number of k-edge matchings, and T_k the number of k-edge subsets chosen from distinct groups. A uniform permutation contains each fixed k-matching with probability 1/(n)_k, where (n)_k=n(n−1)...(n−k+1). Consequently

    E C(X,k) = R_k/(n)_k,     E C(Y,k) = T_k/n^k.       (1)

For k=0 or 1 these coincide. The factorial/rook-to-hit identity for X is classical (see priority section); the approximation and degree orientation below avoid assuming degrees are small.

Let B count conflicting pairs of edges from distinct groups, where conflicting means sharing a vertex. At their shared vertex v, at least one edge was assigned away from v (otherwise both would lie in its one group). Charge a pair to an away-assigned incident edge, allowing overcounts. Each edge uv assigned to the higher-degree endpoint creates at most min(d_u,d_v) charges at its other endpoint. Therefore

    B ≤ Σ_uv min(d_u,d_v)
      ≤ Σ_uv √(d_u d_v)
      ≤ √( a Σ_uv d_u d_v )
      ≤ a^(3/2).

Every sum here is over actual marked edges, except that to bound Σ_uv d_u d_v we can sum over the full row-column Cartesian product, getting (Σ_rows d_u)(Σ_cols d_v)=a². Every matching is a choice of distinct groups, while each invalid distinct-group k-selection contains a conflicting pair. For 2≤k≤a,

    0≤T_k−R_k≤ B C(a−2,k−2) ≤ B n^(k−2)/(k−2)!.

For the denominator correction, R_k/(n)_k≤C(a,k)/(n)_k≤1/k!. The birthday union bound gives 1−(n)_k/n^k ≤ k(k−1)/(2n), so

    0≤R_k/(n)_k−R_k/n^k ≤ 1/(2n (k−2)!).

It follows by the triangle inequality, for all k≥2 (both moments vanish when k>a), that

    |E C(X,k)−E C(Y,k)| ≤ (B/n²+1/(2n))/(k−2)!.

For a variable Z supported on {0,...,a}, its probability polynomial satisfies E[z^Z]=Σ_k E[C(Z,k)](z−1)^k. The sum of absolute coefficients of (z−1)^k is 2^k. Taking one-half of the sum of absolute coefficient differences yields

    d_TV(X,Y) ≤ ½ Σ_{k≥2} 2^k (B/n²+1/(2n))/(k−2)!
              = 2e²(B/n²+1/(2n)).                       (2)

This is uniform over the board and does not require a stochastic limit theorem. In the partial diagonal case B=0; all Y parameters equal 1/n. The total variation distance between Bernoulli(p) and Poisson(p) is p(1−e^(−p))≤p²: the Bernoulli excess occurs only at outcome 1. Replacing independent summands one at a time (convolution cannot increase TV), d_TV(Y,Poi(λ))≤Σ_i p_i²≤1/n on the partial diagonal. This proves the lower/error claim even for varying r. For a/n→0, a complementary multiplicative bound is P(X≥r)≤C(a,r)/(n)_r from (1), no comparison to a positive constant needed.

## 2. Largest-Bernoulli splitting gives Poisson upper tails at mean at most 1

The independent-variable tail comparison is a known consequence of Hoeffding's exact binomial comparison; here is a direct proof specific to mean at most 1.

Let p>0 be the largest success probability, and W the sum of the other independent Bernoullis with parameters p_j≤p. If p=1, W=0 by the mean bound. Otherwise put θ_j=p_j/(1−p_j). Then

    Σ_j θ_j ≤ (λ−p)/(1−p) ≤ 1.

If e_j are elementary symmetric polynomials in these odds, then P(W=j)=P(W=0)e_j, and
`(j+1)e_{j+1} = Σ_{|I|=j} θ_I Σ_{i∉I} θ_i ≤ e_j`.
Thus P(W=j+1)≤P(W=j)/(j+1) and in particular the pmf is nonincreasing; this is also true when W=0.

Replace the one variable of probability p by two independent variables of probability p/2. Expansion of the probabilities of 0, 1, 2 successes shows that the change in the probability of at least r successes in the full sum is

    (p²/4) (P(W=r−2)−P(W=r−1)) ≥ 0          for every r≥2.

Repeat, always splitting a current largest p. The sum of squared parameters decreases by p²/2 at each move, so the largest parameter tends to zero. The one-variable TV inequality above implies convergence to Poisson(λ): at each step the TV distance is at most Σ_i p_i²≤λ max_i p_i. Consequently P(Y≥r)≤P(Poi(λ)≥r). Combine with §1A for the sharp stated error, or (2) for a standalone elementary proof. The condition r≥2 is essential: for r=1 a single row of a marks gives probability a/n, and this is maximized by the expectation bound, as a comment already observes.

## 3. Finite counterexamples to exact diagonal optimality, not to the asked asymptotic

Take a=n and a board A with marked cells (1,1),(1,2),(3,3),...,(n,n). The diagonal board D is obtained by moving (1,2) to (2,2). Couple arrangements by conditioning on the images of rows 3,...,n, so the two available columns for rows 1,2 are randomly ordered. If those columns are not {1,2}, moving the mark does not change the conditional hit distribution: at most one mark in those rows is possible, with the same average probability before and after. If they are {1,2}, A gives one hit in those rows with certainty, whereas D gives 0 or 2 equally. This event has probability 2/[n(n−1)], and conditional on it the hit count Z in the other n−2 rows is the fixed-point count of a uniformly random permutation on n−2 elements. Thus

    P_D(X≥2)−P_A(X≥2)
        = [P(Z=0)−P(Z=1)]/[n(n−1)] = (−1)^n/n!.

Indeed with m=n−2, subtract the inclusion–exclusion truncations for D_m/m! and mD_(m−1)/m!, where D_m denotes the usual derangement count, to obtain (−1)^m/m!. Therefore the source's asymptotic formulation is important, even at arbitrarily large n.

## 4. Sharp second-order answer at critical mean a=n and threshold r=2

In this case the first-order correction always vanishes for dilute rook parameters, and the precise extremal expansion is

    max_A P(X≥2) = 1−2/e + 1/(3e n²) + o(n^(-2)).

A union of vertex-disjoint three-edge stars, with one additional one- or two-edge star for the remainder, supplies the lower bound. All statements concern n→∞.

### 4.1 Small largest parameter for any maximizing sequence

Here Y is the §1A independent sum with p_i=q_i/n and Σ_i p_i=1. The largest-split proof gives a definite gap below Poisson(1) at r=2 if p=max p_i stays bounded away from zero. To check this uniformly, if p=1 the first split gains 1/4. Otherwise the rest W has total odds at most 1 as in §2, so P(W=0)≥e^(−1) by −log(1−p_i)≤p_i/(1−p_i). Let p_2 denote the second largest parameter or zero. If p_2≤3p/4, the rest's total odds are at most (1−p)/(1−3p/4), so P(W=0)−P(W=1)≥e^(−1)p/4. The first split gains at least p³/(16e). If p_2>3p/4, first split p in half, then split the new largest M=p_2; a clone p/2 sits in the rest of this second split. Compared with the crude odds bound Σ p_i/(1−M)=(1−M)/(1−M)=1, that clone alone reduces total odds by at least

    (p/2)/(1−M) − (p/2)/(1−p/2)
        = (p/2)(M−p/2)/[(1−M)(1−p/2)] ≥ p²/8.

The second split therefore gains at least M²p²/(32e)≥9p⁴/(512e). All intervening and later largest splits are nondecreasing, so any fixed positive lower bound on p forces a uniform deficit. A diagonal board approaches Poisson(1), and d_TV(X,Y)≤e²/n for all boards, so any maximizing sequence has p=o(1).

### 4.2 Uniform expansion when max p_i=o(1)

Write S_j=Σ_i p_i^j and Q(z)=∏_i(1+p_i z)=Σ_k e_k(p) z^k. For s=0,1,2 let L_s be the coefficient functional Σ_(k≥2)(−1)^k(k−1) times an additional weight: respectively 1, b_k, c_k, with

    b_k=Σ_(i=0)^(k−1)i=k(k−1)/2,
    c_k=(b_k²+Σ_(i=0)^(k−1)i²)/2.

Binomial inversion gives the tail exactly as Σ_(k≥2)(−1)^k(k−1) e_k(p) n^k/(n)_k, taking terms beyond n as zero. For k≤n^(1/8), the product for n^k/(n)_k expands to 1+b_k/n+c_k/n²+O(k^6/n³), uniformly: take logs, use Σi³=O(k^4), then exponentiate using b_k/n≪1. The error summed against (k−1)e_k(p) is O(n^(-3)), since e_k(p)≤1/k!. For k>n^(1/8), the actual factorial moments e_k(p)n^k/(n)_k≤1/k! (when k≤n), and the approximating summands have at most a fixed polynomial in k times 1/k!, so their sum is smaller than any inverse power. Therefore

    P(X≥2) = L_0(Q) + L_1(Q)/n + L_2(Q)/n² + O(n^(-3)).

The expansion of Q may be done in the absolute coefficient norm ||Σ a_k z^k||=Σ|a_k|2^k, which is submultiplicative and bounds all three L_s up to absolute constant factors. Since δ=max p_i=o(1), expanding log Q in this norm gives z−S_2 z²/2+S_3 z³/3+O(S_4) by S_j≤δ^(j−4)S_4 for j≥4. Exponentiating gives

    Q=e^z(1−S_2 z²/2+S_3 z³/3+S_2² z^4/8)
          + O_norm(S_4+S_2 S_3+S_2³).

For integers j≥2, L_0(e^z z^j)=(−1)^j(j−2)/e by the series for e^(−1) and its first moment. Also L_1(e^z)=0, L_1(e^z z²)=−1/e, by expanding the cubic in k and applying Σ_j (j)_h (−1)^j/j!=(−1)^h/e, where (j)_h is falling factorial. Thus L_1(Q)=S_2/(2e)+O(S_3+S_2²), and L_2(Q)=L_2(e^z)+O(S_2). The diagonal board q_i=1 has S_2=1/n, S_3=1/n² and its probability differs from 1−2/e by O(1/(n−1)!), by the alternating series for zero and one fixed point. Applying the expansions to that board identifies L_2(e^z)=−5/(12e). Consequently

    P(X≥2)=1−2/e
             +(1/e)[S_2²/4−S_3/3+S_2/(2n)−5/(12n²)]
             +o(S_3+n^(-2)).                              (*)

Indeed S_2²≤S_3 by weighted Cauchy–Schwarz, and S_2≤δ, S_4≤δS_3; these inequalities bound all the displayed error terms by o(S_3+n^(-2)).

### 4.3 Optimize and attain the coefficient

For the disjoint stars of size three, rook factors are 1+3t, with at most one last factor 1+st for s∈{1,2}; isolated vertices are harmless and they fit within an n-by-n board. Their S_2=3/n+O(n^(-2)) and S_3=9/n²+O(n^(-3)), giving gain 1/(3e n²)+o(n^(-2)) by (*).

For any maximizing sequence, S_3=O(n^(-2)): if n² S_3 were unbounded along a subsequence, then S_2²/4−S_3/3≤−S_3/12 and S_2/(2n)≤√S_3/(2n)=o(S_3). The expansion would give a negative gain relative to 1−2/e along that subsequence, contradicting the star lower bound. The error for extremizers is therefore o(n^(-2)). Using S_3≥S_2² again, the bracket in (*) is at most

    −S_2²/12+S_2/(2n)−5/(12n²)
       = 1/(3n²) − (S_2−3/n)²/12.

This proves the sharp extremal second-order coefficient without asserting a unique exact finite maximizing board.

## Priority and limits

The canonical MO page had no answer on Nov. 28, 2026, and the comments cover equivalence of partial permutation boards and the separate r=1 case, not the r≥2 extremum. Exact-title and source-ID searches, including Math Stack Exchange, MathDB and LeftToSolve, the author's question listing, and searches for sparse-board random-permutation upper-tail extremizers found no previous exact solution. Entire private project search by source ID and title was empty before this record. This is bounded evidence, not a guarantee. The elementary ingredients are attributed: the rook-to-hit identity appears e.g. in James Haglund's [thesis, §2.1](https://www2.math.upenn.edu/~jhaglund/thesis/mt.pdf); [Hoeffding's original paper](https://repository.lib.ncsu.edu/bitstream/1840.4/2268/1/ISMS_1955_128.pdf) and the argument invoking it in [Anderson–Samuels, §2](https://digicoll.lib.berkeley.edu/record/112999/files/math_s5_v1_article-01.pdf) provide the independent Bernoulli bound by taking a dilute-binomial limit. The board result uses either the degree-oriented star reduction or the real-rooted matching factorization with a separate denominator error; neither the general rook identity, real-rootedness, nor the independent-variable inequality is claimed as new. A targeted search pairing the original title, rook polynomial, Heilmann–Lieb, and related sparse matching asymptotics found no prior exact second-order extremum. Exact finite maximum in all n, a, r is not claimed.

## Replay

The following standard-library Python cross-check enumerates exact permutation hit counts and rook configurations on all 2,660 boards with n≤4 and a≤n, checks 4,564 instances of largest-variable splitting with rational parameters, and verifies the finite diagonal parity comparison through n=19.

```python
from itertools import combinations, permutations
from fractions import Fraction
from math import comb, factorial

def rook_and_groups(n, edges):
    rdeg, cdeg = [0]*n,[0]*n
    for i,j in edges:
        rdeg[i] += 1
        cdeg[j] += 1
    g = [(0,i) if rdeg[i]>=cdeg[j] else (1,j) for i,j in edges]
    a = len(g)
    R, T = [0]*(a+1),[0]*(a+1)
    B=0
    for x,y in combinations(range(a),2):
        (i,j),(i2,j2)=edges[x],edges[y]
        B += (g[x]!=g[y] and (i==i2 or j==j2))
    assert B*B <= a**3
    for k in range(a+1):
        for J in combinations(range(a),k):
            R[k] += (len({edges[q][0] for q in J})==
                     len({edges[q][1] for q in J})==k)
            T[k] += len({g[q] for q in J})==k
        if k>=2:
            assert 0 <= T[k]-R[k] <= B*comb(a-2,k-2)
            f=Fraction(R[k]*factorial(n-k),factorial(n))
            t=Fraction(T[k],n**k)
            bound=(Fraction(B,n*n)+Fraction(1,2*n))/factorial(k-2)
            assert abs(f-t)<=bound
    return R

boards=0
for n in range(1,5):
    P=list(permutations(range(n)))
    for a in range(n+1):
        for edges in combinations([(i,j) for i in range(n)
                                   for j in range(n)],a):
            g=[0]*(a+1)
            for pi in P:
                g[sum(pi[i]==j for i,j in edges)] += 1
            R=rook_and_groups(n,edges)
            g2=[sum((-1)**(k-j)*comb(k,j)*R[k]*factorial(n-k)
                    for k in range(j,a+1)) for j in range(a+1)]
            assert g==g2
            boards+=1

def partitions(s,hi):
    if not s:
        yield ()
    for i in range(1,min(s,hi)+1):
        for rest in partitions(s-i,i):
            yield (i,)+rest

def law(ps):
    v=[Fraction(1)]
    for p in ps:
        v=[v[0]*(1-p)]+[a*(1-p)+b*p for a,b in zip(v[1:],v)]+[v[-1]*p]
    return v

splits=0
for n in range(1,18):
    for a in range(1,n+1):
        for qs in partitions(a,a):
            p,*rest=[Fraction(x,n) for x in qs]
            f=law(rest+[p])+[0]
            g=law(rest+[p/2,p/2])
            for r in range(2,len(g)):
                assert sum(f[r:])<=sum(g[r:])
            splits+=1

for n in range(3,20):
    D = tuple((i,i) for i in range(n))
    A = tuple((0,1) if i==1 else (i,i) for i in range(n))
    RA, RD = rook_and_groups(n,A), rook_and_groups(n,D)
    def tail(R):
        return sum((-1)**(k-2)*(k-1)*R[k]*factorial(n-k)
                   for k in range(2,n+1))
    assert tail(RD)-tail(RA)==(-1)**n

print(boards,"boards checked;",splits,"largest-Bernoulli splits;",
      "finite parity comparisons verified for n=3,...,19")
```

A supplementary exact integer recurrence for the triple-star witness evaluates the numerator of its tail probability, then uses Decimal only to illustrate convergence of the rescaled gain to 1/3 (the proof above is analytic). For n=15,30,60,120,240,480 the output approximations are .561903, .426451, .375760, .353629, .343264, .338246.

```python
from math import factorial
from decimal import Decimal as D, localcontext

def tail(n, sizes):
    a=[1]
    for s in sizes:
        a=[1]+[y+s*x for x,y in zip(a,a[1:])]+[s*a[-1]]
    return sum((-1)**k*(k-1)*a[k]*factorial(n-k) for k in range(2,len(a)))

for n in [15,30,60,120,240,480]:
    sizes=[3]*(n//3)+([n%3] if n%3 else [])
    with localcontext() as c:
        c.prec=100
        e=D(1).exp()
        q=D(tail(n,sizes))/D(factorial(n))
        print(n, str(e*n*n*(q-(1-2/e)))[:17])
```
