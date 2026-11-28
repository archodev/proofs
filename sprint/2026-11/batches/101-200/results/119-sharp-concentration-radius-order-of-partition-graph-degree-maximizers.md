# Sharp concentration-radius order of partition-graph degree maximizers

**Primary source:** [Original problem](https://arxiv.org/html/2603.22546v1#S5).

**Verified scope:** Degree case only of 5.4/5.5, one bundle: radii unbounded with sharp universal O(n³⁄⁸) and matching lower sequence; exclude already answered clique and dimension cases.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

The proof notes handle several related questions together. The independently indexed claim of this row is precisely the scope stated above.

**Replay and supporting files:**
- [embedded-01.py](../replay/119/embedded-01.py)

---

# Lyudogovskiy's partition-graph antenna and phase-boundary questions

Primary [Simplex Stratification and Phase Boundaries in the Partition Graph, arXiv:2603.23228v1](https://arxiv.org/html/2603.23228v1), §§5–6. Scope: positive sizes n, vertices integer partitions, edges move one Ferrers cell. This note distinguishes exact prior-covered questions, fresh complete boundary onset/jump results, and partial localization.

## Preliminary formula and verified prior

Write the distinct row lengths of λ as d₁>⋯>d_k>0, with multiplicities m_i, and let d_{k+1}=0. For a removable cell in block i, the predecessor's support size (number of distinct positive row sizes) is
```
k+1−[m_i=1]−[d_i−d_{i+1}=1].
```
Removing a row-end cell loses the old size only when it occurred once, and produces a previously unoccupied positive size only when the gap to the next smaller size or zero exceeds one. The star through this predecessor has dimension exactly that support count, because the predecessor has one more addable cell than distinct sizes. The source's star/top classification is [Local Morphology, arXiv:2603.18696v1 Cor. 3.4, Prop. 3.7 and Thm. 7.1](https://arxiv.org/html/2603.18696v1). A top through λ has dimension the successor's support minus one, hence at most k. The maximum star dimension is at least k unless all multiplicities and gaps are 1; the latter is exactly the staircase δ_k=(k,k−1,…,1), and adding a cell to a staircase does not increase its support, so tops also have dimension at most k−1 there. Thus for all positive sizes the local dimension is exactly the maximum support size among its predecessors. Equivalently, it is k−1 for a staircase (including (1)), k+1 if some block has both m_i≥2 and gap ≥2, and k otherwise. This simplification has exact prior in both MathDB proofs below; give explicit credit.

* **Conj. 5.1/5.2; §6.1/6.2:** exact public prior TruReTuring [threshold](https://www.trureturing.org/research/lyudogovskiy-2026-simplex-threshold/) and its first-family counterpart; the known least onset is τ(r)=1+T_r with T_r=r(r+1)/2. Do not count.
* **Conj. 5.3:** complete [MathDB #382479 proof by Shivam Patel](https://mathdb.com/p/382479/the-antenna-vertex-conjecture-for-the-partition-graph) (the automatic “open” summary is stale; detailed solution remains public). The formula shows that at n≥4 any k≥2 gives dimension≥2, because the only k=2 staircase is of size 3. For k=1, rectangle (d^m) has dimension 1 iff d=1 or m=1. This is the exact original statement; no new count. The companion [arXiv:2603.28171v1 Prop. 4.5](https://arxiv.org/html/2603.28171v1) already proves the antennas themselves have dimension 1 but does not prove uniqueness.
* **Conj. 5.5:** complete [MathDB #373812 proof by Shivam Patel](https://mathdb.com/p/373812/low-dimensional-framework-conjecture-for-the-partition-graph), even though the summary says not independently verified. The exact canonical framework [arXiv:2603.21221v1 Defs. 2.4, 2.6, 2.8](https://arxiv.org/html/2603.21221v1#S2) is the hooks, the two-row partitions, and conjugates of the two-row partitions. Nonantennal hooks have k=2 and cannot have a repeated block with roomy gap; the only k=2 staircase is not in the n≥4 range. Two-row nonrectangles have k=2 and singleton blocks (ditto), and two-row rectangles have k=1 and dim 2. Conjugation preserves dimensions. Prior proof exact, no new count.

## Complete Problem 5.4, equivalently Problem 6.3: first onset and persistence

For every r≥1 and n≥T_{r+1}+1 there is an edge from L_{r+1}(n) to L_r(n). Put R=r+1, e=n−T_R≥1, and consider
```
λ=(R+e,R−1,R−2,…,1)  →  μ=(R+e+1,R−1,R−2,…,2).
```
The lower entries stop before 1 on the right, so for R=2 only the top row remains. The edge moves the bottom 1 to the first row. Both lists are strictly decreasing and neither is a staircase because its initial gap is ≥2 (for a one-row μ its only gap is its size). They have R and R−1 distinct sizes, respectively, so their exact dimensions are R and R−1. For n<T_R+1 the higher layer does not exist by the previously proved triangular threshold. Consequently the first boundary threshold is **τ∂(r)=τ(r+1)=T_{r+1}+1** and its boundary is nonempty at every later size. At r=0 the boundary is always empty, since the only dimension-zero vertex belongs to n=1 and has no edges. Thus no finite threshold for r=0 under the literal set-minimum definition. Exact primary/companion, MathDB, GitHub, TruReTuring and Hexagon screen found no prior boundary-threshold proof; TruReTuring's existing threshold theorem concerns the existence of vertices, not of a cross-layer edge, and its first-family theorem fixes a layer's vertices, not adjacency to the other layer. Problem 5.4 and 6.3 are aliases, not two counts.

The same family proves the realized-layer spectrum is the full interval {1,…,Δ(n)} for every n≥2 (and {0} for n=1): apply any feasible R to the top-extended staircase, not just the maximal R. This addresses [arXiv:2603.29988 Problem 8.3](https://arxiv.org/html/2603.29988#S8), though counted conservatively only as a common corollary of the shared witness.

## Complete Problem 6.4(iii): sharp maximum dimension jump

If λ,μ are adjacent they share a predecessor α obtained by deleting one cell of each. Both dimensions are ≥ support(α). Every other predecessor β of λ or μ differs from α by transferring one cell, which increases support by at most 2 (only two new row sizes). By star dominance each endpoint dimension is ≤ support(α)+2. Thus the universal maximum jump is 2.

It is attained at n=11 by the transfer (3,3,3,2) → (4,3,3,1) with dimensions 2→4. At n=14 use (5,5,4) → (5,5,3,1), also 2→4; at n=15 use (4,4,4,3) → (5,4,4,2). For every n≥16 append the same single new fixed top row of size n−11≥5 to the n=11 edge, increasing both dimensions by one (the two existing corner patterns persist, and the new size is singleton). For n=2,3 all dimensions are 1, hence jump 0; for n≥4 the antenna edge (n)–(n−1,1) has jump 1. Exact finite verification by raw Ferrers adjacency and maximum actual cliques gives no jump 2 at n=4,…,10,12,13. Thus for n≥2 the exact maximum is 0 at n=2,3, 1 at n=4,…,10,12,13, and 2 at n=11 and n≥14. The graph at 1 has no edges.

This question is explicitly the standalone [arXiv:2603.29988v1 Problem 8.4](https://arxiv.org/html/2603.29988#S8), as well as source 6.4(iii). The later [arXiv:2605.28981 §8.2, Local-dimension jump growth](https://arxiv.org/html/2605.28981#S8) asks the same extremal growth and whether these can occur deep within thick regions; its §4.7 proves only the support jump bound, not the dimension bound. The extremal jumps occur arbitrarily deep in the latter sense: append any arbitrarily long list of distinct unchanged rows of sizes ≥5 to the n=11 template. The jump stays 2, but both endpoint dimensions go to infinity. Since framework dimensions are at most 2, the bound just proved forces the distance of these edges from the framework to tend to infinity, and also from the complement of any fixed thickness-threshold set. For related localization terminology a nonzero jump is by definition on some threshold boundary; the proof concerns being far from the **canonical framework** or the exterior of a specified lower thickness region, not off every conceivable boundary. Same edge-jump question repeated across papers is at most one count. Exact-target prior search no full solution.

## Exact framework distance for persistent fixed layer/boundary, partial Problem 6.5

Ferrers graph distance is n−|λ∩μ|. For the upper construction delete a maximal cell in λ∖μ and add a minimal cell of μ∖λ. These are legal corners: any larger cell of λ above the removed cell cannot be in μ (μ is an ideal); all proper predecessors of the added cell lie in μ∩λ and survive the deletion. This increases intersection by 1 at every step; the reverse inequality is immediate. In particular, the distance from λ to the canonical framework equals the minimum number of its cells outside its first two rows, outside its first two columns, or outside its first-row/first-column hook. To see attainability for each class, retain those rows/columns or the hook, then extend within the class to size n. For a one-row or one-column shape relevant minimum is trivially zero.

For λ with k≥2 distinct sizes, each of the three outside counts is ≥T_{k−2}. For the two-row tail this follows by keeping one row of each of the k−2 smaller distinct sizes after dropping two largest sizes (if both dropped rows have the same size, the surviving list is even larger). For the hook tail, the contribution of a surviving row is its length minus 1; retaining one row of each distinct size except the largest gives ≥(k−2)+⋯+0=T_{k−2}. Conjugation gives the column case.

If λ has dimension k+1, it has a roomy repeated block i: m_i≥2 and d_i−d_{i+1}≥2. This implies d_j≥k+2−j for j≤i, and otherwise d_j≥k+1−j. For the two-row tail, if the top size repeats, dropping two top rows leaves at least one row of every lower distinct size, total ≥T_{k−1}. If the top size is unique, then i≥2. Dropping the largest and one next-largest row leaves one selected row of each size d_j with j≥3, and one additional row of size d_i. Relative to the ordinary lower bound T_{k−2}, their size gives increases ≥(i−2)+(k+2−i)=k. For the hook tail the ordinary selected rows of indices j≥2 give improvement i−1, and one extra row of size d_i contributes d_i−1≥k+1−i, again adding ≥k. If i=1, one of the two largest rows stays in that tail, so the same argument works. Applying the row argument to λ' covers the column case: conjugation preserves both dimension and number of distinct sizes, so λ' also has a roomy repeated block. Thus every framework-tail count is ≥T_{k−1} when dimension=k+1. For k=1 any needed lower bound here is just zero.

For every feasible fixed dimension R≥2 and every n≥T_R+1 this gives
```
min{d(λ,Fw_n):dim_loc(λ)=R} = T_{R−2}.
```
Indeed k ranges over R−1,R,R+1. In the first case use the roomy-block bound T_{k−1}; in the other two use T_{k−2}. The top-extended staircase (R+e,R−1,…,1) has a two-row tail of exactly T_{R−2}, attaining the result. The adjacent edge in the solution of Problem 5.4 shows that the nearest higher-side r/r+1 boundary vertex is at distance T_{r−1}, and the nearest lower-side (hence overall) boundary vertex is at distance max(0,T_{r−1}−1), since removing the bottom 1 and adding it to the top shortens the two-row tail by one (for r=1 it is already zero). The lower bound on the lower side follows by the distance triangle inequality across its edge to the higher-side vertex. These exact distances are independent of n at each fixed feasible R or r. Thus higher *fixed* layers and boundaries do not uniformly drift away from the framework; increasing the layer label requires quadratic growth in its minimum distance. This does not solve the full axial/spinal and central-neighborhood trace/concentration questions of 6.5.

## Extremizers (Problem 6.6) as an immediate structural corollary

Let R=Δ(n), known from the prior triangular threshold, and assume n≥2. A partition is extremal exactly when one of these holds: it has R distinct sizes and is not a staircase; it has R−1 distinct sizes and a roomy repeated block; or it is the staircase δ_{R+1} and n=T_{R+1}. This follows directly from the exact prior corner formula, since n≤T_{R+1} and a partition using ≥R+1 distinct sizes can only be that staircase. In particular every extremizer contains δ_{R−1}; it adds at most n−T_{R−1}≤2R+1=O(√n) cells to this staircase, so all extremizers are uniformly staircase-near in this natural sense. This is a direct corollary of known local/global formulas, retained as a useful structural answer rather than a claimed extra research count.

The finite audit below is supplemental and independent of the infinite constructions.

## Axial concentration radius of each fixed adjacent-layer boundary

For fixed r≥1, the exact boundary concentration radius of Definition 4.6 satisfies
```
ρ∂_(r,r+1)(n) = n/2 + O_r(√n)     (n→∞).
```
Here the central neighborhoods are the vertex sets of distance at most t to the self-conjugate axis, precisely [arXiv:2603.22546v1 §2.3](https://arxiv.org/html/2603.22546v1). The radius is the maximum such axial distance over the boundary, not its minimum. The witness λ of Problem 5.4 has first row n−T_r. Every self-conjugate size-n partition has first row (its first-column height as well) at most ⌊(n+1)/2⌋, since those two intersect in one cell. Hence λ's distance to the axis is ≥⌊n/2⌋−T_r.

For an upper bound applying to every partition λ of n≥3, let U=λ∪λ', a symmetric Ferrers ideal. Remove transposition orbits of maximal cells until the size first becomes ≤n. A cell and its transpose are both maximal, making this operation legal, and its decrement is one or two. The resulting symmetric ideal β has size n or n−1 and overlaps λ in ≥|β|/2 cells: every orbit in U contains at least one λ cell. If |β|=n, stop. Otherwise write d for β's Durfee rank. If (d+1)^2≤n, complete its (d+1)-square, adding at most d pairs and its new diagonal cell. The size is now n+2h for h≤d. Delete h maximal transpose pairs outside the fixed square, possible until the target since all cells outside it are off-diagonal. This yields a symmetric size-n partition and loses at most 2d old cells. If instead n<(d+1)^2, the final diagonal arm c_d of β is zero: an arm c_d≥1 would force a d×d square with at least 2d additional cells because all d arms decrease strictly, giving |β|≥d²+2d, whereas |β|=n−1<d²+2d. Remove the now maximal final diagonal cell, then extend the first row and first column by one mirrored pair. The only impossible empty remainder would require |β|=1 and n=2, excluded. Thus in either case the final overlap is at least (n−1)/2−2√n, proving the upper bound. The source's thin spine is within one of the axis, so the same leading growth holds for radius relative to it. This supplies a sharp leading asymptotic for the concentration-radius component of Problem 6.5 but does not classify all requested intersection traces.

## Degree-maximizer concentration also fails; sharp unbounded order

This is a **distinct** later question: Lyudogovskiy's [Axial Morphology, arXiv:2603.22546v1 Conjectures 5.4/5.5 and Problems 8.1/8.2](https://arxiv.org/html/2603.22546v1), now covering the previously missing degree invariant. [MathDB #373791](https://mathdb.com/p/373791/bounded-spinal-concentration-for-local-invariants-of-the-par)'s reader proof of unbounded axial/spinal concentration for local clique number and dimension already exists and explicitly leaves the degree case untouched. No exact prior degree disproof was located in the source, exact title/status searches, or the later papers inspected. We prove degree concentration radii are O(n^{3/8}) for all axial n and Ω(n^{3/8}) along an infinite explicit sequence. This is not a lower bound at every n: at triangular n the staircase is the sole degree maximizer and has radius zero.

Use the author's known [Degree theory arXiv:2603.27248v1 Theorem 3.7 and profile theorem](https://arxiv.org/html/2603.27248v1). Write n=T_s+q with 0≤q≤s; all degree maximizers have support s. If a is the number of active gaps (gap at least 2) and b the number of active multiplicities (multiplicity at least 2), every maximizer satisfies
```
a+b=c:=floor(sqrt(4q+1))−1,     T_a+T_b≤q.
```
Conversely any support-s partition with a+b=c is maximizing, since its degree is s(s−1)+c. The minimum of T_u+T_v over u+v=c is f(c)=floor((c+1)^2/4), and f(c)≤q<f(c+1). Therefore q−(T_a+T_b)≤q−f(c)=O(c+1); also T_a+T_b=(c²+2c+(a−b)²)/4 and q<f(c+1)≤(c+2)^2/4, so |a−b|=O(√(c+1)).

Let δ_s be the staircase diagram, and, for t≤s, let X_t be the cells formed by appending t,t−1,…,1 cells to its first t rows. Any support-s diagram with a active gaps contains δ_s∪X_a: the j-th active gap occurs at index at least j, so each distinct width of index i receives at least max(0,a+1−i) extra cells relative to the staircase, and the actual i-th row is at least this i-th distinct width. Conjugation reverses and exchanges the gap and multiplicity sequences, so the same reasoning for λ' gives that λ also contains δ_s∪(X_b)'. The extensions X_a and (X_b)' are disjoint for sufficiently large s, since a,b≤c≤2√s and the two sets are near opposite corners; e.g. s≥36 ensures a,b<⌊(s+1)/2⌋. Thus λ contains the symmetric diagram β=δ_s∪X_m∪(X_m)' with m=min(a,b). Its deficit is
```
n−|β|=q−2T_m=[q−(T_a+T_b)]+|T_a−T_b|
                  = O((c+1)^(3/2)),
```
using |T_a−T_b|=|a−b|(c+1)/2. We can reach a symmetric size-n diagram while keeping all but at most one β cell. If the deficit is even, repeatedly extend first row and first column by mirrored pairs. If it is odd and s=2d is even, add the next diagonal cell (d+1,d+1) first: δ_s already contains all its proper predecessors, and β does not contain it. If it is odd and s=2d−1 is odd, remove the final diagonal cell (d,d) first, which is still maximal because β differs from the staircase only in its remote first m rows and first m columns (X_m cells have other coordinate >d). Then extend by mirrored pairs. This gives d(λ,Ax_n)≤n−|β|+1=O((c+1)^{3/2})=O(s^{3/4})=O(n^{3/8}), uniformly over all degree maximizers. Finite small s do not affect the upper bound; the spine inclusion gives its same upper bound.

For a matching lower on a sequence, let M≥4, q=s=M²+2M, c=2M, t=⌊√M⌋, a=M+t, and b=M−t. Indeed f(c)≤q<f(c+1) (q=(M+1)²−1), and T_a+T_b=M(M+1)+t²≤q. Let ℓ=q−T_a−T_b=M−t². Form
```
λ = δ_s ∪ X_a ∪ (X_b)'  plus ℓ extra cells in its first row.
```
This is the canonical degree-maximizer construction from the source's exact profile proof, which can also be checked directly: first a gaps are at least 2, last b distinct widths have multiplicity 2, all remaining gaps and multiplicities are 1. Indeed the top and transposed extensions are disjoint, the top changes distinct widths without repetitions, and the transposed one duplicates the last b staircase widths. Slack only extends the already active first gap. Hence degree is maximal. Its conjugate has top X_b and transposed X_a, with slack in its first column, so the Ferrers graph distance between λ and λ' is
```
d(λ,λ') = T_a−T_b+ℓ = (2M+1)t+ℓ = Ω(M^(3/2)).
```
For any self-conjugate α, conjugation isometricity gives d(λ,α)=d(λ',α), so d(λ,Ax_n)≥d(λ,λ')/2. The spine lies within one of the axis, losing at most one from this lower bound. Since n=T_s+q=Θ(M^4), the two radii are Ω(n^{3/8}) on this sequence. All n≥3 are axial (an odd n is a symmetric hook, and an even n≥4 is represented by the two distinct odd diagonal hook lengths n−1 and 1). This disproves both bounded concentration formulations for the formerly unresolved degree case and proves its optimal worst-subsequence exponent, with degree/axis/spine results not double-counted.

## Independent exact finite replay

The first check builds adjacency from actual cell symmetric differences and computes exact clique numbers on neighborhoods, without using the corner formula for the maximum. It finds the maximum jump sequence for n=2,…,15 as [0,0,1,1,1,1,1,1,1,2,1,1,2,2] and checks the corner formula separately. The second check enumerates all partitions n=4,…,31, checks the nearest-framework dimensions against the exact formula, and tests 103 actual boundary witnesses. These separate finite checks ran successfully.
```python
from collections import Counter
from functools import lru_cache
from itertools import combinations

def partitions(n, cap=None):
    if not n:
        yield ()
    else:
        for a in range(min(n, n if cap is None else cap),0,-1):
            for tail in partitions(n-a,a):
                yield (a,)+tail

def ferrers(p):
    return {(i,j) for i,row in enumerate(p) for j in range(row)}

def local_dim(p):
    m=Counter(p);sizes=sorted(m,reverse=True)+[0]
    return len(m)+1-min((m[a]==1)+(a-b==1) for a,b in zip(sizes,sizes[1:]))

def triangular(k): return k*(k+1)//2

def frame_dist(p):
    cells=len(ferrers(p))
    return min(sum(p[2:]), sum(max(0,a-2) for a in p), cells-(p[0]+len(p)-1))

def exact_finite_jumps():
    result=[]
    for n in range(2,16):
        ps=list(partitions(n))
        shapes=[ferrers(p) for p in ps]
        neighbors=[0]*len(ps)
        edges=[]
        for i,j in combinations(range(len(ps)),2):
            if len(shapes[i]^shapes[j])==2:
                edges.append((i,j)); neighbors[i]|=1<<j; neighbors[j]|=1<<i

        @lru_cache(None)
        def omega(S):
            if S==0:return 0
            lo=S&-S; v=lo.bit_length()-1; R=S^lo
            return max(omega(R),1+omega(R&neighbors[v]))

        d=[omega(N) for N in neighbors]
        assert d==[local_dim(p) for p in ps]
        actual=max(abs(d[i]-d[j]) for i,j in edges)
        result.append(actual)
    assert result==[0,0,1,1,1,1,1,1,1,2,1,1,2,2]
    print('Raw Ferrers neighborhoods and exact cliques:',result)

def distance_and_boundary_checks():
    instances=0
    for n in range(4,32):
        observed={}
        for p in partitions(n):
            a=local_dim(p);distance=frame_dist(p)
            observed[a]=min(observed.get(a,n),distance)
        for R in range(2,99):
            if n<1+triangular(R):break
            l=(R+n-triangular(R),)+tuple(range(R-1,0,-1))
            m=(l[0]+1,)+l[1:-1]
            assert len(ferrers(l)^ferrers(m))==2
            assert (local_dim(l),local_dim(m))==(R,R-1)
            assert observed[R]==frame_dist(l)==triangular(R-2)
            assert frame_dist(m)==max(0,triangular(R-2)-1)
            instances+=1
    print('Exact layer/distance/witness checks:',instances)

if __name__=='__main__':
    exact_finite_jumps()
    distance_and_boundary_checks()
```

### Enumeration-free proof of the small gaps in the jump sequence

For 4≤n≤10 the maximum dimension is at most 3 by the triangular threshold, so a jump 2 would have to start at dimension 1. The only such vertices are the antennas, whose unique adjacent hooks have dimension 2. For n=12,13 the same observation means the only possible jump 2 is 2→4. A dimension-2 shape with one distinct size is a nonantennal rectangle (a^m), a,m≥2. After a move it has at most three distinct sizes; whenever all three occur, only the old size a can remain repeated and the immediately smaller size a−1 is present. Thus it cannot have dimension 4. The only dimension-2 shape with three distinct sizes is the staircase of size 6, not in this range.

It remains to consider a two-support dimension-2 shape (a^h,b^l), a>b. No block is roomy and repeated, so h≥2 implies a=b+1 and l≥2 implies b=1. If h=l=1 this is a two-row partition; a single transfer produces at most three rows, so the new dimension is at most 3 (three distinct sizes entail no repetition). If both multiplicities are ≥2 it is (2^h,1^l), conjugate to a two-row partition and covered by symmetry. If h=1,l≥2 it is a hook; a transfer can produce at most three distinct sizes, and in a three-support outcome the only repeated size can be 1 (the two moved occurrences have distinct new positive widths, also distinct from the remaining top width when it remains), so again no dimension 4. Concretely moving one unit between the long row and a 1, or between two 1s, is the only way to achieve three widths and all non-1 widths occur once. The remaining case h≥2,l=1 has a=b+1 and n+1=(h+1)a. For n=12 this is impossible since 13 is prime. For n=13 the only divisors with h+1≥3 and a≥2 give (a,h+1)=(2,7), making (2^6,1), conjugate to a two-row partition. Thus no jump 2 occurs at either size, completing the exact all-n jump formula without computation.
