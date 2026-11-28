# Unbounded conflict degree in fully linked witnessing quartet systems

**Primary source:** [Original problem](https://arxiv.org/html/2606.06905v1#S7).

**Verified scope:** Li–Long Problem 13: complete bilateral binary trees force logarithmic central degree and clique size in every fully linked witness; neither Conjecture 12 nor Problem 14.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Li–Long Problem 13: logarithmic maximum conflict degree is unavoidable

**Exact problem and result.** Peng Li and Yangjing Long, [An Explicit \(O(r\log r)\) Threshold for Attaining the Semple–Steel Bound with \(r\)-State Characters](https://arxiv.org/html/2606.06905v1#S7), §7 Problem 13, ask whether every binary phylogenetic tree has a linked edge-quartet certificate whose conflict graph has bounded maximum degree. The answer is **no**, even with their weaker printed definition of an edge distinguished by a quartet. There is also no constant bound on the chromatic number of those conflict graphs.

For every integer \(h\ge2\), let \(T_h\) consist of two full rooted binary trees of root-to-leaf distance \(h\), joined by an edge \(e\) connecting their roots, with all leaves distinctly labeled. This is an unrooted binary phylogenetic tree with \(n=2^{h+1}\) leaves. Fix any linked certificate as in source Definitions 2 and 4, writing \(q_g\) for the witness of internal edge \(g\). Every source "distinguishes \(g\)" witness has exactly two labels on each side of \(T_h-g\); we do not assume that \(g\) is the sole edge showing its quartet split.

At either endpoint of \(e\), take either of the two internal outgoing edges \(f\ne e\). The witness \(q_f\) uses two leaves in the component of \(T_h-f\) outward from \(e\). The shared-three-label requirement for the adjacent pair \(q_e,q_f\) means that at least one of those two labels must already be in \(q_e\); otherwise they could not have three labels in common. Apply this to each of the four outward branches. The four branches are disjoint, and hence \(q_e\) uses exactly one leaf in each. Its same-side pair paths use the four root-to-leaf rays, whose union contains exactly \(4(h-1)\) internal edges. By Definition 4 each such edge is adjacent to \(e\) in the conflict graph, proving
\[
 \Delta(\Gamma)\ge 4(h-1)=4(\log_2 n-2).
\]
The source Lemma 8 gives an \(O(\log n)\) universal upper bound, so this order is best possible. This does not assume a particular guide routing.

**Stronger packing obstruction.** Choose one of the leaves \(x\) used by \(q_e\) and let \(e_1,\ldots,e_{h-1}\) be the internal edges on its ray from the adjacent root, called \(e_0=e\) before the ray. For \(i<h-1\), the outward endpoint of \(e_i\) has two internal outward branches. The same nearby-witness argument shows \(q_{e_i}\) has precisely one leaf in each of those branches; by induction one is \(x\). Indeed, for the next edge \(e_{i+1}\), its outward subtree contains exactly one leaf of \(q_{e_i}\), namely \(x\), while \(q_{e_{i+1}}\) must contain two leaves there. Sharing three labels forces retention of \(x\) in \(q_{e_{i+1}}\). For all \(0\le i<j\le h-1\), the earlier same-side pair path from \(x\) to its partner crosses \(e_j\), since that partner lies in the other outgoing branch from the outward endpoint of \(e_i\). Thus \(\{e_0,\ldots,e_{h-1}\}\) is a clique in the conflict graph and \(\chi(\Gamma)\ge h\). In particular, even replacing maximum-degree coloring by a direct chromatic or equitable argument cannot make this linked requirement yield a bounded number of blocks at all sizes.

The bound concerns the source's stronger adjacency requirement that *all* neighboring internal edge witnesses share three labels. It does not concern arbitrary nonlinked quartet certificates, arbitrary characters, or certificates imposing only a weakened connected graph of linked pairs. It does not refute Conjecture 12 or Problem 14.

**Priority check.** The [arXiv version history](https://arxiv.org/abs/2606.06905) shows only v1 (June 5, 2026). Searches for the exact problem number/phrase, paper identifier plus balanced-tree conflict obstruction and maximum-degree solution found the source and mirrors but no independent exact result in the bounded search. The source itself notes logarithmic lengths for its deterministic construction on branching cores; that is different from a universal lower bound over every certificate satisfying Definitions 2 and 4. The proof above uses only necessary conditions explicit in those definitions.
