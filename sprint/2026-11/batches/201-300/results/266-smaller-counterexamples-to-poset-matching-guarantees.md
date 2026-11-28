# Smaller counterexamples to poset matching guarantees

**Source:** [Original problem](https://mathoverflow.net/questions/513565/conjecture-about-posets).

Status: explicit counterexamples to C0, C1, C2 and C3, including a genuine lattice for the latter two. The existence of a C0 counterexample was reported previously in the primary question; our C0 witness is a quantitative improvement, not the first disproof. The C1 witness itself satisfies C0, and our especially small C2/C3 witnesses satisfy C1; their effect is not just the automatic implication from disproof of C0. Exact upper/lower extremal formulas and asymptotic separations are also obtained for template families. Comparison question μ_P(n)≥μ_L(n) is not answered here.

## Scope and priority
Fabius Wiesner, “Conjecture about posets,” https://mathoverflow.net/questions/513565/conjecture-about-posets and author's https://mathoverflow.net/posts/513565/revisions. For a finite poset P of order n≥2 with one greatest element, let U(a,x) be the set of minimal common upper bounds; for distinct anchors a,b, make a bipartite graph on separate copies P∖{b}, P∖{a}, joining x,y iff U(a,x)∩U(b,y)≠∅. The original C0 claims some graph has matching at least floor((n−1)/2). C1 requires a≺b, C2 further requires the edge to belong to a longest chain, C3 additionally requires a diagonal matching x=y. C1a is separately formulated for arbitrary symmetric join selectors (fixed on comparable pairs). The September 26 source edit reports a deleted answer giving 2^18+3 using three disjoint six-bit blocks and threshold four. “DSM” believes it valid and mentions attempting to reduce it. The live primary shows no answers, and exact title/source and construction searches did not reveal the smaller examples or stronger-variant formulas below. The author reports exhaustive C0 for n≤11 and DSM tentative UNSAT n13–15, neither is used here.

## A common Boolean-filter construction
Take L=2^D and k new incomparable elements p_i, no Boolean below any p_i, and put p_i<X for X∈L iff X∩B_i belongs to a nonempty upset F_i⊆2^{B_i}. The Boolean top remains greatest. The common minimal upper bounds of two Boolean elements consist of their union. U(p_i,x) for Boolean x is obtained by completing x∩B_i minimally into F_i, without changing x outside B_i. U(p_i,p_j) for i≠j is supported on B_i∪B_j (otherwise remove an outside bit). If e∈b∖a for distinct Boolean anchors, any eligible Boolean x in the a-side must contain e and cannot be b, so there are at most 2^{|D|−1}−1. If a non-Boolean x=p_i on that side can match, e∈B_i because outside B_i a minimal completion of a changes nothing. Thus the matching is bounded above by 2^{|D|−1}−1+Δ where Δ=max_e #{i:e∈B_i}. One may reverse anchors if necessary, since matching is symmetric under interchanging the copied sides.

## C2/C3: exact for principal supports, a 37-element counterexample and lattice of order 135
For nonempty prescribed S_i use B_i=S_i, F_i={S_i}. This is a join-semilattice: for distinct added elements the join is S_i∪S_j, and x∨p_i=x∪S_i for Boolean x. If |S_i|≥2, every chain containing a p_i has length (vertex count) at most 1+(|D|−|S_i|+1)≤|D|, so every longest chain (length |D|+1) is Boolean. For d=|D|≥2, the exact maximum restricted to longest-chain covers is
  2^{d−1}−1+Δ,
and is attained diagonally: take e achieving Δ and anchors a=∅, b={e}, with Boolean x=y containing e other than b and the p_i with e∈S_i. All these give identical joins, and the endpoints are excluded. Thus the Boolean 5-cube and the five cyclic pairs S_i={i,i+1} give n=32+5=37, longest-chain restricted maximum 17, target 18. This poset does satisfy C1: any cover p_i≺S_i has 31 allowable Boolean diagonal entries.

For a genuine lattice, modify by also declaring ∅<p_i, and require |S_i|≥3. Joins otherwise stay as above except ∅∨p_i=p_i. A finite join-semilattice with a bottom is a lattice (the join of all common lower bounds is the meet). Longest chains are still all Boolean, since a chain using p_i has length at most 2+(d−|S_i|+1)≤d. The same exact formula holds by taking a={f}, b={f,e}, f≠e. Take d=7 and the seven cyclic consecutive triples (or Fano lines), Δ=3. Then n=135, maximum 66, target 67, so C2/C3 fail even in a lattice.

In both variants repeat each cyclic support t times as distinct inserted elements. For pairs or triples of size h=2 or h=3 respectively, n=2^d+dt, and the exact restricted optimum is 2^{d−1}−1+ht. Letting t→∞ for any fixed d gives limiting fraction h/d; hence no positive universal linear lower bound holds for C2/C3, even in lattices. Taking t=2^d and d→∞ gives O(n/log n).

## C1: n=521 with C0 true, exact maximum cover matching 259
Use d=9, k=9, cyclic blocks B_i of four consecutive points, and F_i={Z:|Z|≥2}. All Boolean covers have matching at most 255+4=259, and ∅≺{e} attains this diagonally: all 255 other Boolean x containing e, plus each of the four p_i in whose filter an eligible minimum can be chosen containing e. More precisely, since b={e}, U(∅,p_i) consists of all the two-subsets of B_i, and U(b,p_i) consists of the two-subsets of B_i containing e when e∈B_i.

Every other cover is p_i≺A with A a two-subset of B_i. For Boolean x in the p_i-side, a necessary condition to match is a minimal completion containing A. In each outside fiber the local x must be a subset of A (four choices total, including A) or a strict superset of A (three choices); all other x are either already a ≥2-element incomparable set, or cannot complete inside A. Thus at most 7·32−1 eligible Boolean rows (subtract forbidden x=A), plus at most eight inserted rows (x=p_i cannot match a common bound above A). This is 231. So µ_cover=259<floor(520/2)=260. But C0 is true: ∅,p_i give all 11·32=352 Boolean x=y already satisfying the filter.

General exact cover formula when d is partitioned into r equal b-blocks and each threshold t filter (1≤t≤b) is represented by s identical new points. Put k=rs, N=2^d. Both classes of cover attain their upper bounds diagonally; consequently the cover maximum is
  max(N/2−1+s, (2^t+2^{b−t}−1)·2^{d−b}−1+k−1).
For the p_i≺A term the eligible Boolean rows are exactly the local subsets/supersets of A; all other inserted points match diagonally (identical supports give A itself as shared minimum; disjoint supports let a minimal common upper bound be A plus any minimal t-subset in the other block). This is the same upper argument as n521. The formula assumes t≥2, so every coordinate e belongs to a threshold-minimum but no p_i lies between two Boolean elements (the latter holds for any t). By taking d=b², r=b, t≈b/2, and s≈N/(2r), both terms are (1/2+o(1))N while n=(3/2+o(1))N. Thus no universal C1 lower bound with coefficient strictly larger than 1/3 can hold.

## C0: n=16,391, with an exact 64-mask matching certificate
Let D contain two labelled copies of each of the seven lines of the Fano plane (e.g. nonzero binary vectors as points, lines triples x+y+z=0). For each of seven points i, let B_i be the six coordinate copies of its three incident lines, listed in consecutive pairs (any fixed order of the lines suffices). In local integers 0..63, the upset is the eight popcount-four masks
  M=[15,23,27,45,46,53,54,57]
together with all seven masks of popcount ≥5. The total is 15. Each of the three consecutive pairs of bits lies in exactly three masks from M. Each Boolean coordinate belongs to precisely three B_i, and |B_i∩B_j|=2 for distinct i,j, exactly a consecutive pair in each.

Set N=2^14 and n=N+7. Boolean–Boolean anchor matchings are ≤N/2−1+3=N/2+2, using the first bound above. For a Boolean anchor a and p_i, first suppose a has a bit e outside B_i. The p_i-side Boolean x must contain e (since its minimal completions only modify B_i), with x=a excluded, so ≤N/2−1. At most three p_j may qualify, as every U(p_i,p_j) support is contained in B_i∪B_j, and to contain e requires one of the three B_j through e. The p_i row itself cannot have an upper bound of a. Thus ≤N/2+2.

Otherwise a⊆B_i. On Boolean-only rows/columns the matching is a union of identical graphs over outside fibers (the outside x-coordinates must be identical because a is local). In a 6-bit graph with left output set {a OR x} and right output sets the inclusion-minimal mask members of F above y, the maximum matching, maximized over all a at each popcount, is [15,23,31,31,29,9,1]. A transparent deterministic exact Python verification follows. Hence the full matching has at most 31·2^8+14 edges, allowing up to 14 extra for edges incident to inserted vertices, strictly below N/2+3.

For p_i,p_j with i≠j, bound p_i-side Boolean rows in each fixed outside fiber of B_i∪B_j. If x can be completed by adding only bits in B_i to a common upper bound above p_j, its four bits in B_j∖B_i have at least three ones (five patterns), or exactly two ones forming one of the three qualifying pairs obtained by deleting the shared pair from M. Fewer are impossible. This is at most half of the patterns in that fiber (8/16 on the private bits); in fact one fewer, because choose all four private bits of B_i, exactly one of the shared bits, and a qualifying two-pattern on the private bits of B_j. Then x lies above p_i with five local bits, so U(p_i,x)={x}, which is not above p_j (its B_j pattern has only three bits). Such x is in the crude count but cannot be matched. There are 2^4 outside fibers, leaving at most N/2−16 Boolean rows and at most seven exceptional rows, also strictly less than N/2+3. Thus every matching has ≤8194<8195 as required. In fact Boolean covers attain 8194 diagonally because every bit in a block lies in some minimal filter set, as in the C1 argument; the other cases have the proved upper bound. Accordingly the full optimum of this particular poset is exactly 8194.

Self-contained local replay, only integer masks and exact augmenting paths:

```python
def match(L, R):
    pre = {}
    for j, row in enumerate(R):
        for z in row: pre.setdefault(z, []).append(j)
    adj = [sorted({j for z in row for j in pre.get(z, ())}) for row in L]
    mates = {}
    def aug(i, seen):
        for j in adj[i]:
            if j in seen: continue
            seen.add(j)
            if j not in mates or aug(mates[j], seen):
                mates[j] = i
                return True
        return False
    return sum(aug(i, set()) for i in range(len(L)))
M = [15,23,27,45,46,53,54,57]
F = sorted(M+[x for x in range(64) if x.bit_count() >= 5])
U = [[z for z in F if z&x==x and not
      any(w != z and w&x == x and w&z==w for w in F)]
     for x in range(64)]
v = [match([(a|x,) for x in range(64)], U) for a in range(64)]
assert [max(v[a] for a in range(64) if a.bit_count()==i)
        for i in range(7)] == [15,23,31,31,29,9,1]
assert [sum(x&z==z for x in M) for z in (3,12,48)] == [3,3,3]
```

C1a is false using this same C0 witness by taking any symmetric selector of minimal common upper bounds (on a comparable pair their larger element is the unique minimum); no separate novelty claim. For lattice variants C0 and C1 are equivalent: any matching for a,b contains at most #{x:a∨x≥b}−1 rows. Orient so a∨b>a; choose any a≺c≤a∨b. If a∨x≥b then a∨x≥c. For the cover a≺c, all x with a∨x≥c diagonally satisfy a∨x=c∨x, except the forbidden x=c; x=a never qualifies. Thus the cover attains a matching at least as large. For the same reason C2 and C3 are equivalent when joins are single-valued. The 135-element example refutes their strengthened prerequisite, not C0 for lattices.

## C1a: an independent wholly analytic counterexample that satisfies C0
Take three disjoint five-coordinate blocks B_i, and F_i={Z⊆B_i:|Z|≥3}. This time the ordinary C0 holds, but a single symmetric selector defeats the threshold. Denote N=2^15 and n=N+3=32771. In each B_i choose two reserved triples with union B_i (e.g. 123 and 345). For p_i and Boolean y: if y already meets the filter, choose y; otherwise complete y on B_i to some nonreserved triple containing y∩B_i without modifying outside bits. This always exists, since any pair lies in three triples and only two are reserved, and smaller subsets extend to some pair. For p_i,p_j distinct choose the union of one prescribed nonreserved triple from each block. Choose p_i on (p_i,p_i) and Boolean union on two Boolean elements. All selections are symmetric and are minimal common upper bounds, hence obey the source’s stipulation on comparable inputs.

Boolean–Boolean anchors allow ≤N/2−1+1=N/2 by the block degree bound. For p_i vs p_j distinct, every Boolean row on p_i side needs ≥3 of the B_j bits already present, since selectors only change B_i; this is exactly N/2 possibilities. An inserted row besides p_j either is p_i (selects p_i) or adds a triple outside B_j, and cannot match. For p_i and Boolean a with e∈a∖B_i, at most N/2−1 ordinary rows contain e (subtract the excluded a); at most one extra p_j can create e, and p_i itself cannot match.

For a⊆B_i, let d=|a|. On ordinary Boolean x of the a-side the count of rows with an output z containing a in a fixed outside fiber is 2^d per z on B_i. If d≤2, an exceptional a-side row x=p_j cannot match because its B_i pattern is exactly a, too small. An exceptional p_i-side p_j contributes only another occurrence of a nonreserved triple, in its corresponding outside fiber; p_i itself cannot match. In each fiber the following bounds already allow such contributions. For d=0, capacity one per eligible output and there are |F_i|=16 outputs. For d=1, there are six eligible triple outputs with capacity two, and five eligible above-threshold outputs, each of the latter occurring on the p_i side just once. At least one eligible triple is reserved and occurs on the p_i side at most once, so the bound is 6·2−1+5=16. For d=2, the bound is 3·4+4=16. Here an above-threshold output can only be produced by its own ordinary row on the p_i side, not an exceptional row. For d≥3 the ordinary cap is at most 11 per fiber (d=3 permits one triple at capacity eight and three larger outputs; d=4,5 permits two or one larger outputs), and allowing six exceptional incidences leaves the count far below N/2. Thus every selected matching has size ≤N/2, strictly below floor((n−1)/2)=N/2+1.

On the other hand, the unselected C0 holds on this same poset. Fix Boolean a={e}⊂B_i and other anchor p_i, and keep any outside fiber fixed. The five above-threshold z⊇a provide five diagonal rows x=y=z. Each of six triples z⊇a provides two different diagonal rows x=y=z and x=y=z∖{e}, since z is a minimal completion of the latter and equals its Boolean join with a. These 17 rows are distinct and avoid forbidden endpoints. Thus C0 has a matching of size at least 17·2^10, above the threshold. This independently refutes the selector strengthening, not merely by implication from a C0 counterexample.

## Smaller C0 witness: n=8205, exact optimum 4101
A second six-bit filter certificate improves the Fano construction to a 13-coordinate cyclic one. Put D=Z/13Z, let Q=[0,1,2,3,5,8], and add p_i for all i∈D. The six positions of B_i are i+Q in the stated order modulo 13 (do not sort this translated tuple). The common local upset is all masks of popcount ≥5 and M=[27,29,30,45,46,51,53,54]. This gives N=8192 and n=8205. Every e belongs to exactly six blocks. Boolean–Boolean anchors, or p_i vs a Boolean a containing e outside B_i, are bounded by N/2−1+6=4101 exactly as before, counting eligible rows on one side. For a⊆B_i the maximum local capacities by popcount stay [15,23,31,31,29,9,1]; the entire matching is ≤31·2^7+26=3994. For p_i vs p_j, translation and anchor interchange reduce the difference to δ=1,…,6. The Boolean subgraph in each outside fiber is exactly the maximum matching computed on the union of the two blocks; the independent exact check gives (union size, local matching) respectively (9,212), (9,240), (9,225), (11,597), (9,250), (10,426). Multiplying by 2^{13−union size} gives capacities 3392,3840,3600,2388,4000,3408, at most 4000. Allowing up to 26 edges meeting exceptional rows/columns still gives at most 4026. Thus all matchings ≤4101 strictly below floor((8205−1)/2)=4102. A Boolean cover ∅≺{e} attains 4101 diagonally, since all six relevant blocks have some minimal filter member containing e, so the overall maximum is exactly 4101. This is about 32 times smaller than the deleted model reported on the primary. We do not claim absolute minimality. Among models with all local blocks of size six and using the basic uniform degree cap Δ≤floor((k−1)/2), the 13-coordinate dimension is minimal by 6k≤d floor((k−1)/2), and on d=13 necessarily k≥13.

For an independent replay execute the function match above and then:

```python
Q = [0,1,2,3,5,8]
M = [27,29,30,45,46,51,53,54]
F = sorted(M+[x for x in range(64) if x.bit_count() >= 5])
U = [[z for z in F if z&x==x and not
      any(w != z and w&x==x and w&z==w for w in F)]
     for x in range(64)]
v = [match([(a|x,) for x in range(64)], U) for a in range(64)]
assert [max(v[a] for a in range(64) if a.bit_count()==i)
        for i in range(7)] == [15,23,31,31,29,9,1]
def lifted(order, t):
    masks = [sum(1<<j for k,j in enumerate(order) if x>>k&1)
             for x in range(64)]
    ans = []
    for x in range(1<<t):
        local = sum(1<<k for k,j in enumerate(order) if x>>j&1)
        ans.append(tuple(masks[z] | (x & ~masks[63]) for z in U[local]))
    return ans
pairdata = []
for delta in range(1,7):
    R = [(x+delta)%13 for x in Q]
    Y = sorted(set(Q+R))
    a,b = ([Y.index(x) for x in Z] for Z in (Q,R))
    pairdata.append((len(Y),match(lifted(a,len(Y)),lifted(b,len(Y)))))
assert pairdata == [(9,212),(9,240),(9,225),(11,597),(9,250),(10,426)]
```

## C0 amplification to a linear gap on infinitely many orders
For the 8205-element cyclic witness P, let q=8205, c=4102. Dropping the two endpoint exclusions, every anchor pair still has maximum at most c: the Boolean–Boolean and outside-coordinate cases have a one-side candidate list of size at most c *containing* the otherwise forbidden endpoint (this is exactly why they dropped by one above), and the other cases already have raw bound ≤4026. For P^r, select any coordinate where the two anchor tuples differ. Minimal common upper sets in a direct product are products of the local minimal-upper sets, so every matching edge projects to an edge of the raw graph in that coordinate. In the candidate-list cases this bounds the eligible side by c q^{r−1}−1, since the forbidden tuple belongs to that side's candidate list. In the other cases, lift a König minimum vertex cover of that raw factor graph to all remaining coordinates on its respective sides: this is a vertex cover of the product matching graph of size ≤4026 q^{r−1}<c q^{r−1}−1. Conversely, use anchors differing by ∅ versus {e} in the first coordinate only, as in the cyclic witness. The c allowable raw diagonal entries in that coordinate pair with every element on each other coordinate, and exactly one whole tuple (the larger anchor) is excluded. Thus the exact unrestricted optimum of P^r is c q^{r−1}−1, whereas the proposed threshold is (q^r−1)/2. Its gap is (q^{r−1}+1)/2, proving a genuinely linear asymptotic separation on this explicit infinite sequence of orders. No conclusion on μ_L is implied.
