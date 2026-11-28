# Sharp edge minimum for three strict core–corona inequalities

**Source:** [Original problem](https://arxiv.org/html/2603.10316v1).

**Status:** complete proof on 2026-11-28. The unrestricted minimum is six for every odd order \(n\ge 5\). There are exactly three positive-degree cores of extremizers, described below. For the optional additional connected restriction the sharp answer is \(n+1\). These are facets of one result, not separate campaign tallies.

**Primary source:** Adrián Pastine and Kevin Pereyra, [Inequalities Involving Core, Corona, and Critical Sets in General Graphs, arXiv:2603.10316v1](https://arxiv.org/html/2603.10316v1#S4), Problem 4.6 with Theorem 3.15. This is a problem about all three successive comparisons in
\[
|\operatorname{nucleus}(G)|+|\operatorname{diadem}(G)|\le 2\alpha(G)
\le |\operatorname{corona}(G)|+|\operatorname{core}(G)|
\le 2\alpha(G)+k.
\]
The definition immediately before Theorem 3.2 says that cycles are vertex-distinct when their vertex sets are different, **not** when they are vertex-disjoint. Thus \(k\) is the number of different vertex sets supporting an odd simple cycle. No connectedness or minimum-degree restriction is specified. The source's informal complete-graph example immediately after Theorem 3.15 gives an incorrect displayed value of \(\alpha(K_n)\); our calculations use \(\alpha(K_n)=1\) and do not rely on that example.

The core and corona are respectively intersection and union of maximum independent sets. For independent \(I\), its difference is \(|I|-|N(I)|\), where \(N(I)\) is its open neighborhood; \(I\) is critical when this difference is maximal among independent sets. The diadem is the union of all critical independent sets, and the nucleus is the intersection of those critical independent sets of maximum cardinality.

## Lower bound and attainment

Write \(\delta(G)=|\operatorname{corona}(G)|+|\operatorname{core}(G)|-2\alpha(G)\). Strictness of the two right comparisons requires \(0<\delta(G)<k\); in particular \(k\ge2\). Suppose that \(G\) has at most five edges. A 5-cycle would use every edge, permitting no other odd cycle. Therefore two odd cycle vertex sets would have to be triangles. Distinct triangles share at most one edge, so with at most five edges they must share exactly one and use all five. This is the diamond \(K_4-e\) plus possibly isolated vertices. The two degree-two tips of the diamond form its unique maximum independent set; with all isolated vertices adjoined, the maximum independent set remains unique. Hence the core and corona coincide with this set and \(\delta(G)=0\), a contradiction.

For the upper bound let \(G=K_4\sqcup tK_1\) with \(t=n-4\). On \(K_4\), the empty set is the only critical independent set, since a singleton has difference \(1-3=-2\). In \(G\) the unique critical independent set is thus the set of all \(t\) isolated vertices. The core is that same set, the corona is the whole vertex set, and \(\alpha(G)=t+1\). The four triples of the clique give \(k=4\). The four quantities in the chain are
\[
2t,\qquad 2t+2,\qquad 2t+4,\qquad 2t+6,
\]
all strictly increasing. This proves the sharp minimum six for all \(n\ge4\), not just the requested odd orders. Orders at most three have \(k\le1\).

## Classification of the six-edge minimizers

Isolated vertices can be ignored: each is included in all maximum independent sets and in all critical sets, so adding \(t\) isolates increases every term of the chain by \(2t\) and fixes \(k\).

If a 5-cycle occurs, it uses all but one edge. A second odd cycle must use that extra edge and thus requires it to be a chord of the 5-cycle. All 5-cycle chords are equivalent; this graph is the house. It has \(\alpha=2\), \(k=2\), empty core and all five vertices in its corona. Indeed its maximum independent sets, labeling the cyclic vertices \(0,1,2,3,4\) and taking chord \(02\), are \(03,13,14,24\). There is no nonempty critical independent set: singletons have at least two neighbors, and each independent pair is maximum, hence dominates all three vertices outside it. The sequence of four values is \((0,4,5,6)\).

Otherwise any odd cycles are triangles, so choose two distinct triangles. If they share no edge, they exhaust the six edges. When they share one vertex, the graph is the bowtie, with \(\alpha=2\), empty core, and corona equal to the four noncentral vertices, giving \(\delta=0\). When they are vertex-disjoint, the graph is \(2K_3\), with \(\alpha=2\), empty core, corona of size six and \(k=2=\delta\); the last inequality is not strict.

If the triangles share an edge, they form a diamond with branch vertices \(a,b\) (degree three in the diamond) and tips \(c,d\) (degree two). The sixth edge either joins \(c,d\), yielding the \(K_4\) already proved; forms a separate \(K_2\), leaving \(\delta=0\) (the diamond and \(K_2\) each have zero excess, and maximum sets of a disjoint union are products); or is a pendant edge to the diamond. A pendant edge at \(a\) or \(b\) leaves the graph with a unique maximum independent set, consisting of both tips and the new leaf, so \(\delta=0\). A pendant edge at \(c\), with leaf \(x\), is the final extremizer. Its maximum independent sets are \(cd,xa,xb,xd\), so \(\alpha=2\), the core is empty and the corona has size five. The only critical independent sets are \(\varnothing\) and \(\{x\}\): the leaf singleton has difference zero, all other singletons have negative difference, and all independent pairs are maximum and hence have difference \(2-3=-1\). So the nucleus and diadem are both \(\{x\}\). The fifth vertex is pendant and only the original two triangles are odd cycles. The four values are \((2,4,5,6)\). These possibilities exhaust all six-edge graphs with \(k\ge2\).

## Optional connected variant

A connected graph with \(m\le n\) is a tree or unicyclic (take a spanning tree and at most one additional edge), so \(k\le1\). Thus a connected example requires \(m\ge n+1\). For odd \(n=5+2s\), take the house and attach \(s\) two-edge paths \(u-a_i-b_i\) all at the same house vertex \(u\), with the \(a_i,b_i\) new. The graph has \(6+2s=n+1\) edges, and \(k=2\) is unaffected. Every maximum independent set chooses a maximum independent set of the house and exactly one of each \(a_i,b_i\); for every house maximum set one may take all \(b_i\). Because there exists a maximum set of the house omitting \(u\), each \(a_i\) can also be chosen in some maximum independent set. Thus the core is empty, corona is all \(n\) vertices, and \(\alpha=s+2\).

For critical sets \(I\), write \(I_0\) for the house part. In each pair \(\{a_i,b_i\}\), the selected count is at most the count of neighbors of \(I\) in that pair, since selecting either vertex makes the other its neighbor. In the house, the number of neighbors of \(I\) is at least \(|N_{\rm house}(I_0)|\). If \(I_0\ne\varnothing\), the negative difference on the house alone then forces negative total difference. If \(I_0=\varnothing\) but \(I\) includes some \(a_i\), its house neighbor \(u\) again forces negative difference. Every subset of \(\{b_i\}\) has difference zero. The unique largest critical independent set and the diadem both equal \(\{b_i\}\), yielding the strict chain \(2s<2s+4<2s+5<2s+6\).

## Priority screen

On 2026-11-28 the [arXiv item](https://arxiv.org/abs/2603.10316) surfaced only v1, and [Pereyra’s author publication list](https://sites.google.com/view/kevinpereyra/publications) lists the paper as an arXiv submission. Searches of the exact title, arXiv number plus “Problem 4.6,” distinctive question wording, and the invariant names with “strict inequalities” and “six edges” produced the original, author and ordinary publication mirrors, but no earlier result stating this minimum or classification. Site-restricted searches for MathDB, Diderot, Halmos, TruReTuring and Crab Research did not identify an exact posting. This is a negative public search, not a proof of historical novelty. Related results on graphs with excess one or with upper equality alone are not answers to the simultaneous three-strictness sparsity question.
