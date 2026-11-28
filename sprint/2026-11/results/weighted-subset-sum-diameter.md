# Weighted subset-sum graph diameter: exact unit-weight refutation, general main question open

2026-11-28. Primary Robin Houston, [MO138408](https://mathoverflow.net/questions/138408/diameter-of-subset-sum-graph) (2013), current zero answers, asks whether component diameters admit a polynomial bound in \(n=|X|\). In his self-comment the author explicitly refers to the hypothesis that every component diameter is at most \(|X|/2\). This sharper candidate is false already with unit weights for all even orders, and the unit-weight diameter can be computed exactly.

Priority: exact title/ID, relevant diameter wording, LeftToSolve and the subset-sum reconfiguration literature did not reveal a prior explicit counterexample to the \(n/2\) hypothesis. The primary already gave a different example, \(2m\) weights 1, \(k=m-1,c=m\), with diameter \(m\), not a refutation. [Ito–Demaine 2014, Section 4](https://erikdemaine.org/papers/SubsetSumReconfiguration_JOCO/paper.pdf) explicitly leaves a polynomial bound for the equivalent single-item reachability model open; the [2026 erratum](https://erikdemaine.org/papers/SubsetSumReconfiguration_JOCO/erratum.pdf) corrects strong NP-hardness to NP-hardness, not the diameter. [Cardinal–Demaine–Eppstein–Hearn–Winslow 2020, Section 3](https://arxiv.org/abs/1805.04055) prove PSPACE-completeness for keeping the sum exactly fixed and adding/deleting up to three items simultaneously; that does not give this diameter since a same-exact-sum pair has no edge here. Their Section 4 handles one-at-a-time moves with a constant number of independent numerical coordinates, not this single-interval restriction. The general polynomial bound is unresolved in this note.

## Exact unit-weight formula

Suppose \(0\le k<n\), \(c\ge k+1\), and all \(n\) weights are one. Put \(h=c-k\). For any distinct feasible sets \(S,T\) the graph distance is
\[
d(S,T)=1+\left\lceil\frac{\max(0,k-|S\cap T|)}{h}\right\rceil.
\]
If \(|S\cap T|\ge k\) there is a direct edge. Otherwise, on any edge from \(A\) to \(B\), at most \(h\) new target elements are gained, because
\[
|B\setminus A|=|B|-|A\cap B|\le c-k=h.
\]
The penultimate vertex in any path to \(T\) already contains at least \(k\) target elements. Thus the first \(d-1\) steps must gain at least \(k-|S\cap T|\) target elements, proving the lower bound (including when \(S\) or \(T\) is an inclusion-minimal set). For the matching upper bound, while the current state contains fewer than \(k\) target elements, choose a \(k\)-subset of the current state containing all present target elements and add \(\min(h,k-\#\text{present targets})\) new target items. The new state is feasible and adjacent to the old, since it retains the chosen \(k\)-subset. Once at least \(k\) target items are present, go to \(T\) in one further edge. In this case the last edge cannot be a coincident state mislabeled as an edge: the constructed state retains at least one nontarget item from the immediately previous \(k\)-subset. Thus the formula is exact and proves connectivity.

Minimum intersection of feasible sets is \(\max(0,2k-n)\), attained by two \(k\)-sets when \(k>0\) (and the \(k=0\) diameter is trivially 1). Therefore the unit-weight diameter is
\[
1+\left\lceil\frac{\min(k,n-k)}{c-k}\right\rceil .
\]
When \(c=k\) each distinct vertex is isolated, and when \(k=n\) there is only one vertex. Thus at \(k=\lfloor n/2\rfloor\), \(c=k+1\) the exact diameter is \(\lfloor n/2\rfloor+1\), strictly greater than \(n/2\) for every \(n\ge2\). For \(n=2m\), complementary \(m\)-sets are the endpoints, and when \(n=2\) the path explicitly goes from one singleton through the full set to the other singleton. The penultimate-vertex argument explains why the final edge cannot supply the final missing target item toward the required \(k\); the preceding path has already accumulated all \(m\).

## Connection to single-item reconfiguration

Write \(D=c-k\). An edge \(S,T\) in Houston's graph can be expanded into single-item moves by deleting to \(S\cap T\) one item at a time then adding items to reach \(T\). Every intermediate weight is in the feasible band by positivity, and at most \(n\) moves are used. Conversely every feasible single-item move is an edge. Hence components coincide and, for their two metrics,
\[
d_{\rm Houston}\le d_{\rm one-item}\le n\,d_{\rm Houston}.
\]
A uniform polynomial bound in the number of items exists for one formulation iff it does for the other. In particular, nonpolynomial diameter cannot be drawn as a consequence of the 2018/2020 three-at-once exact-sum model.

An item with weight \(>D\) is frozen throughout a component by the single-item equivalence. If all items differing between two feasible sets have weight \(\le D/2\), they can be reconfigured directly by toggling each mismatch exactly once: at any state the down and up slack sum to \(D\); if both a deletion and an addition remain, and neither move is currently possible, their sizes would sum to more than \(D\). If only one sign remains, the feasible final total makes every remaining move on that side possible. In particular the full exact graph after fixing \(h\) large items \(D/2<w_i\le D\) has contracted quotient on at most \(2^h\) fibers; all fibers are connected by the small-item argument, each of diameter at most \(n-h\). Lifting a shortest quotient walk gives a bound \((n-h+1)2^h-1\) on the full one-item diameter in each component. This is polynomial when \(h=O(\log n)\), but not a general polynomial bound.


## Exact distance strictly exceeding the item count (exploratory strengthening)

A distinct 14-item example also refutes the more natural tentative bound n. Use ordered weights
\[
(135,170,95,93,154,158,118,96,171,173,169,92,158,115),
\]
and interval [1085,1258]. In least-significant-bit-first indexing, the distance from mask 3687 to 11833 is exactly 17. There are 3031 feasible masks, and the start component consists of 2179 masks in the following BFS layer sizes:
\[
1,3,28,107,272,375,252,122,82,150,204,84,11,38,141,205,96,8.
\]
One shortest path is
\[
3687,3695,9839,9854,10078,9567,11551,11579,10559,8575,511,4599,5109,4861,5881,3833,11897,11833.
\]
Exact standard-library replay follows, with BFS directly using the original graph rather than individual toggles.

```python
from collections import deque
w = (135,170,95,93,154,158,118,96,171,173,169,92,158,115)
lo, hi, a, b = 1085, 1258, 3687, 11833
s = [0] * (1 << len(w))
for x in range(1, len(s)):
    s[x] = s[x & (x - 1)] + w[(x & -x).bit_length() - 1]
verts = [x for x in range(len(s)) if lo <= s[x] <= hi]
assert a in verts and b in verts
d, q, layers = {a: 0}, deque([a]), [1]
while q:
    x = q.popleft()
    for y in verts:
        if y not in d and s[x & y] >= lo:
            d[y] = d[x] + 1
            q.append(y)
            if d[y] == len(layers):
                layers.append(0)
            layers[d[y]] += 1
assert (len(verts), len(d), d[b]) == (3031, 2179, 17)
assert layers == [1,3,28,107,272,375,252,122,82,150,204,84,11,38,141,205,96,8]

```


All weights are above half the width (173/2). In this regime a one-item path must alternate additions and deletions, so each nontrivial component spans two adjacent ranks, say r and r+1. Put \(d_i=D-w_i\), \(T=rD-k\), and let \(s=T-\sum_{i\in S}d_i\) at a lower-rank configuration S. For an actual edge between rank-r S and rank-(r+1) U, the two required conditions are \(\sum_{i\in S}d_i\le T\) and \(\sum_{i\in U}d_i\ge T\): the omitted original upper/lower inequalities follow by positive weights and inclusion. Thus a lower-to-lower exchange of a selected a for an unselected b via S+b is permitted iff \(s\le d_b\le s+d_a\); the next slack is \(s-d_b+d_a\). The example shows long detours even in this sharp two-level regime, but not superpolynomial growth.

Further priority: [Frank–Suksompong (2026), §4, following Theorem 4.1](https://arxiv.org/html/2609.15358v1#S4) explicitly defines the same positive integer interval, single-item subset reconfiguration problem and still identifies membership in NP as open. Their separate quadratic lower bound, Theorem 4.4, is for two-agent EF1 with exchanges and does not transfer back to this problem. [Kam–Kamali–Miller–Nishimura (2024)](https://arxiv.org/abs/2405.05535) study the closely related repacking model; their general hardness allows arbitrarily many bins, and their positive small-item / powers-of-two results do not give a full two-bin bound for arbitrary weights. Two labelled bins of capacities c and total-item-weight minus k are equivalent to one-item subset reconfiguration by assigning the selected subset to the first bin; unequal capacities can be made equal using two immovable ballasts: choose a common capacity C > max(C1,C2)+D and place ballast C−Ci initially in bin i. The aggregate slack remains D and neither ballast can ever fit in the other bin.


## Additional exact structural and polynomial-diameter partials

**Buffer-mass theorem.** Freeze items heavier than \(D=c-k\); absorb their fixed contribution into the endpoints of the interval. Split the remaining items into buffer items \(B\), each of weight at most \(\delta\le D/2\), and other items \(H\), each of weight at most \(D-\delta\). Let \(b=w(B)\). For a fixed selected \(U\subseteq H\), the feasible assignments of buffer items form a single fiber of diameter at most \(|B|\) in the one-item graph (by the opposite-slack greedy argument above), whenever nonempty. The fiber is nonempty precisely if \(k-b\le w(U)\le c\): if the interval \([k-w(U),c-w(U)]\) contains 0 or b use the empty or full buffer, and otherwise it has width D and contains a prefix sum of any ordering of B (gaps at most \(\delta\)).

The same reasoning for two vertices \(U,U+i\) of the projected family shows that the quotient graph is *exactly* the one-item graph for weights on H and interval \([k-b,c]\). Their fibers have a connecting edge precisely when some common buffer weight lies in \([k-w(U),c-w(U)-w_i]\). This interval intersects \([0,b]\) because both projected vertices are feasible. If it contains 0 or b that endpoint works; otherwise its length is \(D-w_i\ge\delta\) and it contains a prefix sum. In particular, if \(D+b\ge 2\max_{i\in H}w_i\), then by the greedy argument the projected family is connected and has one-item diameter at most \(|H|\). The full component on this fixed frozen assignment is then connected with diameter at most \((|B|+1)|H|+|B|\). This does not cover general heavy-only instances or where huge movable items nearly exhaust D.

**Fixed number t of distinct movable weights.** For given reachable endpoints S and T, partition the movable items into at most \(4t\) classes according to weight and the two yes/no membership bits in S and T. The quotient state records counts selected per class and has at most \((n+1)^{4t}\) states. Any feasible quotient path lifts to a feasible labelled path: at an increasing count choose any unselected item of that class, and at a decreasing count choose any selected one. The target class counts force the exact T since every class is either fully inside or fully outside T. Thus the diameter is at most \((n+1)^{4t}-1\) in both graph conventions, polynomial for bounded t.

**A largest common item may have to move.** For weights \((42,24,23,41,34,45)\), interval [78,128], the start mask 7 and target mask 9 both omit the largest item (bit 5). Yet bit 5 must be toggled by any one-item path: ignoring bit 5, the start component is exactly \(\{7,14,19,21,22,23,26,28,30\}\), as checked by its 5 possible one-bit flips for each mask. In the full graph the one-item path
\(7,23,22,54,52,48,49,33,41,9\)
connects them. The same necessity holds for original-graph paths, since their edge factorization never changes an item absent from both endpoints. Thus an induction fixing each already-correct heaviest item is not generally valid.


**A gap rule in the heavy-only deficit presentation.** Take a distinguished marker of deficit \(M\), and let the two largest deficits of any other (distinct) items be \(a\ge b\). If \(M>a+b\), no component of the heavy graph after deleting all edges that switch that marker can be joined to another nontrivial component on the opposite marker side. Indeed, a marker edge crosses from a lower state S to the upper state S+marker. Write \(s=T-d(S)\). Having a non-marker neighbor on the lower side requires an unselected \(i\ne\mathrm{marker}\) with \(d_i\ge s\); having one on the upper side requires a selected \(j\in S\) with \(d_j\ge M-s\). These two items must be distinct, giving \(a+b\ge M\). Consequently every marker edge attaches at most one nontrivial side; the possible new singleton on the other side has just this one marker edge, so the diameter increases by at most 2 over the largest diameter in the two fixed-marker layers. At equality the crossing condition can be extremely restrictive, but this observation does not bound instances with many comparable deficits.

The simplest extreme-key strategy (weight exactly D) also lacks the hoped-for symmetry of boundary reachability. For weights (11,10,5,7,10,1,8) and interval [21,32], bit 0 of weight D=11 may be added only to an exact-21 subset of the other bits. There are exactly two such masks, 50 and 108. They are joined when bit 0 is absent, along \(50,54,22,30,28,60,124,108\). When bit 0 is present, the masks 51 and 109 are in distinct components if bit 0 is held fixed; this is an exact six-bit BFS check (all masks <128, induced by sums 21 through 32). Thus the upper versus lower slab connectivity relations on the same exact boundary can differ, and a largest marker can create a necessary detour even at weight exactly D.


**Comparable heavy deficits have linear diameter.** Suppose all movable item weights are >D/2, and all deficits \(d_i=D-w_i\) lie in \([a,b]\) with \(0<a\le b\le 3a/2\). On any given pair of adjacent ranks \(r,r+1\), there is at most one nontrivial component, and its diameter is at most \(6r+2\) in the one-item graph.

Call a lower-rank state central when its slack \(s=T-d(S)\) lies in \([0,a]\). Every central state can be joined to any other in at most \(r\) exchanges: arbitrarily pair distinct desired entering/leaving items of S and the target; the exchange changes reproduce the endpoint slack difference, and have magnitudes at most \(b-a\le a/2\). Order them greedily, keeping slack in \([0,a]\), because if both signs remain then at least one available change fits (opposite slack capacities add to \(a\)); if only one sign remains the feasible final slack certifies the monotone suffix. Such a scheduled exchange is legal in the heavy graph because pre-exchange slack is at most \(a\le d_{\rm entering}\), and post-exchange slack is nonnegative.

For any nonisolated lower state with \(s>a\), go toward the canonical set P of the r largest deficits (fixed tie order): take a maximum-deficit missing item from \(P\setminus S\) and a minimum-deficit selected item from \(S\setminus P\). Such a missing item maximizes deficit among all missing items, so it can be added by nonisolation. The exchange also leaves slack at least \(s-(b-a)>0\). Repeat until central or at P, in at most r exchanges. Intermediate states remain nonisolated by the reverse of the last exchange. If P has slack >a then no central state exists, and all nonisolated lower states reach P. Otherwise every nonisolated lower state reaches central before or at P (P need not be feasible). Add at most one edge for each endpoint of upper rank. Each exchange costs two edges, giving \(2(3r)+2\). Different rank-pairs cannot lie in the same nontrivial component, since any feasible one-item walk with all weights >D/2 alternates its signs. This remains a restricted result.

Two immediate applications of these restricted lemmas: (1) if the buffer-mass hypotheses hold after freezing a set E of exceptional movable items, the whole graph has component diameter at most \(\big((|B|+1)|H|+|B|+1\big)2^{|E|}-1\), since there are at most \(2^{|E|}\) connected fibers in the quotient and a simple quotient path lifts. This is polynomial for \(|E|=O(\log n)\); the thresholds within each fiber differ only by translation. (2) For heavy-only deficits sorted in decreasing order, peel an initial string each of whose elements exceeds the sum of the next two deficits; each deletion costs at most 2 in the diameter bound by the gap rule. If the remaining deficits satisfy the comparable-deficit condition above, this also gives an overall linear bound. Neither covers arbitrary clusters of heavy deficits.
