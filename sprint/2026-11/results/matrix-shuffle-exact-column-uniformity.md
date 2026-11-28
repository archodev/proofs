# Exact co-column random shuffling by row and column rotations

## Source and scope

So Ya, [MO489738, Matrix shuffling by shifting rows and columns](https://mathoverflow.net/questions/489738/matrix-shuffling-by-shifting-rows-and-columns), posted March 20, 2025. The operation shifts a single chosen row or a single chosen column by a cyclic offset. The question asks how many random shifts are necessary for each set of n labels of an n-by-m array to have the same probability of being the contents of some column. It does not require independence of different columns or a uniform permutation. The fixed-schedule interpretation with uniformly random offsets is settled below (zero moves in trivial dimensions, impossibility of every finite bound otherwise). This also treats adaptive line choices fed solely by the observed uniform offsets. The source says “random s” without defining the law or the stopping convention; alternatives are separated explicitly below instead of claiming impossibility for arbitrary biased external randomness.

## The exact finite-time obstruction

Let N=nm. In each result of a shuffle, exactly m of the C(N,n) subsets of size n are columns. Consequently the stipulated common probability is necessarily

    q = m/C(N,n) = 1/C(nm-1,n-1).

Write D=C(nm-1,n-1). For n,m>=2, use the Sylvester–Schur theorem: a product of k consecutive integers, each greater than k, has a prime factor greater than k. Apply it to the n-1 integers nm-n+1,...,nm-1; all exceed n-1. (For n=2 this is the elementary one-term case.) Obtain p>=n dividing nm-j for 1<=j<=n-1. It cannot be p=n because nm-j is not divisible by n. Hence p>n, and dividing by (n-1)! does not remove p: p divides D. But p does not divide n or n-1. If p divides m, then p divides j, impossible; if it divides m-1, it divides n-j, also impossible. In particular p is absent from nm(n-1)(m-1).

Suppose a rule has a deterministic bound L on moves, picks each line as a deterministic function of the previous offsets, and uses fresh independent uniform offsets on the line's residue group. Even if the rule can choose instead to omit the zero offset, each root-to-leaf probability is a product of reciprocals of numbers in {n,m,n-1,m-1}. Every event is a finite union of these branches. All event probabilities are rationals whose reduced denominators have prime factors only from nm(n-1)(m-1). This excludes q=1/D. No finite fixed or bounded adaptive schedule works. If n=1 or m=1 the property already holds at the initial state.

One can also allow external coins whose denominators have no factor p (equivalently, each branching probability is p-integral). The obstruction is unchanged. The fixed-schedule no-go uses no claim about mixing or parity.

## A second no-go: fixed probabilities of choosing lines at every time

Suppose independently at each time we choose a line from any one prescribed distribution (with arbitrary real weights), then uniformly choose an offset including zero. This includes choosing a fresh uniformly random row or column at each step, even when its introduction permits extra prime factors in event probabilities.

On the set of n-subsets of positions, let H(S)=1 if S is an original vertical column, and zero otherwise. A line's uniform cyclic averaging operator P_i on these functions is a self-adjoint orthogonal projection for the uniform inner product: the line shifts form a finite group of permutation operators and include inverses. The one-step operator P=sum_i w_i P_i is self-adjoint and fixes constants. The co-column probability after t shifts for a fixed original label set S is P^tH(S). If t>=1 and P^t(H-q)=0, diagonalization gives P(H-q)=0. Taking the inner product with H-q gives sum_i w_i ||P_i(H-q)||²=0. But no term with positive weight can vanish: for a column shift P_iH=H, and for a row shift P_iH(S)=1/m at an original column S (only zero offset preserves a column). The latter exceeds q since C(nm,n)>m² for n,m>=2: there are m^n sets meeting each row once and additional sets with two cells of a row. Thus no finite t works in this homogeneous random-line model either; this projection argument is not asserted for a time-dependent nonhomogeneous mixture or for zero-excluding averaging.

## Exact sampling if unbounded stopping time is allowed

The following algorithm uses only shifts with fresh uniform offsets including zero, and a deterministic adaptive controller. It achieves exact uniformity at a stopping time with expected O(nm max(n,m)) shifts.

First, any even permutation of the cells is realizable by O(N) deterministic arbitrary-offset shifts. For example, if R and C are shifts on one row and one column meeting at x, respectively sending x to r and c with r,c distinct from x, their commutator R C R^{-1} C^{-1} (rightmost executed first) is exactly the 3-cycle (x r c). Check the three displayed images directly; all other cells are fixed because the two supports of R,C meet only at x. The construction of Amano et al. already proves the quantitative worst-case routing result; the following gives a short standalone version for even permutations.

Fix a=(0,0), b=(0,1), c=(1,0), and d=(a b c). Every star cycle s_x=(a b x), x outside {a,b}, costs at most 12 moves. For x in the first column use the direct L cycle at a. For x in the first row use d (a x c) d^{-1}. Otherwise put r=(row(x),0); s_x is the inverse of s_r (r x a) s_r^{-1}, using s_r from the first-column case. Cycles with just one of a,b are conjugates or inverses of conjugates of a star cycle by another (the relevant conjugate changes the anchor pair from {a,b} to either {a,x} or {b,x}). If a 3-cycle has neither anchor, write (x y z)=(a x y)(a y z). Every even permutation is an even list of at most N-1 transpositions, by decomposition into its disjoint cycles. Pair transpositions: a pair with a common point gives a 3-cycle or identity, and a disjoint pair is a product of two 3-cycles, for instance (a b)(c d)=(a c b)(a c d) on four distinct temporary labels. This proves the O(N) claim. It also gives that the generated group equals A_N when both dimensions are odd, and equals S_N when at least one dimension is even (then a unit shift of an even-length line is odd).

To draw the target, use Fisher–Yates to generate a uniformly random permutation. A uniform choice among k options is obtained using batches of ceil(log_m k) independent base-m digits, rejecting the upper tail until the sampled base-m integer is less than k. Each batch succeeds with probability >1/m if discarding the entire tail from k; better, accept the largest multiple of k at most the range, and return the integer modulo k, giving success at least 1/2. Produce every digit by shifting the first row by a fresh offset and recording it. At the end, continue shifting that row until the accumulated offset is zero, so all shuffling so far is undone. This restoration uses at most m additional shifts in expectation. (It does not condition or alter the already selected target.) Postcompose an odd target permutation with a fixed transposition of two positions in a common column. This parity correction leaves all column sets untouched and makes the target uniform on A_N, pairing each even permutation with just one odd permutation. In particular each size-n set is a column with probability q.

Compute O(N) prescribed line shifts realizing the now-known even target by the star-cycle recipe. To implement a particular prescribed offset on a line of d cells, operate on that line until the accumulated offset first equals the prescribed one; each fresh draw makes the new accumulated offset uniform, independently of the old value. The mean waiting time is d (or zero if the desired offset is zero and we skip). Proceed to the next prescribed shift only after success. Thus the algorithm stops almost surely and the expected move count is O(N max(n,m)) including the O(N log_m N) expected digit-generation cost. This is not a claim about the shortest expected-time strategy. If zero offsets are forbidden, the same approach works when either line length is at least 3 by sampling a radix of size d-1 from such a line and using the uniform nonzero-offset hitting time on each line (expected d-1 from any wrong accumulated offset); the 2-by-2 all-nonzero case generates no intrinsic randomness.

Consequently homogeneous iid choices of a line with all lines positive, together with uniform residues including zero, also converge to a correct distribution at deterministic time t→∞. The chain on reachable permutations is irreducible by generation and aperiodic because the zero move gives a positive self-loop. Its invariant law is uniform (average of permutation matrices); A_N is transitive on n-sets, as one can change the parity of a bijection mapping one n-set to another by swapping two elements within the target. This limiting fact is not an exact finite-time result.

## Scope with unrestricted random laws

If one is instead allowed to sample a target externally and deliberately choose offsets to implement it (so offsets need not be independently uniform given past moves), O(N) bounded shifts suffice by the same parity-corrected target and route. Even a common deterministic list of lines for all outcomes is possible in at most O(N(n+m)) moves: for each of O(N) possible route steps, list all n+m lines, using offset zero on all except the actual next route's line. In this wholly different law model, an exact shortest fixed-list algorithm can in principle be found by enumerating all schedules up to that bound, enumerating their attainable outcomes, and solving the finite linear feasibility problem of assigning a probability to each attainable outcome subject to every n-set marginal being q. Such assigned probabilities are implementable by drawing an attainable sequence as a single correlated random variable; this is not a shortest-time claim for independent biased offsets. Already the 2-by-2 example illustrates why uniformity cannot be silently dropped: rotate one row by the nonzero offset with probability 2/3, then rotate one column by the nonzero offset with probability 1/2, independently. The three possible unordered pair partitions are now equally likely (the column shift fixes the original vertical partition and interchanges the other two). Arbitrary biased randomness is therefore materially different.

## Priority

Canonical MO page retrieved on Nov. 28, 2026 had no answers and two visible comments (a routing example from the asker, plus a 2-by-2 parity observation from Brian Hopkins; neither gives the denominator obstruction). Exact-title and ID searches with Sylvester, uniform shuffling, Math Stack Exchange, and LeftToSolve found no exact treatment, and ID/title searches in the whole private math project were empty before writing. This is a finite priority check, not a novelty guarantee. The arithmetic input is classical: P. Erdős, [On Consecutive Integers](https://old.renyi.hu/~p_erdos/1955-04.pdf), first page explicitly states the Sylvester–Schur theorem and cites the 1934 elementary proof. The deterministic reachability and O(N) arbitrary-offset length are also classical: Amano et al., [How to Solve the Torus Puzzle](https://doi.org/10.3390/a5010018), 2012; see also Caporrella–Leucci [arXiv:2601.08989](https://arxiv.org/abs/2601.08989) for sharper bounds in the distinct unit-shift model. Neither is claimed as new here.

## Exact replay

Python, standard library only, verifies the prime qualifier independently on all 6241 ordered dimension pairs from 2 through 80, and checks the explicit star-cycle identities on all 64 grids with dimensions 2 through 9. The universal proof is independent of this finite verification.

```python
from math import comb, gcd, isqrt

for n in range(2, 81):
    for m in range(2, 81):
        D = comb(n*m-1,n-1)
        root = n*m*(n-1)*(m-1)
        p = None
        # Extract every factor n or smaller too, to verify the p>n logically.
        for j in range(1,n):
            x = n*m-j
            for q in range(2,n+1):
                while x%q==0:
                    x//=q
            if x>1:
                p = next((q for q in range(n+1,isqrt(x)+1) if x%q==0),x)
                break
        assert p is not None and p>n and D%p==0 and gcd(p,root)==1

# Explicit commutator and star witnesses, with rightmost factor applied first.
def comp(a,b):
    return tuple(a[x] for x in b)

def inv(a):
    b = [0]*len(a)
    for i,x in enumerate(a):
        b[x]=i
    return tuple(b)

def cycle(N,*xs):
    ys = list(range(N))
    for x,y in zip(xs,xs[1:]+xs[:1]):
        ys[x]=y
    return tuple(ys)

for n in range(2,10):
    for m in range(2,10):
        N=n*m
        I=tuple(range(N))
        def L(x,r,c):
            i,j=divmod(x,m)
            k,l=divmod(r,m)
            u,v=divmod(c,m)
            assert i==k and j==v and j!=l and i!=u
            R=tuple(y if y//m!=i else i*m+(y%m+l-j)%m for y in I)
            C=tuple(y if y%m!=j else (y//m+u-i)%n*m+j for y in I)
            out=comp(R,comp(C,comp(inv(R),inv(C))))
            assert out==cycle(N,x,r,c)
            return out
        a,b,c=0,1,m
        direct=L(a,b,c)
        for x in range(2,N):
            if x%m==0:
                p=L(a,b,x)
            elif x//m==0:
                p=comp(direct,comp(L(a,x,c),inv(direct)))
            else:
                r=x//m*m
                s=L(a,b,r)
                p=comp(s,comp(L(r,x,a),inv(s)))
                p=inv(p)
            assert p==cycle(N,a,b,x)
print("6241 number-theory pairs and all star cycles on 64 grids verified")
```
