# A planar minimum-degree-three edge cover need not have mean degree-sum at most 14

**Complete negative answer to the explicitly posed threshold 14.** The sharp follow-up remains open here, with the rigorous improved interval \([15,42-\sqrt{708}]\). Primary questions are [Hao S, MSE3321475](https://math.stackexchange.com/questions/3321475/can-the-vertices-of-a-planar-graph-of-min-degree-3-be-covered-with-edges-of-aver) and its same-author duplicate [MO338378](https://mathoverflow.net/questions/338378/can-the-vertices-of-a-planar-graph-of-min-degree-3-be-covered-with-edges-of-aver). The edge cover is a set of edges, with no repeated edges; the degree-sum is measured in the original graph, not in its covering subgraph.

## Elementary witnesses with exact optimum approaching 15

Begin with the standard icosahedral sphere triangulation. For integer \(k\ge3\), subdivide each triangular face uniformly into \(k^2\) small triangles by the usual parallel triangular lattice segments of spacing \(1/k\), identifying the subdivisions on common sides. Combinatorially this is the triangulation given by the points with integral barycentric coordinates adding to \(k\) in each original triangle, with neighboring lattice points joined. There are \(F=20k^2\) small faces. The twelve original vertices have degree five, since each incident original triangle contributes its corner wedge. Every other vertex has degree six: strictly inside one original triangle this is the triangular lattice degree, and in the interior of an old side the two half-lattice neighborhoods join to give six neighbors. All \(F\) triangle faces have distinct triples of corners and the graph is simple.

Now *stellate every small triangle*: add a new vertex inside it, connect it to its three corners, and retain the original edges. The resulting graph \(G_k\) is finite simple planar of minimum degree three. Its \(F\) new vertices are independent of degree three. The old vertices have their degrees doubled, to ten or twelve, because the sphere triangulation has exactly one incident face per degree contribution at each vertex. Each edge joining a new face vertex to an original icosahedron corner costs \(3+10=13\); exactly \(12\cdot 5=60\) such edges exist. Every other edge has weight at least \(15\): new to a degree-twelve vertex costs exactly 15, and retained edges between pre-stellation vertices cost at least 20.

Any edge cover \(M\) has \(|M|\ge F\), since no edge covers two distinct new vertices. At most 60 of its edges cost less than 15, with deficit two each. Consequently
\[
\frac{\sum_{e\in M} w(e)}{|M|}\ge 15-\frac{120}{|M|}
\ge15-\frac{120}{20k^2}=15-\frac6{k^2}.
\]
Already \(k=3\) gives \(43/3>14\) for *every* edge cover. As \(k\to\infty\) this gives the real universal lower bound 15.

In fact the displayed lower bound is attained for this family. Each small face touching an original corner touches only one, as \(k\ge3\), and set its chosen edge to that corner. We must choose the edges at the remaining faces so that every other pre-stellation vertex is hit. Such a vertex has at most one original corner neighbor: in a refined old face, only the first step along an old side is adjacent to its original endpoint, and \(k\ge3\) makes these first steps all distinct for the endpoints of the old side. It therefore loses at most two of its six incident faces to the corner-touching choices (these are the two incident faces along its edge to that corner). It still has at least four remaining faces. Each remaining face is incident to at most three such vertices. Hence any set of these vertices has at least \(4/3\) times as many available neighboring faces, and Hall's theorem assigns a distinct face to each vertex. Choose that face's edge to its assigned vertex; choose one arbitrary incident edge for remaining faces. This is an edge cover of exactly \(F\) edges, with 60 of weight 13 and all others of weight 15, proving its claimed exact optimum.

## Universal upper bound 16

For \(G\) any finite simple planar graph of minimum degree at least three and \(S\subseteq V(G)\), let \(I\) be the isolated vertices of \(G-S\). Each vertex of \(I\) has at least three distinct neighbors in \(S\). The graph consisting of the edges between \(I\) and \(S\) is bipartite planar, so
\[
3|I|\le |E(I,S)|\le 2(|I|+|S|),\quad\text{and hence}\quad |I|\le 2|S|.
\]
The weakened bipartite planar bound written here works even for empty/small sets. By the classical \(P_2,P_3\) star-factor theorem of Akiyama–Avis–Era, or its generalization in [Amahashi–Kano, *On factors with given components*, Discrete Mathematics 42 (1982), 1–6](https://doi.org/10.1016/0012-365X(82)90048-6), this is sufficient for a spanning subgraph with every component either a single edge or a three-vertex path. See also Theorem 2 in [*Fractional Factors, Component Factors and Isolated Toughness*](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p33/pdf/) for the precise quoted criterion.

Let \(n=|V(G)|\), and let \(C\) be the set of the three-vertex path centers, with \(c=|C|\). This factor has \((n+c)/2\) edges. Its total degree-sum weight is exactly \(\sum_{v\in V(G)}d_G(v)+\sum_{v\in C}d_G(v)\), because every vertex is covered once except the centers, which are covered twice. The cut \(C,V(G)\setminus C\) has at most \(2n\) edges by bipartite planarity. Also \(2e_G(C)\le6c\). Thus
\[
\sum_{v\in C}d_G(v)\le 2n+6c,\qquad \sum_vd_G(v)\le 6n.
\]
This factor's mean weight is at most
\[
\frac{16n+12c}{n+c}\le16.
\]
Thus there is a universal finite bound. This does not yet decide whether 15 suffices.

### Alternate threshold sum, useful possible route to 15

Let \(m(v)=\min_{u\sim v}d_G(u)\), \(H_t=\{v:d_G(v)\ge t\}\), \(S_t=\{v:m(v)\ge t\}\), and \(X_t=H_t\cap S_t\). A vertex of \(S_t\setminus H_t\) has all of its at least three distinct neighbors in \(H_t\setminus X_t\), because a vertex of \(X_t\) has no neighbor outside \(H_t\). Bipartite planarity then gives \(|S_t|\le2|H_t|-|X_t|\le2|H_t|\). Summing layers \(t\ge4\) yields \(\sum_v m(v)\le2\sum_v d_G(v)-3n\) and hence
\[
\sum_v \min_{e\ni v} w(e)=\sum_v(d_G(v)+m(v))\le15n .
\]
This last estimate is asymptotically sharp on the above examples, but does **not** directly prove a mean-15 edge cover: the closest-edge choice counts some edges twice, and deleting an edge's second count can increase the average when its weight is below 15. For reference this argument alone gives a universal 24: \(D\le n/2\) double-picked edges have total weight at least \(6D\) for the second picks, giving mean \((15n-6D)/(n-D)\le24\). The star-factor argument above is stronger.

## Priority and exact scope

Live official APIs independently show (i) MSE3321475 zero answers and only a link to the MO duplicate, and (ii) MO338378 zero answers, five comments with no threshold-14 counterexample. M. Winter's [prior triakis-icosahedron construction](https://math.stackexchange.com/a/3307618/415941) already performs the same stellation on the *unrefined* icosahedron and obtains every edge of weight at least 13; the explicit refinement increases the edge-cover average beyond 14 and tends to 15. Noam's icosahedron observation gives the different floor 10; the suggested wheel does not give the desired minimum-degree and weight conclusion. Focused exact-title, threshold, and literature searches found no published exact 14 counterexample or universal sharp constant. Credit the prior same stellation at \(k=1\); do not claim a new operation. The valid new answer is the one separate threshold-14 question; the follow-up asking the least bound remains partial; a narrower rigorous interval is proved below.
