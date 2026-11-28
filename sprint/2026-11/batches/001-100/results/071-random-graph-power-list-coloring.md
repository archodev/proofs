# Clique, ordinary, and list chromatic numbers coincide for sparse random graph powers

**Primary source:** [original statement](https://doi.org/10.1184/R1/30776093).

**Scope:** Thesis §4.3: for each fixed c>0 and r≥2, the three invariants of G(n,c/n)^r agree with high probability. This strengthens the posed fixed r≥3 list/ordinary ratio.

**Complete affirmative proof; stronger exact equality w.h.p.** For each fixed c>0 and each fixed integer r≥2, if G=G(n,c/n), then
`χ_list(G^r)=χ(G^r)=ω(G^r)`
with probability tending to one. Consequently the ratio in the asked r≥3 range converges to one in probability.

Original context: [Aditya Raut, Topics in Random Graph Theory (2025), §4.3 Conclusions](https://doi.org/10.1184/R1/30776093); [direct thesis PDF](https://ndownloader.figshare.com/files/60518081) did not load in the search client. The related [Frieze–Kang–Raut–Sweering–Verbeek, Coloring powers of random graphs, arXiv:2604.14006v1](https://arxiv.org/html/2604.14006v1) gives ordinary chromatic bounds in Theorem 3, and cites [Frieze–Raut, arXiv:2312.03563](https://arxiv.org/abs/2312.03563) for asymptotic square choosability. Priority screen of the stronger conclusion continues below; do not infer novelty solely from those references.

## 1. Random structural lemma

Fix any constant integer L≥1. For any degree threshold t=t(n)→∞, with high probability there is no connected (not necessarily induced) subgraph containing a cycle, on s≤Lm vertices with m≥1 distinguished vertices whose degrees in the whole G are each at least t. Here m≤s and both s,m may range up to n.

Any such subgraph contains a spanning unicyclic subgraph on the same s vertices (take a spanning tree and one edge outside it). For each s≥3, on a fixed s-set there are at most s^s candidate unicyclic graphs, by Cayley's s^(s−2) spanning trees and at most s² choices for the additional edge. Also choose the distinguished set in at most 2^s ways. The probability a fixed chosen unicyclic graph appears is (c/n)^s. Conditional on those s edges appearing, all other Bernoulli edges remain independent. The required total incidence with the distinguished vertices is ≥mt, of which the s scaffold edges account for at most 2s. Each extra edge counts at most twice, so at least mt/2−s≥mt/4 extra edges incident to one or more distinguished vertices are needed, for large n when t≥4L. There are at most mn such unexposed edge positions. The binomial union bound, with ℓ=ceil(mt/4), gives a conditional probability at most
`binom(mn,ℓ)(c/n)^ℓ ≤ (4ec/t)^(mt/4)`
for all sufficiently large n. If fewer than ℓ positions exist, the event has probability zero.

The unconditional summand is at most `(2ec)^s (4ec/t)^(mt/4)`, as binom(n,s)≤(en/s)^s. With D=max(1,2ec), summing s≤Lm for each m contributes at most `Lm [D^L(4ec/t)^(t/4)]^m`. The ratio in brackets tends to zero, and the sum over m≥1 is o(1). This proves the uniform lemma.

## 2. Deterministic forest halos

Mark every vertex of degree at least t and cluster the marked vertices by the connected components of the subgraph G^(4r) induced on the marked vertices. For a cluster C_i define U_i as every vertex at G-distance at most r from C_i, and W_i at distance at most 2r.

I claim every induced G[W_i] is a tree on the high-probability event of the lemma with L=8r+1. Let m=|C_i|. Join the m marks using a spanning tree of the cluster adjacency graph and replace its m−1 edges by shortest paths in G of length ≤4r. All vertices on each of these paths lie within 2r of one of its marked endpoints, thus within W_i. Their union is connected with at most 1+4r(m−1) vertices; take a spanning tree J on that union, still containing all m marks. Every vertex of W_i has a path of length ≤2r to some mark with all path vertices in W_i. Thus a breadth-first forest rooted on V(J) has paths of length ≤2r to J; adjoining J gives a spanning tree of G[W_i]. If an edge of G[W_i] lies outside that tree, take J, this edge and both its endpoint-to-J forest paths. The result is connected, contains all m marks and a cycle, and has at most 1+4r(m−1)+4r≤(8r+1)m vertices. This contradicts the structural lemma; hence G[W_i] is acyclic and, by construction, connected.

Distinct clusters have no G^r edge between U_i and U_j: such an edge would create a G walk of length ≤3r between some two marks, joining their clusters. In particular the U_i are disjoint. Moreover `G^r[U_i]=(G[W_i]^r)[U_i]`: for u∈U_i, any path of length ≤r starting at u stays within 2r of a mark in C_i, and distances via the induced subgraph cannot be shorter than ambient distances.

## 3. List coloring and the clique lower bound

For a rooted tree T, list the vertices in nonincreasing depth. This is a perfect elimination order for T^r (and restricts to one on every induced subgraph). To see this, let v have depth d and let x,y be two later neighbors. For x, let p be the number of edges from v up to lca(v,x), and q the number of edges down to x; q≤p by the depth comparison, and p+q≤r. Use p′,q′ for y, and suppose p≥p′. The two lowest common ancestors are on the same ancestor path of v, so d_T(x,y)≤q+(p−p′)+q′≤q+p≤r. Later neighbors form a clique. Greedy coloring in reverse order therefore uses at most the clique number even with adversarial lists. This proves each G^r[U_i] is list-colorable from any lists of length ω(G^r); different U_i can be colored independently.

Now choose t=ceil((log n)^(1/(2r))). A vertex outside the union of the U_i sees no marks within distance r, so its total G^r-degree is at most `sum_{j=1}^r t^j≤2t^r=O(sqrt(log n))`, by path counting. On the other hand `ω(G^r)≥Δ(G)+1` for r≥2, as the closed neighborhood of a maximum-degree vertex is a clique. For completeness, split [n] into nearly equal halves X and Y; the numbers of edges from x to Y for x∈X are independent Bin(|Y|,c/n) random variables. For `h=floor(log n/(2 log log n))`, each has probability at least `exp(−(1/2+o(1))log n)` of being at least h: take the mass at h, use binom(|Y|,h)≥(|Y|/h)^h and (1−c/n)^|Y|≥exp(−2c). Independence shows Δ(G)≥h w.h.p. Thus ω(G^r)>2t^r w.h.p. Extend the coloring of the U_i greedily in any order to their complement. This gives χ_list≤ω, while ω≤χ≤χ_list always, proving the theorem.

## Scope notes

The high-probability equality is an exact finite-n event, not equality merely to first order. The proof does not assume subcriticality or that the giant component is a tree. Halos may contain many vertices; only a cycle's connected witness with a linear number of vertices per marked center is counted. All edges used by the conditional probability argument are explicitly disjoint from the scaffold's exposed edges.

## Exact-scope and priority check (2026-11-28)

The [Q271 catalog restatement](https://github.com/10m-u/open-problems-catalog/blob/main/problems/mathematics/combinatorics-graph-theory-part-1.md#q271) explicitly records the fixed-c, fixed-integer-r≥3 ratio in probability, referring to §4.3, printed p. 28; it lists it open. The thesis PDF endpoints were inaccessible to the web search fetch; the institutional record and this source-linked transcription independently establish the context and scope. The April 2026 follow-on arXiv record displays only v1, and the source's Theorem 3 and concluding remarks do not show the proved list equality. Searches by title, author, arXiv ID and DOI plus targeted searches on the actual Diderot domain (projectdiderot.com) for authors, topic, and source IDs found no indexed matching settlement. A direct Diderot browse page check showed no matching title or abstract in the returned listing; batch PDF supplements were not exhaustively searched. No exact prior found in this focused pass; no unconditional novelty assertion.
