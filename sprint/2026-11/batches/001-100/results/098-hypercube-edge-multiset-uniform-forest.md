# A uniform analytic replacement for the finite hypercube forest search

**Primary source:** [original statement](https://arxiv.org/html/2608.09983v1#S10).

**Scope:** Section 10 Problem 3: uniform analytic bound for the source forest-atom union estimate for every dimension d≥11, with explicit d=11 and d=12 seed inequalities; distinct from asymptotic order at serial 95.

**Result:** a single analytic recurrence controls every dimension starting at 11, with two small hand-checkable binomial-row seed bounds, rather than the source's 40-dimensional rational forest computation. In particular this is a closed proof that its forest-atom union bound is <1 uniformly for every d≥11. No use of the source's tabulated optima or of edge enumeration. If “uniform analytic estimate” is interpreted as forbidding even small explicit seed inequalities at d=11 and 12, flag that scope: the estimates below do use low-order binomial row bounds in those two seed dimensions, not the original finite rational search. Source Allikvere §10 Problem 3, https://arxiv.org/html/2608.09983v1#S10; credits its pair orbits and forest atom lemma in §§6–7.

## Uniform growth step

For an orbit of pairs of parallel edges write h+q=d−1 (h≥1); for cross directions h+q=d−2 (h≥0). For any pair of level vertices (a,b) with a≠b, write N_ab=|V_ab|+|V_ba|. For a chosen forest of k edges, its conservative term in the union bound is
[
W=N_{
m orb}(4/5)^k/sqrt{prod_{ab}N_{ab}},
]
because the source's `beta(N)≤√(2/(πN))` and π>25/8 give `beta(N)<(4/5)/√N`.

For each orbit in dimension d+2 choose a unique parent in dimension d by subtracting 2 from the larger of its two parameters h',q' (tie in favor of h'). This is always a valid parent for d≥11 (the larger child parameter is at least 6, and parallel h remains positive). Shift every level of its parent's forest up by one. In the source's explicit binomial cell formulas, adding two agreeing bits replaces r by r+1; adding two differing bits replaces p by p+1. Either shifts both levels by one, keeping any cross-direction free bits unchanged. It maps each contributing term injectively into a term of the child's corresponding cell. If m is the parent parameter increased by two, each binomial factor increases by at least
[

rac{inom{m+2}{j+1}}{inom mj}
=
rac{(m+2)(m+1)}{(j+1)(m+1-j)}
ge
rac{4(m+1)}{m+2}ge10/3 ,
]
since m≥4. This holds also for both orientations of each cell. The shifted level edges remain a forest with the same rank.

The orbit sizes from Lemma 13 have the same parent-to-child ratio in both families:
[

rac{N_{
m orb}'}{N_{
m orb}}=
rac{4(d+2)(d+1)}{(m+2)(m+1)}<25.
]
Check: the parallel prefactor ratio is 4(d+2)/d and binomial numerator d(d+1); the cross prefactor ratio is 4(d+2)(d+1)/(d(d−1)) and binomial numerator d(d−1). For even d≥12 the combined ratio is at most 16(d+2)(d+1)/(d(d−2))≤16·14·13/(12·10)<25, since m+2≥d/2. For odd d≥11 it is at most 16(d+2)/(d−1)≤16·13/10<25, since m+2≥(d+1)/2.

All nonexceptional seed forests below have at least 9 edges. Any inherited child term is therefore <25(3/10)^(9/2)<1/2 times its parent, and a parent has at most two children (increase one parameter by 2). The sole seed family with fewer edges is parallel q=0. It has only one possible child under the parent rule (continue increasing h), has k≥5, and its orbit ratio is 4(d+2)/d<5. Thus its only child's term is <5(3/10)^(5/2)<1 times the parent. No new short forests arise. Hence the sums of our explicit forest terms in each parity are nonincreasing starting from dimensions 11 and 12. It remains to give small seed bounds <1.

## Two elementary seed estimates

Order level vertices first by increasing |2a−(d−1)|, then by increasing a. From a vertex pick at most one edge to an earlier vertex, if one of adequate cell size is available. Any such edge set is a forest: its largest-ranked vertex on an alleged cycle would have two outgoing edges. Use the row lower bounds shown next; rows with a zero are omitted. Cross rows use a **single** contribution to one oriented cell and its symmetric reverse (not a sum of free-bit configurations); parallel rows use their exact single contribution and reverse. The list is in order a=0,…,d−1.

| d | Orbit class | Uniform row lower bounds N_ab |
|---|---|---|
| 11 | Cross, all h | 2,10,36,80,120,0,120,80,36,10,2 |
| 11 | Parallel, even h, q>0 | 4,24,96,224,0,0,280,224,96,24,4 |
| 11 | Parallel, odd h, q>0 | 4,20,84,200,400,0,400,200,84,20,4 |
| 12 | Cross, all h | 2,10,42,100,180,0,200,180,100,42,10,2 |
| 12 | Parallel, even h, q>0 | 4,24,112,300,504,0,0,504,300,112,24,4 |
| 12 | Parallel, odd h, q>0 | 4,24,112,300,504,0,800,560,300,112,24,4 |

**Closed-form row certificate / hand replay.** The earlier destinations for row a below the center are exactly `[a+1,d−2−a]`; above the center the interval is `[d−1−a,a−1]`. The middle earlier root (floor((d−1)/2)) has none; in d even the right center has the left center as its one earlier destination. Write `[L,U]` for this interval. For parallel set ε=η=0; for cross try ε,η∈{0,1}. Put u=a−η and B=h+a+ε−η. The possible p are exactly the integers in
[
[max(0,u-q,lceil(B-U)/2
ceil), min(h,u,lfloor(B-L)/2
floor)].
]
Indeed r=u−p and b=B−2p, so these are precisely the constraints on p,r and the earlier destination. If the interval is nonempty the maximal single contribution occurs at p equal to `floor((u+1)(h+1)/(h+q+2))` clamped to the interval. To verify the mode, use the consecutive ratio `(h−p)(u−p)/[(p+1)(q−u+p+1)]`; it crosses 1 at the stated integer mode (two modes at equality do not matter). Use `4*C(h,p)*C(q,u−p)` for parallel or twice the binomial product for cross; the factors include reversal, bijective by p→h−p and swapped free bits for cross. Thus taking the best of the four explicit values (one for parallel) yields each row minimum as h varies over its stated base range. The table is verifiable by these small binomial substitutions, with no forest optimization or floating point. For parallel q=0 choose the matching across the middle, with cell bounds `4*C(d−1,p)` for 0≤p<(d−1)/2; its 5 or 6 edges are the short family.

For base cross orbits, the total orbit pair count is `C(d,2)*2^(2d−2)`. In each ordinary parallel parity use the slightly overlarge bound `d*2^(2d−4)` on the total orbit count (sum the even/odd binomial coefficients); for q=0 the count is `d*2^(d−2)`. Using these factors and products of nonzero entries of the displayed rows in `(4/5)^k / √product`, the following loose rational bounds follow directly by squaring; all are strict:

| d | Cross | Parallel even q>0 | Parallel odd q>0 | Parallel q=0 |
|---|---|---|---|---|
| 11 | 9/10 | 1/80 | 1/1000 | 1/50 |
| 12 | 1/8 | 1/1000 | 1/1000 | 1/1000 |

The sums are <1. The preceding analytic recurrence now bounds every d≥11. Applying the forest atom lemma and union bound gives the same probabilistic existence threshold without any per-dimension rational certificate or search for a maximal-weight forest.
