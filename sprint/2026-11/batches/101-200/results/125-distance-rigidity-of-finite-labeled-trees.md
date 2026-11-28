# Distance rigidity of finite labeled trees

**Primary source:** [Original problem](https://arxiv.org/html/2604.18400v1#S4).

**Verified scope:** Dovgoshey–Rovenska Conjecture 4.1/Problem 4.2, one bundle: exact finite labeled-tree distance-set rigidity and metric realization, not Gromov–Hausdorff.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Distance-set rigidity and classification of vertex-labeled tree GH-spaces

Full positive resolution for [Dovgoshey–Rovenska arXiv:2604.18400v1, Conjecture 4.1 and Problem 4.2](https://arxiv.org/html/2604.18400v1#S4). Both are covered by the same canonical form; conservatively one bundled resolution, not two. A stronger labeling criterion covers every finite connected graph. This is about equality in the Gomory–Hu bound for the number of distances, not Gromov–Hausdorff distance.

## Exact scope and conventions

A finite connected graph G has a nonnegative vertex labeling ℓ. Non-degenerate means every edge has at least one endpoint with positive label. For distinct u,v, d_ℓ(u,v) is the minimum, over paths u→v, of the largest label on the path; d_ℓ(u,u)=0. Finiteness implies the minimum attained and non-degeneracy makes d_ℓ a genuine ultrametric (source Theorem 3.3). The distance set D includes 0, and GH means |D|=|V|. Conjecture 4.1 asks whether equal distance sets of *tree-generated* finite GH-spaces imply isometry, and Problem 4.2 asks for all tree-generated finite GH-spaces up to isometry.

## Direct tree proof

For a finite tree T the path is unique, and its path bottleneck is the maximum of its edge weights w(uv)=max(ℓ(u),ℓ(v)). Thus each positive distance is an edge weight and each edge weight is attained at its adjacent endpoints. The GH condition is equivalent to all n−1 edge weights being distinct (source Theorem 3.8). For n≥2, orient each edge from its larger-labeled endpoint to its smaller-labeled endpoint, breaking ties arbitrarily. An outgoing edge of u has weight ℓ(u), so weight injectivity implies outdegree at most 1. The total outdegree n−1 therefore gives exactly one sink r; there are no directed cycles in a tree, so every directed path ends at r. Along each such path labels do not increase. For any u≠v, their unique connecting path is a subpath of the union of their paths to r; every vertex of that union has label at most max(ℓ(u),ℓ(v)). As the endpoints are present, d_ℓ(u,v)=max(ℓ(u),ℓ(v)).

The n−1 nonroot vertex labels are exactly the distinct positive edge weights. The root label is at most the smallest one. Replacing the root label by 0 leaves every pairwise distance unchanged. Thus any such space is canonically isometric to the ordered index set {0,1,…,n−1}, with 0=s₀<s₁<…<sₙ₋₁ its ordered distance set and d(i,j)=s_max(i,j) for i≠j. Conversely any increasing finite positive sequence s₁<…<sₙ₋₁ gives precisely this metric on the star with center label 0 and leaf labels s_i. The singleton case is d≡0 and needs no edge. This proves the isometry equivalence and the complete classification.

As exact structural information, a tree labeling is GH iff its vertices can be rooted at some r so that labels weakly increase away from r and all nonroot labels are positive and pairwise distinct. The forward proof just gave such a root. Conversely, the parent edge of every nonroot vertex then has its own label as weight, so all are distinct. In particular there can be only one tie, and that tie must be between the bottom two vertices and joined by the bottom tree edge. Labeling a rooted tree with values increasing in any linear extension of the ancestor order realizes any prescribed positive spectrum on that fixed tree, not merely on the star.

## Stronger finite connected graph theorem

Let G be any finite connected nondegenerately labeled graph, n≥1. The following are equivalent:

1. (V,d_ℓ) is a GH-space.
2. All labels are distinct, except possibly a pair tied at the minimum, and every nonempty vertex sublevel graph G[{v:ℓ(v)≤t}] is connected.

Under either condition, d_ℓ(u,v)=max(ℓ(u),ℓ(v)) for distinct u,v, so the same classification and spectrum rigidity hold even without assuming the generating graph is a tree.

Proof of (1)⇒(2). Positive distances belong to the label set because all path maxima are labels and the minimum is attained. A label of a unique minimum never appears as a positive distance between two distinct vertices. Consequently there are either n distinct labels, or exactly n−1 distinct labels and the single tie occurs at their minimum. In the latter case the tied minimum must itself be a positive distance, and the two vertices with this label must be adjacent because realizing that distance requires a path using only these two vertices. In the all-distinct case the first sublevel is the singleton minimum. In either case every subsequent distinct label t occurs as a distance, and adds a single vertex v. Inductively the lower sublevel is connected. If v had no neighbor in it, the only component involving v at level t would be the singleton v, so no pair newly becomes connected at t: pairs in the old prefix already had paths with lower label maxima and any pair involving a yet unadded vertex needs a higher maximum. This contradicts that t occurs as a distance. Thus each new vertex attaches to the connected prefix.

Proof of (2)⇒(1). For u≠v take t=max(ℓ(u),ℓ(v)); the connected sublevel provides a path with maximum at most t, while all paths contain the endpoints, giving equality. With distinct labels, each nonminimum label is the distance from that vertex to the minimum and no other positive value occurs. With a tied pair at the minimum, those two vertices are adjacent and their tied value is positive by non-degeneracy; every distinct label is then attained positively. Either way there are precisely n−1 positive distances. The n=1 case is immediate.

Equivalent short extension: give G the edge weights max of endpoint labels and take a minimum spanning tree. The sublevel connected components of the tree and graph agree at each edge-weight threshold (Kruskal, or the fundamental-cut exchange property). Therefore every bottleneck distance is preserved and the direct tree proof applies. The explicit label-sublevel condition above also describes which particular G labelings qualify.

## Spectrum permutation and all underlying tree representations

For n≥2 the isometry group of the canonical metric consists of identity and interchange of indices 0,1: each largest-distance split with at least 3 vertices has a unique singleton side, and recursion leaves only the closest pair. More quantitatively, on the fixed identified point set {0,…,n−1}, every underlying tree which can generate this metric has edge {0,1} and for each i≥2 exactly one parent j<i. In the direct orientation proof every graph component path leads to one of the closest two points as root, and the common closest edge is forced; conversely any such parent choices give a valid realization by labeling 0 with 0 and i≥1 with s_i. There are ∏_{i=2}^{n−1} i=(n−1)! identified trees, and for n≥3 the swap of 0,1 acts freely on them because the unique lower-index parent of 2 changes, so (n−1)!/2 up to isometry of the fixed metric.

## Prior and novelty audit

- The original April 20, 2026 [v1](https://arxiv.org/abs/2604.18400) explicitly states the two questions as open and notes only the n≤3 case of rigidity. The paper's Lemma 3.9 obtains endpoint-max metrics for a specially chosen depth-increasing labeling on any tree; the proof above upgrades this to *every GH labeling*, including repeated minima. Theorem 3.8 gives the edge-weight-injectivity premise, not a conclusion that all such labelings have endpoint-max distances.
- [MathDB #374303](https://mathdb.com/p/374303/distance-set-rigidity-conjecture-for-finite-gh-spaces-genera) lists open with zero posted solutions. Bounded exact search of title, arXiv ID, numbering, problem wording and public trackers found no explicit earlier resolution of the same tree-generated GH subclass statement.
- There is significant implicit prior. [Petrov–Dovgoshey, arXiv:1211.2389](https://arxiv.org/abs/1211.2389) classifies finite GH metrics by a strictly binary ultrametric representing tree with distinct internal labels. [Dovgoshey–Kostikov, arXiv:2308.06626, Theorem 5.5](https://arxiv.org/pdf/2308.06626#page=21) proves tree-generated ultrametrics are exactly those with an immediate leaf child at every internal node in their metric representing tree. Together these force the internal nodes to form a single chain, and its labels are the positive distances in strict sorted order. Then their Theorem 5.7 identifies isometry via the labeled representing tree. This previously available short deduction already implicitly contains both 2026 answers. We did not find a primary source explicitly stating that deduction for the exact GH+tree-generated intersection before the 2026 questions.
- [Dovgoshey–Petrov–Teichert, arXiv:1511.08133](https://arxiv.org/pdf/1511.08133) supplies explicit classification of the same metric family under the different condition of having only two self-isometries: Theorem 3.4 gives the strictly binary comb, Theorem 4.8 its distinct-weight star representation, and Proposition 4.15 gives equal cardinality iff weak similarity inside this class; equality of spectra then makes the scaling identity. Corollary 3.5/Remark 3.6 emphasize that this class is a proper subclass of GH in general. The nontrivial link to the exact 2026 hypothesis is tree-generated plus GH ⇒ the comb, not reinvention of the comb itself.
- [Dovgoshey–Rovenska, arXiv:2502.01260](https://arxiv.org/abs/2502.01260) describes all star-generated metrics with no intersection-with-GH rigidity claim, and [arXiv:2510.10038](https://arxiv.org/abs/2510.10038) asks which fixed trees generate *only* star metrics over all labelings (without GH restriction); different hypotheses. Their [2026 distance-center paper](https://www.mdpi.com/2227-7390/14/5/865) uses related diametrical-graph preliminaries but did not show the exact rigidity statement.
- [Crab Research, DOI 10.5281/zenodo.22640614](https://crabresearch.com/research/zero-distance-classes?lang=en) explicitly targets Conjectures 4.3 and 4.5 and Problem 4.4 of the same source, not 4.1 or 4.2.
- Describe this as a direct resolution of an explicitly posed conjecture/classification, obtainable from old results, with a stronger elementary characterization for individual labelings of all finite connected graphs. No claim of first known equivalent metric-family classification or certainty that no further prior exists.
