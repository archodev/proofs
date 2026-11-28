# A nonrational exact coefficient-count series for Stanley's MO431075

**Exact result:** The universality question is false already for binary subsets (r=1) and multiplicity k=1. The same mechanism gives a counterexample for every fixed digit cap r≥1, and an alternative binary example uses pairwise distinct positive weights. The general follow-up classification of all sequences with rational counts remains open here.

## Source and exact parameters

Richard P. Stanley, [A conjectured rational generating function](https://mathoverflow.net/questions/431075/a-conjectured-rational-generating-function), asks whether, if positive integers G_i tend to infinity and have rational OGF, the number ν_k(n) of coefficients exactly k in
```
P_n(x) = ∏_{i=1}^n (1+x^{G_i}+⋯+x^{rG_i})
```
has rational OGF for every fixed positive r and k. No monotonicity or distinctness hypothesis is stated. We use the coefficient k=1; zeros outside the support are immaterial.

## Counterexample for every prescribed digit cap r

Set q=r+1≥2 and
```
G_{2j+1}=q^j,    G_{2j+2}=(q+1)^j           (j=0,1,…).
```
These are positive, tend to infinity, and their OGF is z/(1−qz²)+z²/(1−(q+1)z²).

For n=2N, N≥1, the q-rail, whose digits run through 0,…,q−1, produces each integer in [0,M−1] exactly once, where M=q^N. The (q+1)-rail also has no multiplicities within itself by ordinary base representation. Thus a coefficient of P_{2N} is 1 if and only if its exponent belongs to exactly one of the integer intervals [t,t+M−1] over the sparse rail's possible sums t.

List the sparse t in increasing order. They are ordered lexicographically by their most significant digits, and occur in groups of q consecutive starts t,t+1,…,t+q−1, as the least digit ranges from 0 to q−1. Since M≥q≥2, exactly the two extreme points of the union of a group's own intervals are covered by just one interval from that group: at every other point, some two consecutive intervals in that group cover it. A left extreme remains uniquely covered globally exactly when the gap from the preceding group's final start to this group's first start is ≥M, or this is the very first group. The right extreme is analogous, with the subsequent group. To check, the nearest start to the left gives the greatest right endpoint among all earlier intervals; it overlaps the left extreme if and only if the gap is at most M−1. Similarly later intervals only threaten the right extreme. Therefore ν₁(2N)=2 plus twice the number of between-group starting gaps of size at least M.

Index the gaps by j=1,…,q^N−1. The j-th gap is the difference in sparse sums corresponding to base-q digit strings for j and j−1. If q^s exactly divides j (in the sense q^s|j and q^{s+1} does not divide j), this carry adds one digit at position s and decreases every digit below by q−1. Its size is
```
g_s = (q+1)^s − (q−1) Σ_{i=0}^{s−1}(q+1)^i
    = [(q+1)^s+q−1]/q.
```
A between-group gap has s≥1. Put s_N=ceil(log_{q+1}(q^{N+1}−q+1)), which is at least 1. The qualifying gaps are exactly the j divisible by q^{s_N}; since j is less than q^N, this gives the exact formula
```
a_N := ν₁(2N) = 2 q^{N−min(N,s_N)}                  (N≥1),
a_0 = 1.
```
For q=2 the minimum is unnecessary since 3^N≥2^{N+1}−1 for every N≥1 (induct from N=1); the formula is 2^{N+1−ceil(log₃(2^{N+1}−1))}.

Now s_N/N tends to log_{q+1}(q)<1. The number log_{q+1}(q) is irrational since positive powers of the coprime integers q and q+1 cannot be equal. Also s_{N+1}−s_N∈{0,1}: the positive threshold q^{N+2}−q+1 is larger than q^{N+1}−q+1 and less than q+1 times it, as follows from q^{N+1}>q(q−1) for N≥1. In particular a_{N+1}/a_N eventually lies in {1,q}.

**Finite-ratio lemma.** An eventually nonzero sequence satisfying an eventual constant-coefficient linear recurrence and taking only finitely many consecutive ratio values has eventually periodic ratios. Indeed one may express the next term using the preceding d terms, divide by the last term, and express the result in terms of the preceding d−1 ratios (products of their inverses). This is a deterministic transition on finitely many ratio histories. Order d=1 gives a constant ratio directly.

If the OGF of ν₁(n) were rational, its even subsequence would satisfy an eventual constant-coefficient recurrence: a companion matrix for the original sequence can be advanced two steps by squaring, and its characteristic polynomial gives the recurrence for each entry. But periodic ratios for a_N force eventually periodic increments s_{N+1}−s_N, and hence a rational limit for s_N/N, a contradiction. This proves the negative answer.

## Distinct positive input weights in the binary case

Alternatively take G_{2j+1}=2^j and G_{2j+2}=3^{j+1}. All weights are now pairwise distinct and still have rational OGF. For N≥2 the dense interval width is M=2^N≥4, and sparse pairs now have starting separation 3. In a pair, only the first three points of its union and the last three can be uniquely covered by its own two intervals. An interpair starting gap g contributes
```
2 · max(0, min(3, 3+g−M))
```
unique positions across the two neighboring pairs; each end of the entire support contributes 3. On the left of a group only earlier intervals can erase its first three exclusive points (and nearest earlier matters); the right is symmetric. The carry gaps for s≥1 are now g_s=(3^{s+1}+3)/2, of multiplicity 2^{N−s−1} for s=1,…,N−1. Let s_N=ceil(log₃(2M−3))−1, so 1≤s_N≤N. It is the smallest s≥1 whose gap is ≥M. Adjacent carry gap sizes differ by at least 9, so only s=s_N−1 can partially contribute, and only if s_N≥2. Define δ_N=0 for s_N=1, and δ_N=max(0,3+g_{s_N−1}−M) otherwise, an integer in {0,1,2}. Counting the full and partial contributions gives
```
a_N = (6+2δ_N) · 2^{N−s_N}                         (N≥2).
```
The threshold ratio is between 2 and 3 for N≥2, so s_{N+1}−s_N∈{0,1} and the ratios are in a finite set. Their eventual periodicity would give a rational limit to v₂(a_N)/N by additivity of the 2-adic valuation of rational numbers. Instead this limit equals 1−log₃2, because v₂(6+2δ_N) is bounded. This is another exact disproof.

## A useful sufficient condition for the follow-up (not a classification)

For fixed r suppose the synchronous equal-sum relation on two equal-length digit words is regular, where the position i has weight G_i. Then each ν_k(n) has rational OGF. On k+1 parallel digit tracks a finite automaton can verify that all tracks have equal weighted sum and that the tracks are pairwise distinct; lexicographic order and inequality are regular relations. By projection, complement, and intersection one can recognize words whose sum class has exactly k members and which are lexicographically least in their class: require at least k distinct representatives and no k+1 distinct representatives, and no strictly smaller equivalent word. The accepted language then has exactly ν_k(n) words of length n; finite automata have rational counting series by transfer matrices. The special case of a geometric sequence G_i=b^{i−1} has regular equality by the bounded carry automaton, even when r≥b: read from low to high, and with incoming carry c and digit difference d, replace c by (c+d)/b if integral and otherwise reject. The carry starts and ends at 0, and |c|≤r/(b−1) by induction. This divisibility test is necessary for the total weighted difference to vanish, and final carry 0 is sufficient. Another immediate sufficient condition is eventual G_i>rΣ_{j<i}G_j: each added factor then gives r+1 disjoint translates, so every fixed multiplicity count becomes geometric. Neither of these characterizes all rational instances.

## Priority and replay

The canonical 2022 MO question currently has no written answer; its only remarks concern dropping the divergence requirement and a constant-weight example. Exact private text searches across the entire math-research tree by source ID, title, and subject found no matches. Exact title/ID and related-word public searches including LeftToSolve, MathDB and ProbXiv found no counterexample to this precise general rationality question. Stanley's [arXiv:2101.02131](https://arxiv.org/abs/2101.02131) treats specific Fibonacci-type and geometric families, including related power sums, exact coefficient counts and residue counts; the online generalized Fibonacci conjecture records concern narrower residue-count scopes, not the arbitrary-input conjecture addressed here. No claim of unconditional novelty.

Direct saturated integer coefficient multiplication, with all coefficients ≥2 replaced by 2, checked both binary examples through N=12. The first even subsequence begins 1,2,2,2,2,4,4,4,8,8,16,16,16; the distinct-weight variant begins 1,4,12,16,20,24,24,24,48,48,96,96,96. The proof itself has no finite computation dependency.

## Exact classification within the two-base family at k=1

More generally, keep q=r+1 and interleave q^j and b^j for any integers b>q≥2. The same proof gives a rational ν₁ OGF **if and only if** log_b(q) is rational, i.e. q and b are multiplicatively dependent. Indeed the carry gap is now
```
g_s = [(b−q)b^s+q−1]/(b−1).
```
For a dense rail of length L, let
```
s(L) = ceil(log_b(((b−1)q^L−q+1)/(b−q))).
```
The even term ν₁(2N) is 2 q^{N−min(N,s(N))} and the odd term ν₁(2N+1) is 2 q^{N−min(N,s(N+1))} for N≥1: their sparse rail has the same N digits, while the dense rail has N or N+1. For irrational log_b(q), the same finite-ratio contradiction applies to the even terms, since the threshold ratio tends to q<b and hence s(N+1)−s(N) eventually lies in {0,1}.

For rational log_b(q)=a/d in lowest terms, with 0<a<d, the quantity inside the ceiling after taking the logarithm is N a/d+c_N, where c_N tends to log_b((b−1)/(b−q)) from below. On each residue class mod d, the rounded offset eventually stabilizes; even if the limiting offset is an integer, approaching strictly from below makes the ceiling equal that integer for all sufficiently large N. Thus s(N+d)=s(N)+a eventually. Both formulas cease using the cap N eventually and each subsequence is multiplied by q^{d−a} upon advancing N by d. Equivalently ν₁(n+2d)=q^{d−a}ν₁(n) for all sufficiently large n, so its OGF is rational. This is a complete classification of k=1 in this two-base family, not of arbitrary C-finite weights or other k.
