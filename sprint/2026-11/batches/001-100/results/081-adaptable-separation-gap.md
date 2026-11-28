# An unbounded additive gap between adaptable and separation choosability

**Primary source:** [original statement](https://arxiv.org/html/2509.13913v1#S2.SS0.SSS2).

**Scope:** Problem 2.7: unbounded additive adaptable–separation gap even for finite connected simple graphs.

**Status: full affirmative solution, for finite connected simple graphs, by an exact join construction.** This addresses [Casselgren–Eriksson, arXiv:2509.13913v1, Problem 2.7](https://arxiv.org/html/2509.13913v1#S2.SS0.SSS2), not their Problems 2.11 or 4.4. Problem 2.7 asks whether for each nonnegative integer \(h\) there is \(G\) with \(\operatorname{ch}_{ad}(G)-\operatorname{ch}_{sep}(G)\ge h\). Adapted list coloring forbids the sole monochromatic value on each edge given by its arbitrary edge label. Separation choosability concerns proper list colorings for lists with \(\lvert L(u)\cap L(v)\rvert\le 1\) on every edge.

## Join theorem

Let \(H\) be a nonempty finite simple graph with \(a=\operatorname{ch}_{ad}(H)\ge 2\). Set \(h=a-1\). For any \(t\ge\max(1,2\Delta(H))\), set \(k=t+h\). Let \(G\) consist of an independent set \(A=\{a_1,\ldots,a_t\}\) joined to every vertex of \(k^t\) vertex-disjoint copies of \(H\), with no edges between distinct copies. Then
\[
\operatorname{ch}_{ad}(G)=t+a,\qquad
\operatorname{ch}_{sep}(G)=t+1,\qquad
\operatorname{ch}_{ad}(G)-\operatorname{ch}_{sep}(G)=a-1 .
\]

**Adaptable lower bound.** Choose an uncolorable adapted \(h\)-list instance on \(H\), which exists by the definition of \(a\) (lists can be truncated to exact size \(h\)). Give the \(t\) vertices of \(A\) pairwise disjoint \(k\)-element palettes \(P_1,\ldots,P_t\), disjoint also from all colors of the chosen \(H\)-instance. Index the copies of \(H\) by tuples \(\boldsymbol c=(c_1,\ldots,c_t)\in P_1\times\cdots\times P_t\). In copy \(\boldsymbol c\), retain the original edge labels and append the \(t\) distinct colors \(c_1,\ldots,c_t\) to the original list on every vertex, giving list size \(h+t=k\). Label every edge from \(a_i\) to this copy by \(c_i\). Any hypothetical adapted coloring uses some tuple \(\boldsymbol c\) on \(A\); in the copy indexed by precisely that tuple, none of the appended colors is usable, leaving the fixed uncolorable \(H\)-instance. Thus \(\operatorname{ch}_{ad}(G)\ge k+1=t+a\).

**Adaptable upper bound.** For arbitrary lists of size at least \(t+a\) and arbitrary edge labels, color \(A\) arbitrarily and remove every color used there from every list on each copy. At most \(t\) colors are removed, and each copy is adaptably \(a\)-choosable. There is no conflict on a cross edge since no color selected on \(A\) is used in any copy.

**Separation upper bound.** Given arbitrary separated \((t+1)\)-lists \(L\) on \(G\), first choose any permissible colors on \(A\). Let \(C\) be the set of those chosen colors, so \(|C|\le t\). For each vertex \(v\) in a copy of \(H\), put \(r(v)=|L(v)\cap C|\) and use the residual list \(L(v)\setminus C\). For the endpoints \(u,v\) of any edge in a copy, inclusion–exclusion and separation give
\[
r(u)+r(v)
=|(L(u)\cup L(v))\cap C|+|L(u)\cap L(v)\cap C|
\le t+1.
\]
Thus the vertices with \(r(v)>(t+1)/2\) form an independent set; color those first, since each residual list is nonempty. Every remaining vertex has at least
\[
t+1-\lfloor(t+1)/2\rfloor
=\lceil(t+1)/2\rceil\ge \Delta(H)+1
\]
residual colors. Greedy extension works in any order, since a vertex has at most \(\Delta(H)\) neighbors **inside the copy total**, including any already colored high-loss vertices, and all possible colors from \(A\) have already been removed. This completes a proper coloring in every copy.

**Separation lower bound.** The graph contains an *induced* \(K_{t,t^t}\): take \(A\) and one vertex from each of \(t^t\) distinct copies. For every \(s\ge1\), \(K_{s,s^s}\) is not separation \(s\)-choosable: assign \(s\) pairwise disjoint \(s\)-palettes to the small side and assign each possible \(s\)-tuple of chosen colors, represented as its size-\(s\) set, as a list on the large side. Each edge joins lists that share exactly one color, but every choice on the small side exhausts one entire opposite list. Apply this for \(s=t\). Extend these lists to remaining vertices by using fresh pairwise disjoint \(t\)-palettes; this preserves separation. So \(\operatorname{ch}_{sep}(G)\ge t+1\). Inducedness matters: no monotonicity under arbitrary subgraph inclusion is assumed.

## Taking arbitrary \(h\)

For each positive integer \(h\), take \(H=K_{h,h^h}\). The tuple obstruction just described is also an adapted \(h\)-list obstruction: label each edge by the unique color in its endpoint list intersection, so an adapted coloring would be proper for these lists. For the matching upper bound, \(H\) is ordinarily \((h+1)\)-choosable: color the small side arbitrarily, then remove its at most \(h\) colors from every remaining list. Hence \(a=h+1\). With \(t=2h^h\) the displayed theorem gives gap exactly \(h\). The constructed \(G\) is simple and connected. For \(h=0\) a single vertex suffices. This is a proof by explicit finite construction, not an asymptotic or exhaustive computation.

## Prior-art check and attribution

The primary [2025 preprint, Problem 2.7](https://arxiv.org/html/2509.13913v1#S2.SS0.SSS2) gives gap-one examples and asks the unboundedness question; its Proposition 3.1 supplies the standard complete-bipartite tuple obstruction, reproduced above for self-containment. [Kostochka–Zhu, Adapted list coloring of graphs and hypergraphs](https://www.math.nsysu.edu.tw/~zhu/papers/adaptedcoloring/69838.pdf), Theorem 1.5, uses different recursive color-blocking operations for adaptable coloring and degeneracy, not this comparison. [Dvořák et al., Single-conflict colouring](https://doi.org/10.1002/jgt.22646) gives large gaps between *single-conflict* and the other parameters, not between adaptable and separation choosability. The [Füredi–Kostochka–Kumbhat balanced multipartite asymptotics](https://arxiv.org/abs/1109.2969) are also different and do not decide this additive comparison. Exact indexed searches by question number, author names, title, both parameter names with “unbounded gap”, and Diderot/site searches found no exact prior solution; that limited check is not a novelty guarantee. No posting or repository changes.

The authors' [January 2026 follow-up](https://arxiv.org/abs/2601.06990) addresses hypergraph conflict coloring and palette sparsification, rather than this graph gap. Indexed MathDB and EvidencePress exact-topic queries likewise found no prior answer.

## Related Problem 2.11: corollary, not a separate construction count

The same join also yields \(\operatorname{ch}_{sep}<\operatorname{ch}_{ad}<\chi_{\nleftrightarrow}\), the separate [Problem 2.11](https://arxiv.org/html/2509.13913v1#S2.SS0.SSS5). Fix \(h\ge1\) and choose \(t\) arbitrarily large in the join theorem. Put \(D=2^{t-1}\) and append \(B=K_{D,D}\) as a disjoint component. Every ordinary \((t+1)\)-list assignment on \(B\) is colorable: split all colors independently between its two sides, with equal probability; the probability that any vertex has no color assigned to its own side is at most \(2D\,2^{-(t+1)}=1/2\). Thus adjoining \(B\) does not increase the separation or adaptive invariants, each of which is the componentwise maximum. Meanwhile set \(m=t+h+1\). If each edge of \(B\) is assigned an independent uniformly distributed forbidden pair from \([m]^2\), the expected number of conflict-free colorings is
\[
m^{2D}(1-m^{-2})^{D^2}\le\exp\left(2D\log m-D^2/m^2\right)<1
\]
for sufficiently large \(t\), so \(\chi_{\nleftrightarrow}(B)>m\). This standard first-moment argument also appears in the related Dvořák et al. work cited above. Therefore the disjoint union has both strict inequalities. If connectedness is desired, fix \(h\ge2\), take \(m=t+h+2\) in the estimate, and add one bridge between the two components. Each list parameter increases by at most one: color one component first and delete its bridge endpoint's color from the list of the other bridge endpoint, then color the other component. Their previous lower bounds persist because the components are induced subgraphs. Thus the two strict inequalities continue to hold.
