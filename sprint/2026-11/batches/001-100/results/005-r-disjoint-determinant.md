# Determinant factorization for R-disjoint graphs

**Primary source:** [original statement](https://arxiv.org/html/2603.09797v1#S5).

**Scope:** Conj. 5.4: exact factorization for all R-disjoint graphs, via the already-proved matching lemma 3.11.

Full proof conditional only on a matching lemma already proved in the source (Lemma 3.11), not on any conjecture. Source: Kevin Pereyra, [On R-disjoint graphs: a generalization of almost bipartite non–König–Egerváry graphs, arXiv:2603.09797v1](https://arxiv.org/html/2603.09797v1#S5), Conjecture 5.4; [matching definitions and Lemma 3.11](https://arxiv.org/html/2603.09797v1#S3).

## Definitions and statement

For a maximum matching M, an M-flower is an odd M-blossom (an odd cycle of length 2r+1 containing r matching edges) together with an even M-alternating stem from the blossom base to an M-unsaturated root, sharing only the base. A zero-length stem is permitted. For each odd cycle C, R(C) is the union of vertices of all its witnessing flowers over all maximum matchings. An R-disjoint graph has at least one odd cycle and the R(C)'s are all nonempty and pairwise disjoint. Every R(C) contains its whole odd cycle C. Thus the list of odd cycles consists of exactly k mutually vertex-disjoint cycles C_1,…,C_k (one for each reach set). The blocks are `R_i=R(C_i)` and the remainder `B=V(G)∖∪R_i`.

Conjecture 5.4 asserts
`det A(G)=det A(G[B])∏_i det A(G[R_i])`.
Use the usual determinant of an empty square matrix = 1 when B is empty. The source's earlier Conjecture 5.2 is a different matching statement and not needed.

## Proof

**Matching deficiency.** The source's Lemma 3.11 states that no edge between different decomposition blocks belongs to any maximum matching of G. Hence a maximum matching restricts to a maximum matching in each induced block: if a restriction were not maximum, substitute a larger internal matching, disjoint from the unchanged matching in all other blocks, contradicting maximal cardinality. Fix R_i. Its defining nonempty reach provides at least one flower of C_i for some maximum matching M_i. The flower root is in R_i and is unsaturated by M_i, including for a zero-length stem. Hence the maximum matching M_i restricted to R_i leaves at least one vertex uncovered, and `2μ(G[R_i])≤|R_i|−1`. For B one has `2μ(G[B])≤|B|`. Adding these bounds over the matching restrictions proves
`2μ(G)≤n−k`, where n=|V(G)|.

**Support of the determinant expansion.** In the Leibniz expansion a nonzero summand is a permutation σ with vσ(v) an edge for every vertex v. Since the diagonal is zero, its disjoint cycles have length ≥2. A 2-cycle corresponds to the edge it transposes, and every longer permutation cycle is a simple undirected cycle supported in G. If there are q odd permutation cycles, each gives one of the graph's distinct odd cycles, so q≤k. The permutation yields a matching of size `(n−q)/2`: select the edge on transpositions, one of the two alternating perfect matchings on each even cycle, and a near-perfect matching on each odd cycle. Combining this construction with the deficiency bound gives
`(n−q)/2≤μ(G)≤(n−k)/2≤(n−q)/2`.
Thus equality holds, q=k, and every choice of such component matchings is maximum. In particular the odd components exactly exhaust the graph's k odd cycles; each lies entirely in its corresponding reach block.

If σ used an interblock edge, it could not be on an odd component. On a transposition it is automatically selected, and on an even cycle one of the two alternating matchings selects it. Either way choose the other components arbitrarily to obtain a maximum matching containing that interblock edge, contradicting Lemma 3.11. Hence each nonzero determinant summand preserves all blocks. Its sign and its product of entries both multiply over the block restrictions. Summing over independent block permutations gives the asserted factorization. The argument works unchanged when there are no nonzero summands or one or more blocks are singular.

## Strengthening and checks

The proof is termwise and actually gives the same factorization for any zero-diagonal matrix over a commutative ring supported on the adjacency pattern of G, without requiring symmetric entries: all terms using an interblock directed entry vanish because the underlying graph admits no such permutation. In particular, no Schur complement or invertible-block assumption is needed. This concerns the zero-diagonal determinant, not a claim that the full characteristic polynomial factors (fixed points in its expansion change the deficiency argument).

[The matching lemma is stated in the source](https://arxiv.org/html/2603.09797v1#S3), and the no-crossing conclusion is also explicitly restated before Theorem 3.12. The usefulness of Sachs-type spanning configurations is already suggested in the conjecture; here the ordinary Leibniz expansion gives the complete combinatorial argument. Public search on the exact title and conjecture number found [the MathDB entry](https://mathdb.com/p/373533/determinant-factorization-conjecture-for-r-disjoint-graphs) showing zero posted solutions and no independent result in that search. This is a limited status check, not a novelty or priority assertion.
