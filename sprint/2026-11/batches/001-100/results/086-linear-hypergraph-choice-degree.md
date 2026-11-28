# Large average degree does not force large separation choosability in linear hypergraphs

**Primary source:** [original statement](https://arxiv.org/html/2601.06990v1#S2).

**Scope:** Problem 2.11: separation can remain bounded as average degree diverges in fixed uniformity r≥4, disproof of universal statement; adapted choice grows at least Ω_r(log d) for all fixed r≥2. Separation for r=3 is not settled.

**The stated universal question has a negative answer.** For every fixed \(r\ge4\), there are finite linear \(r\)-uniform hypergraphs whose average degree tends to infinity but with bounded \(\operatorname{ch}_{\rm sep}\) (at most 14 for \(r\ge5\), and at most 400 for \(r=4\)). In contrast, the adaptable clause really is true for every fixed \(r\ge2\): \(\operatorname{ch}_{\rm ad}(H)=\Omega_r(\log d)\) on linear \(r\)-uniform hypergraphs of average degree \(d\). The conclusions below do not settle the separated clause when \(r=3\).

Exact target: [Casselgren–Eriksson, arXiv:2601.06990v1, Problem 2.11, §2](https://arxiv.org/html/2601.06990v1#S2). “Increasing” is read in its mathematically substantive intended sense of tending to infinity. Linear means every pair of vertices lies in at most one common edge. A separated list assignment has intersection size at most one for any two distinct vertices that lie on an edge together (not merely for the intersection over a whole edge). Adapted coloring avoids each edge's one specifically prescribed monochromatic color. The result below contrasts these two invariants, not the ordinary list-choice theorem or Problem 2.10.

## I. Separation can stay at most 14 for every fixed r≥5

### A combinatorial sufficient condition

Let \(H\) be an \(r\)-uniform hypergraph on \(n\) vertices, and write \(e_H(X)\) for the number of edges wholly contained in \(X\). Its shadow graph has an edge between any pair lying together on a hyperedge. Suppose
\[
e_H(X)\le(4/5)|X|\quad\text{whenever }|X|\le s:=\lfloor n^{.96}\rfloor,
\qquad
\alpha(\text{shadow})\le L:=\lceil n^{.91}\rceil .
\tag{1}
\]
For sufficiently large \(n\), such an \(H\) is separation 14-choosable.

Two details underlie the coloring. First, given any separated list assignment on a subset of vertices, an *eligible* edge whose vertices' lists have a common color has exactly one such color. It is enough to assign each eligible edge to one incident vertex and forbid its edge color there, so long as a color survives at every vertex. If for every set \(X\) of the current vertices the eligible edges inside \(X\) number at most \(a|X|\), then there is an assignment of eligible edges to incident vertices with at most \(a\) per vertex, for integer \(a\ge0\). This is Hall's theorem for a bipartite incidence graph with \(a\) identical slots per vertex: for an edge subfamily with union \(X\), its size is at most the number of eligible edges inside \(X\). In particular, on a vertex subset of size at most \(s\), (1) with \(a=1\) gives a coloring from separated lists of length 2.

Second, any two distinct colors' supports (the vertices whose lists contain the respective color) intersect in an independent set of the *original* shadow graph, of size at most \(L\). Indeed, a shadow edge in such an intersection would give a pair of original lists sharing the two colors. This remains true for list restrictions and vertex subsets; no possibly nonmonotone inference about separation under removal of edges is used.

Start from arbitrary separated lists of length 14 on all \(n\) vertices, shrinking longer lists if needed. On current vertex set \(U\) with lists of common length \(k=14,10,\) or \(6\), call a color light if its support within \(U\) has size at most \(s\), and heavy otherwise. Split \(U\) into vertices with at least five light colors and the rest \(U'\). On the first part restrict each list to five light colors. For any subset \(X\) of this part, a light color's restricted support \(X_c\) lies within a set of size \(s\). Therefore the eligible edges inside \(X\) number at most
\[
\sum_c e_H(X_c)\ \le\ (4/5)\sum_c|X_c|\ =\ 4|X|.
\]
Use the incidence-Hall argument with four slots, then color from a surviving light color at each vertex. All these colors are light for the current step. Every vertex of \(U'\) has at least \(k-4\ge2\) heavy colors; restrict to exactly \(k-4\) of those and recurse only there. Current-heavy colors are disjoint from current-light colors, so every edge straddling the split is automatically nonmonochromatic.

To bound the remainder, there are at most \(k|U|/s\) heavy colors by the total incidences. Each vertex of \(U'\) belongs to at least two heavy supports, so
\[
|U'|\le L\binom{\#\{\text{heavy colors}\}}{2}
\le \frac{14^2L}{2s^2}|U|^2.
\]
For all sufficiently large \(n\) the coefficient is at most \(n^{-1.009}\). Starting at \(n\), the remainders after three successive splits have sizes at most \(n^{.991},n^{.973},n^{.937}\), respectively. The last is below \(s\), has lists of length 2, and is colorable by the base argument. Combining the parts gives a proper original coloring.

### Existence of high-density linear examples satisfying (1)

Fix \(r\ge5\), and generate the binomial random \(r\)-uniform hypergraph \(J\) on \([n]\) with edge probability \(p=n^{-(r-1)+.1}\). The following hold simultaneously with probability tending to one:

* \(e(J)=\Theta_r(n^{1.1})\), by the expectation and a binomial Chernoff bound.
* At most \(n^{.25}\) edges of \(J\) belong to a pair of distinct edges meeting in at least two vertices. The expected number of such unordered pairs is at most \(O_r(n^{2r-2}p^2)=O_r(n^{.2})\); count at most twice that many implicated edges and apply Markov's inequality.
* Every \(L\)-set \(W\) has at least \(c_r n^{.92}\) edges meeting it in exactly two vertices, for a positive constant \(c_r\). The relevant binomial variable has mean \(\binom{L}{2}\binom{n-L}{r-2}p=\Theta_r(n^{.92})\). A lower tail Chernoff bound gives failure \(\exp[-\Omega_r(n^{.92})]\) per set, and the number of candidate sets is at most \(\exp[O(n^{.91}\log n)]\).
* Every \(|X|\le s\) satisfies \(e_J(X)\le(4/5)|X|\). For \(a=4/5\), fixed \(u\ge1\), and \(m=\lfloor au\rfloor+1\), the failure probability at cardinality \(u\) is at most
\[
\binom nu\binom{\binom ur}{m}p^m
\le \left[(en/u)(C_r u^{r-1}p)^a\right]^u.
\]
An impossible choice \(m>\binom ur\) contributes zero. Otherwise the binomial upper bound gives this inequality since \(m>au\), and \(C_r u^{r-1}p<1\) uniformly for \(u\le s\). The bracket increases with \(u\) and is at most a constant times
\[
n^{.1a-.04((r-1)a-1)}\le n^{-.008}.
\]
Summing over \(1\le u\le s\) is \(o(1)\).

Fix any realization with all four properties, and delete every edge implicated in a repeated pair, obtaining \(H\). This is linear. It retains average degree \(\Theta_r(n^{.1})\), and deletion preserves the small-set density bound. Every \(L\)-set still contains a shadow edge, because it had at least \(c_r n^{.92}\) hyperedges meeting it in exactly two vertices whereas only \(n^{.25}\) hyperedges were removed globally. Thus (1) holds and \(\operatorname{ch}_{\rm sep}(H)\le14\). This is a proof by the probabilistic method; a deterministic definition, if desired, is the lexicographically first \(r\)-uniform \(J\) satisfying the four explicit finite properties, with the stated deletions. The construction need not be polynomial-time.

## II. Adaptable choice does grow logarithmically at every fixed uniformity

The only non-elementary input is [Saxton–Thomason, *Hypergraph containers*, Theorem 3.4](https://arxiv.org/pdf/1204.6595), including its online conclusion for linear hypergraphs (which they call simple). In a fixed vertex order, if \(\delta(F,\tau)\le\zeta\), every independent set of \(F\) is contained in a container \(C_F(T)\) generated by an \(r\)-tuple \(T=(T_0,\dots,T_{r-1})\) with degree measures \(\mu_F(T_i)\le2\tau/\zeta\), and
\[
\mu_F(C_F(T))\le1-1/r!+4\zeta+2r\tau/\zeta .
\]
The online property states that \(C_F(T)\cap[w]\) is determined by \(T\cap[w]\) for every prefix \([w]\), and the theorem allows any fixed vertex order. Since all codegrees of orders \(2\) through \(r\) in a linear hypergraph are at most 1, its codegree function satisfies \(\delta(F,\tau)=O_r((d(F)\tau^{r-1})^{-1})\) for \(\tau\le1\), directly from their Definition 3.2.

Let \(H\) be linear of average degree \(d\) on \(n\) vertices and write \(\mu(v)=d_H(v)/(nd)\). Order vertices by nonincreasing \(\mu(v)\). Fix \(\gamma=1/(4r!)\), \(\zeta=1/(32r!)\), \(\tau=d^{-1/(3(r-1))}\), and set
\[
a=\frac1{12(r-1)},\quad k=\left\lfloor\frac{a\log d}{\log(4/\gamma)}\right\rfloor,
\qquad q=\left\lceil\frac{4k}{\gamma}\right\rceil
\]
for sufficiently large \(d\), so \(k\ge1\). Partition edges using \(q\) labels into subhypergraphs \(H_j\). The partition can be chosen with each normalized degree measure \(\mu_j\) within \(O(q^{3/2}/\sqrt d)\) of \(\mu\) uniformly on all subsets, and with \(d(H_j)=(1+o(1))d/q\). To see this, label all edges independently uniformly and let \(X_j=\sum_v|d_{H_j}(v)-d_H(v)/q|\). The binomial variance bound and Cauchy–Schwarz give \(\mathbb E X_j\le n\sqrt{d/q}\), so some partition has \(\sum_j X_j\le n\sqrt{qd}\). For each \(j\) this gives the asserted average degree; comparing normalization denominators gives \(\lvert\mu_j(S)-\mu(S)\rvert\le2qX_j/(nd)\) for every \(S\). This error is \(o(\tau)\).

Apply Theorem 3.4 to all \(H_j\) using the *same* vertex order as \(\mu\) and the displayed \(\tau,\zeta\): linearity and \(d(H_j)\asymp d/q\) make each codegree function \(o(1)\). In the common measure \(\mu\), for all large \(d\) the respective fingerprints satisfy \(\mu(T_{j,i})\le\lambda:= (2/\zeta+1)\tau\), and containers satisfy \(\mu(C_j)\le1-2\gamma\).

For clarity, the needed comparable-prefix step is the following elementary weighted observation (the argument of their Lemma 7.2). For any multiset \(S\) of vertices and \(z>0\), if \(W=\{w:|S\cap[w]|\ge zw\}\), then \(\mu(W)\le\mu(S)/z\). In each prefix \([v]\) with \(W\cap[v]\neq\emptyset\), its last member \(w\) satisfies \(z|W\cap[v]|\le zw\le |S\cap[w]|\le|S\cap[v]|\). Partial summation with the nonincreasing weights \(\mu(v)\) proves the observation. For any tuple of one container from each of the \(q\) color subhypergraphs, apply the observation first to the multiset union of its \(rq\) fingerprints (threshold \(rq\lambda/\gamma\)), then to the multiset union of its \(q\) containers (threshold \(q(1-\gamma)\)). The two bad-prefix sets have \(\mu\)-measures at most \(\gamma\) and \((1-2\gamma)/(1-\gamma)\) respectively. Every vertex has degree at most \(n\) by linearity, so \(\mu([w_0])\le\gamma^2/2\) for \(w_0=\lfloor\gamma^2d/2\rfloor\). The two bad sets and this initial segment together have measure strictly less than one. Hence there is \(w\ge w_0\) such that
\[
\sum_{j,i}|T_{j,i}\cap[w]|\le rq(\lambda/\gamma)w,\qquad
\sum_j |C_j\cap[w]|\le q(1-\gamma)w.
\]
The online property and the binomial entropy bound now imply that, for fixed \(w\), the number of possible tuples of container restrictions on such a prefix is at most \(\exp(O_r(q\tau\log(1/\tau)w))\): there are \(rq w\) fingerprint bits and at most fraction \(\lambda/\gamma=O_r(\tau)\) can be 1.

Finally choose independent uniformly random \(k\)-subsets of \([q]\) as lists on the original vertices. For any particular restricted tuple just counted, at least \(\gamma w/2\) vertices in the prefix are missing from at least \(\gamma q/2\) of its containers, by averaging the total missing incidences. For each such vertex the probability that its entire \(k\)-list consists of missing colors is at least \((\gamma/4)^k\), by sampling without replacement and \(q\ge4k/\gamma\). The probability the entire truncated tuple remains compatible is therefore at most \(\exp[-(\gamma/2)(\gamma/4)^k w]\). By choice of \(k\), \((\gamma/4)^k\ge d^{-a}\), while \(q\tau\log(1/\tau)=o(d^{-a})\). A union bound over all restricted tuples and all \(w\ge w_0\) gives an upper bound \(\sum_{w\ge w_0}\exp[-(\gamma/4)d^{-a}w]=o(1)\). Thus some list assignment is incompatible with every tuple of containers. An adapted coloring would produce an independent set of \(H_j\) in each color \(j\), hence a compatible tuple, a contradiction. Thus \(\operatorname{ch}_{\rm ad}(H)>k=\Omega_r(\log d)\).

## Scope/prior status

[Saxton–Thomason Theorem 2.1](https://arxiv.org/abs/1204.6595) supplies the ordinary list lower bound for linear hypergraphs; it does not itself imply adapted or separated choice growth. Its online machinery is used explicitly in Part II. [Esperet–Kang–Thomassé, *Separation Choosability and Dense Bipartite Induced Subgraphs*](https://doi.org/10.1017/S0963548319000026), proves the logarithmic separation lower bound for bipartite graphs and asks the unrestricted graph separation version (Conjecture 1.3), while their Corollary 2.4 gives logarithmic adapted growth for all graphs. [Molloy–Thron](https://www.cs.utoronto.ca/~molloy/webpapers/listadapt.pdf) is also graph-only. Part I addresses the source's exact pairwise separation; its construction exploits rather than removes the distinction from adaptable choice. The local density and shadow estimates leave no exponent gap with the simple homogeneous construction in \(r=3,4\); Part III supplies a different construction for \(r=4\), and no claim is made for the separated clause at \(r=3\). Exact indexed source/title/question, technique terms, and Diderot search found no exact prior answer. This is not a novelty guarantee. Nothing published or committed.

## III. Extension: separation also stays bounded for r=4

This section proves the same negative separation conclusion for \(r=4\), with bound \(400\). It uses a different, asymmetric random construction, rather than applying the homogeneous \(r\ge5\) estimates at an invalid exponent. The separated \(r=3\) case is still unresolved.

### Random construction and elementary properties

Take two disjoint vertex sets \(A,B\) with \(|A|=N\), \(|B|=M=\lceil N^{1.099}\rceil\). Select each triple \(T\subset A\) with probability \(p=N^{-1.9}\), independently, and independently give each selected triple a uniform label \(b(T)\in B\). It defines the 4-edge \(T\cup\{b(T)\}\). Write \(J\) for the selected triples on \(A\), and set \(L=\lceil N^{.91}\rceil\), \(s=\lfloor N^{.96}\rfloor\).

With probability \(1-o(1)\) there are \(\Theta(N^{1.1})\) selected triples; every \(L\)-subset of \(A\) meets \(\Omega(N^{.92})\) selected triples in exactly two vertices, as in Part I; and at most \(N^{.25}\) 4-edges are in pairs meeting in at least two vertices. For the last assertion, the expected number of offending pairs whose \(A\)-triples share two vertices is \(O(N^4p^2)=O(N^{.2})\). For those whose \(A\)-triples share one vertex and have the same \(B\)-label it is \(O(N^5p^2/M)=O(N^{.101})\). These exhaust the possibilities because there is only one edge for each selected triple. Markov's inequality bounds the implicated edges by \(N^{.25}\) with probability \(1-o(1)\).

Also, with probability \(1-o(1)\),
\[
e_J(U)\le N^{.022}|U|\quad( U\subset A,\ |U|\le s).
\tag{2}
\]
For every \(u\le s\) the expectation on a fixed \(u\)-set is at most \(p u^3/6\le N^{.02}u/6\). Upper-tail binomial counting for at least \(N^{.022}u\) edges gives probability at most \((C N^{-.002})^{N^{.022}u}\), unless impossible, in which case the probability is zero. Multiplication by at most \(N^u\) candidate subsets and summation gives \(o(1)\).

After deleting all offending 4-edges, the resulting 4-uniform \(H\) is linear, has average degree \(\Theta(N^{.001})\), and the shadow on \(A\) has independence number at most \(L\). The last property follows from the same surviving \(L\)-subset witnesses as in Part I.

### A uniform incidence-Hall bound for all light-list instances

For a sufficiently large realization satisfying an additional high-probability property proved below, the following holds. Consider any pair of subsets \(U\subseteq A\), \(V\subseteq B\); give vertices in \(U\) separated lists of length 5, with every color support in \(U\) of size at most \(s\), and give vertices in \(V\) separated lists of length 100 (all separation is relative to the original \(H\)). There is a coloring of the induced 4-hypergraph. It suffices, by the incidence version of Hall from Part I, that for every \(X\subset U,\ Y\subset V\) the eligible edges among them number at most \(4|X|+99|Y|\), so that each \(A\) vertex can forbid at most four labels and each \(B\) vertex at most 99.

If this failed, label each eligible selected edge by its unique eligible color. Let \(E\) count the chosen edges, \(y=|Y|\), and for each color \(c\) let \(v_c\) count the distinct \(A\)-vertices lying on chosen edges of color \(c\), and \(e_c\) those edges. We would have \(E>4|X|+99y\ge (4/5)\sum_c v_c+99y\), as \(\sum_c v_c\le5|X|\). Iteratively remove an entire color with \(e_c<(4/5)v_c\), or remove a \(B\)-vertex of current degree at most 99 along with its incident edges. In both cases
\[
E>(4/5)\sum_c v_c+99y
\tag{3}
\]
is preserved: the former removes fewer edges than its support contribution, and the latter removes at most 99 edges and cannot increase the support contribution. Discard empty colors. A nonempty terminal certificate remains, with every nonempty color satisfying \(e_c\ge(4/5)v_c\), each support of size \(v_c\le s\), and every remaining \(B\)-vertex incident with at least 100 edges, so all \(E\) edges have at most \(E/100\) distinct \(B\)-labels. Since each triple of \(A\) was selected at most once, these \(E\) edges use distinct triples on \(A\). By (2), \(E=\sum_c e_c\le N^{.022}\sum_c v_c\le5N^{1.022}\).

Here is a single first-moment bound against *all* such certificates in the raw random model, so also after the repeated-pair deletions. Enumerate the colors in any order, considering just their support sets and their distinct chosen triples; actual color names are irrelevant. Fix total \(E\le5N^{1.022}\), the sequence of positive \(e_c\) summing to \(E\), and the sequence of positive \(v_c\le (5/4)e_c\). There are at most \(\exp(O(E))\) possible pairs of sequences: choose a composition of \(E\), then at most \(\prod_c(1+(5/4)e_c)\le 4^E\) possibilities for the vertex counts. For each \(c\), write \(v_c=N^{1-z_c}\), so \(z_c\ge .04\). Counting its possible supports and triples, including the probability \(p^{e_c}\) of their occurrence, gives
\[
\binom N{v_c}\binom{\binom{v_c}{3}}{e_c}p^{e_c}
\le
\exp(O(v_c+e_c))\,N^{\,z_c v_c+(.1-2z_c)e_c}.
\tag{4}
\]
Here the triple bound uses \(e_c\ge(4/5)v_c\), hence \(\binom{v_c}3/e_c=O(v_c^2)\). We count only choices with all triples distinct across colors, so their occurrences and \(B\)-labels are independent as required. Setting \(j=\lfloor E/100\rfloor\), the chance all \(B\)-labels are contained within at most \(j\) labels is zero if \(j=0\), and otherwise at most
\[
\binom Mj(j/M)^E
\le\exp(E)(E/M)^{.99E}
\le\exp(E)N^{-.07524E}.
\]
The last inequality uses \(E/M\le N^{-.076}\) for large \(N\). Combining with (4), the exponent of \(N\) for each color is at most
\[
z_c v_c+(.02476-2z_c)e_c
\le(.02476-.75z_c)e_c
\le -.00524e_c .
\]
All exponential constants and composition counts are at most \(\exp(O(E))\), so the sum over all positive \(E\) under consideration is \(o(1)\). This proves that the bad certificate does not occur with probability \(1-o(1)\), simultaneously with the elementary properties. The bound applies to arbitrary separated lists through (3) rather than only to one random assignment.

### Coloring arbitrary separated 400-lists

Restrict the lists on \(A\) to 17 colors. As in Part I, there are at most \(17|U|/s\) heavy colors on a current set \(U\), and the set of vertices with at least two heavy colors has size at most \(17^2 L|U|^2/(2s^2)\le N^{-1.009}|U|^2\) for large \(N\). Apply three successive light-heavy splits of \(A\), keeping a light group from vertices with at least five light colors at each split, restricting their lists to five such colors. Remaining vertices have lists of heavy colors of lengths \(13,9,5\), respectively, after shrinking, and at each split have at least two heavy colors for the remainder bound. The last remainder has at most \(N^{.937}<s\) vertices and already has lists of length 5. This produces at most four \(A\)-groups with mutually disjoint used palettes, five-color lists throughout, and each support of every color inside its group of size at most \(s\).

Any \(B\)-vertex having a permissible color outside the union of these four palettes can use it freely. Every other \(B\)-vertex has at least 100 permissible colors in one of the four palettes, so assign it to one such group and restrict to exactly 100 of those colors. For each group together with the \(B\)-vertices assigned there apply the light-list Hall bound to color. Every 4-edge whose \(A\)-triple meets multiple groups is already nonmonochromatic. If its \(A\)-triple lies in one group, the edge is safe if its \(B\)-vertex uses a different palette, and otherwise is proper by that group's coloring. Thus every separated 400-list assignment is colorable. This proves the additional \(r=4\) counterexample with average degree tending to infinity.

## IV. Positive separated result when the shadow has bounded chromatic number

A further scoped consequence (including some \(r=3\) cases): for fixed \(r,R\), if a linear \(r\)-uniform \(H\) has a proper shadow coloring with at most \(R\) classes, then \(\operatorname{ch}_{\rm sep}(H)=\Omega_{r,R}(\log d)\). In particular this holds for linear strongly \(r\)-partite \(r\)-uniform hypergraphs. It does not imply the general \(r=3\) case, whose shadow can be complete.

Use [Füredi–Kostochka–Kumbhat, *Choosability with separation of complete multipartite graphs and hypergraphs*, Corollary 1](https://kostochk.web.illinois.edu/docs/2016/jgt14-fk.pdf). For every list length \(k\ge2\), it supplies \(R\) families \(\mathcal F_i\) of \(k\)-subsets of a common palette \([q]\), with \(q=O_{r,R}(k^{2R})\), \(|\mathcal F_i|\le O(q)(4/\gamma)^k\), and independence number less than \((\gamma/4)q\) for each family as a hypergraph (choose their parameter \(a=\gamma/4\); increase \(R\) to at least 2 if necessary). Lists from distinct families meet in at most one color. Give each vertex an independently random list from the family of its shadow color class, so these lists are always separated.

Apply the same online container and prefix argument of Part II, now using \(H\) itself for every palette color, with the same \(\tau,\gamma,\zeta,w_0\), and \(k=\lfloor c_{r,R}\log d\rfloor\) for a sufficiently small fixed constant. Any tuple of containers has a specified prefix on which at least \(\gamma w/2\) vertices are missing from at least \(\gamma q/2\) containers. For each such vertex its missing colors contain some member of its assigned family, by the strict independence number bound. Its random list is therefore entirely missing with probability at least \(1/\max_i|\mathcal F_i|\). The container restriction entropy remains \(O_r(q\tau\log(1/\tau)w)\); here \(q\) is polynomial in \(\log d\), whereas \(\max_i|\mathcal F_i|\le O(q)(4/\gamma)^k\). Taking \(c_{r,R}\) small enough, \(1/\max_i|\mathcal F_i|\ge d^{-1/(12(r-1))}\) for large \(d\); the identical prefix union bound from Part II then shows some separated lists have no proper coloring. No reduction from a general \(H\) to a subgraph with bounded shadow coloring is claimed.

### The graph baseline is already positive

Although the 2019 Esperet–Kang–Thomassé paper asks its unrestricted graph version as Conjecture 1.3, [Kwan–Sudakov–Tran, *Dense induced bipartite subgraphs in triangle-free graphs*, Theorem 1.2](https://arxiv.org/abs/1810.12144) subsequently establishes its stated sufficient alternative: for fixed clique bound there are induced bipartite subgraphs of minimum degree tending to infinity. To apply, restrict to a minimum degree \(\ge d/2\) induced core, then for any fixed requested separation threshold choose either a sufficiently large clique (whose separation choice grows) or the induced bipartite subgraph (use Esperet–Kang–Thomassé's Theorem 1.2). Failure lists on an induced subgraph extend using fresh private colors on all other vertices. Thus no novelty is claimed for \(r=2\) in either clause. The direct hypergraph question differs because its shadow clique need not retain any of its source hyperedges internally, and taking an arbitrary dense multipartite subhypergraph need not preserve separation on the original pairs.
