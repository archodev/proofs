# Shortest odd cycles of generalized Mycielskians can all be made alternating

**Solved, affirmative**, for Nóra Almási and Gábor Simonyi, *Alternating odd cycles and orientations of Kneser-like graphs*, [arXiv:2508.18487v1, Section 5, Question 4](https://arxiv.org/html/2508.18487v1#S5). This is the question about making all shortest odd cycles alternating, not the opposite orientability question about avoiding all alternating odd cycles, and not a claim about any of their Kneser questions.

## A single criterion for the three cases

If a graph has a cut such that every shortest odd cycle contains exactly one edge outside the cut, orient all cut edges from one side to the other and orient the remaining edges arbitrarily. On a shortest odd cycle the endpoints of the unique noncut edge belong to the same side, and all other incidences alternate between sources and sinks. Exactly one endpoint of the noncut edge has both an incoming and an outgoing edge. Thus the cycle is alternating in the precise sense of the paper. This criterion is the paper's Remark 2 (its phrase is “at most one”, equivalent by parity).

Write \(N=2k+1\). The vertices of \(M_r(C_N)\) are \((j,i)\) with \(j\in\mathbb Z_N\) and \(0\le i\le r-1\), and the apex \(z\), regarded as having level \(r\). Nonapex edges change \(j\) by \(\pm1\), and either change levels by one or lie entirely in level zero. The apex is joined to every vertex of level \(r-1\).

- A nonapex odd cycle projects to a closed odd walk on \(C_N\). Such a walk has length at least \(N\): the sum of its \(\pm1\) increments is odd and divisible by \(N\), hence has absolute value at least \(N\). At equality all increments have the same sign. The cycle in level zero attains length \(N\).
- An odd cycle through \(z\) uses at least one level-zero edge, because every other edge changes the parity of its level. Reaching level zero and returning to \(z\) uses at least \(2r\) level-changing edges, so the odd length is at least \(2r+1\). Equality is attained by joining \((0,0)\) to \((1,0)\), taking from each of them a leg increasing both coordinates by one at each step to level \(r-1\), and closing the legs through \(z\). The legs have distinct labels at each level, so this is a simple cycle, also for \(r=1\).

Consequently the odd girth is \(\min(2k+1,2r+1)\).

1. **\(r<k\).** Every shortest odd cycle uses the apex and has exactly one level-zero edge. Use the level-parity cut, giving the requisite unique noncut edge.

2. **\(r>k\).** Every shortest odd cycle avoids the apex, and projects once around \(C_N\). Use the parity of the representative \(j\in\{0,\ldots,N-1\}\) on all nonapex vertices and put \(z\) on either side. Exactly the edge that projects to the wrap \(\{N-1,0\}\) fails to cross the cut.

3. **\(r=k\).** Map \(M_k(C_N)\) into the \(2k\)-dimensional projective cube. To make this self-contained, describe that cube as \(\mathbb F_2^N/\langle(1,\ldots,1)\rangle\) with the \(N\) coordinate-vector generators. In set notation, \([S]\) is the class of a set \(S\) and its complement, and adjoining/removing one element changes the class by one generator. Map the apex to \([\varnothing]\), and put
   \[
   t=k-i,\qquad (j,i)\longmapsto
   \Big[\{j-(t-1),\,j-(t-3),\,\ldots,\,j+(t-1)\}\Big],
   \]
   with labels taken modulo \(N\). For adjacent levels the smaller set is obtained from the larger by deleting its first or last element, according to the sign of the change of \(j\). For base-circle edges the two displayed sets of size \(k\), centered at successive residues, are disjoint, and their union misses exactly one element. Replacing one set by its complement therefore makes them differ by one element. Finally the highest-layer images are singleton classes, neighbors of the apex. This proves the asserted homomorphism; injectivity is not needed.

   In the cube, take the parity of the first \(N-1\) entries of the unique binary representative whose last entry is zero. All generators but the last change this parity. The last generator flips all \(N-1=2k\) remaining entries and preserves the parity. For any odd closed cube walk of length \(N\), let \(a\in\mathbb F_2^N\) record generator multiplicities modulo two. Closure implies \(a=0\) or \(a=(1,\ldots,1)\); odd length rules out zero. Thus all \(N\) generators occur exactly once. This applies to the image of every shortest odd cycle of \(M_k(C_N)\), even if its image has not been shown simple. Pulling the cube cut back gives exactly one noncut edge on every such cycle.

These cuts construct the orientation for all integers \(r,k\ge1\); in particular \(r=k=1\) gives a transitive orientation on every triangle of \(K_4\) via the cube cut, not a directed triangle. The criterion checks the orientation of each shortest cycle intrinsically, without relying on a drawing or a solver.

## Priority and exact target

The equal-parameter embedding is prior: it is credited to Payan in [Beaudou–Naserasr–Tardif, Theorem 1.4](https://arxiv.org/abs/1502.00776), which explicitly gives the containment in the projective cube; a shifted-set description equivalent to the one above also occurs there. The odd-girth formula is folklore and printed as Proposition 1 in *Winding number and circular 4-coloring of signed graphs*. The authors of the present question already treat \(M_2(C_5)\) in their Corollary 18 and provide the elementary cut criterion. The exact substantive synthesis here is the affirmative all-parameter orientation, with explicit cuts in unequal parameters and a one-generator parity cut in the equal case. The arXiv version history shows only the August 2025 v1, which still asks Question 4; searches for the exact arXiv ID and authors, the generalized Mycielskian shortest-cycle orientation and the cube connection, and the ID on public problem trackers did not find a published exact all-parameter orientation. This is a bounded priority search, not a claim the ingredients are new.

A nearby 2019 question, [MO339826](https://mathoverflow.net/questions/339826/edge-orientation-of-finite-triangle-free-graphs), asks instead for avoidance of all alternating odd cycles. Section 2.1 of the authors' same paper gives the earlier exact positive characterization by homomorphisms to symmetric shift graphs, deriving it from their Proposition 3 and an older directed local chromatic-number result. Do not count or conflate MO339826.
