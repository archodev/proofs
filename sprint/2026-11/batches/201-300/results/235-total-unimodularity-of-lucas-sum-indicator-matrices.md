# Total unimodularity of Lucas-sum indicator matrices

**Source:** [Original problem](https://mathoverflow.net/questions/513340/is-the-determinant-of-this-fibonacci-sum-indicator-matrix-always-1-0-or/513372).

**Complete proof** of the standard Lucas case raised separately by Fabius Wiesner in [MO 513340, comment](https://mathoverflow.net/questions/513340/is-the-determinant-of-this-fibonacci-sum-indicator-matrix-always-1-0-or/513372). Set \(\ell_0=2,\ell_1=1,\ell_{k+2}=\ell_{k+1}+\ell_k\); every finite square minor of \((1_{i+j\in\{\ell_k:k\ge0\}})_{i,j\ge1}\) is 0, 1, or −1. In fact the proof certifies arbitrary submatrices of the entire infinite matrix, not just leading blocks. The exact Lucas conjecture is recorded as part of [TheoremDB P2 R293](https://theoremdb.org/statements/P2/); its indexed entry and MO comments report experiments, not a proof for standard Lucas. Exact title/ID, graph, and TU searches found no matching resolution. The accepted Fibonacci TU proof of Weiss and Fibonacci ear diagram of David Speyer are distinct precedent and inspiration. [Taşcı–Büyükköse–Kızılırmak–Sevgi 2020](https://www.josa.ro/docs/josa_2020_2/a_08_Tasci_313-316_4p.pdf) and [Taşcı et al. 2022](https://jaem.isikun.edu.tr/web/images/articles/vol.12.no.1/32.pdf) study the one-copy loopless Lucas-sum graph, not total unimodularity of the required two-copy bipartite matrix (which also retains diagonal entries). No external publication or changes.

## 1. Exact ear decomposition including the exceptional initial Lucas indices

The bipartite support graph has distinct row vertices \(r_1,r_2,\ldots\) and column vertices \(c_1,c_2,\ldots\). An edge \(r_x c_y\) has type k when \(x+y=\ell_k\). Available types are 0 and all k≥2, since sum 1 is impossible.

Construct a two-ended backbone path with central edge \(c_1r_1\) (type 0). Moving outward on either side, use the labels
\[
1,3,4,7,11,\ldots=\ell_1,\ell_2,\ell_3,\ell_4,\ell_5,\ldots
\]
in alternating row/column colors, so the two copies of each label are on opposite sides and have opposite colors. Apart from the central edge, this gives both color orders of the edge with labels \((\ell_{k-2},\ell_{k-1})\) for each k≥3.

Every edge with colored endpoints of labels x,y and type k owns a single ear. Keeping the parent edge, add a new row of label \(x'=x+\ell_{k+1}\) and a new column of label \(y'=y+\ell_{k+1}\), and the three edges
\[
r_x c_{y'},\quad r_{x'}c_{y'},\quad r_{x'}c_y.
\]
Their sums are \(\ell_{k+2},\ell_{k+3},\ell_{k+2}\), respectively. Recurse on all three child edges; each edge is expanded at most once.

**Every edge has exactly its prescribed occurrence.** For type 0 the only sum-2 edge is the central edge. At type 2, the sum-3 edges of label pairs (1,2) and (2,1) are the two side children of the central ear. At type 3 the edges (1,3),(3,1) are backbone and (2,2) is its middle child. For k≥4, \(\ell_{k-1}>\ell_{k-2}\) and \(\ell_k=\ell_{k-1}+\ell_{k-2}\). If \(x>\ell_{k-1}\) then the unique possible parent is \((x-\ell_{k-1},y)\), of type k−2, with the symmetric rule if y exceeds the threshold; those cases are disjoint. Otherwise both labels are at least \(\ell_{k-2}\). Equality gives the backbone edge, and if both are greater their unique parent is \((x-\ell_{k-2},y-\ell_{k-2})\), whose sum is \(\ell_k-2\ell_{k-2}=\ell_{k-3}\). The last case is impossible for k=4 (both labels >3 cannot sum to 7), and for k≥5 the parent type is available. These inverse cases exactly reverse the ear formulas: side children exceed the associated \(\ell_{k-1}\) in the shifted coordinate, while middle children have both coordinates above \(\ell_{k-2}\) and neither above \(\ell_{k-1}\) because their two old positive labels sum to \(\ell_{k-3}\). Backbone edges are in neither child case. Thus every parent descent ends at the backbone and is unambiguous.

**Every ear adds genuinely new vertices.** A new vertex of either color produced at a type-k edge lies in the open interval \((\ell_{k+1},\ell_{k+2})\), since its old label is positive and strictly less than the parent sum. These intervals are pairwise disjoint for the available types and avoid the backbone labels. They cover all other positive integer labels: the first interval (1,3) produces label 2, the missing type-1 interval (3,4) contains no integers, and all successive intervals come from k≥2. If u lies in its unique such interval, its parent's same-color label is \(u-\ell_{k+1}\) and its parent's opposite label is \(\ell_{k+2}-u\); thus the creation is unique. In particular there is no hidden identification of the two distinct leaves of an ear or of vertices from different ears.

To contain any given finite row/column restriction, begin with a sufficiently long finite backbone segment (including selected backbone vertices and the roots of relevant edge and vertex ancestor chains). Then perform the finitely many ear operations needed to produce the relevant nonbackbone vertices and all edges between the selected rows and columns, including their ancestors. These chains strictly decrease type, so a finite ordering exists. No invalid edges are introduced, thus the prescribed rows and columns of that finite-stage graph have exactly the target submatrix. This reduces the main theorem to the next finite-stage statement.

## 2. Elementary TU invariant for ear expansions

Mark an edge *active* from when it is created until its own ear is added (at which point that parent edge remains but is no longer active). At each finite stage, the biadjacency matrix is totally unimodular even after erasing any subset of the active 1-entries (retaining the same row/column indices).

At the initial stage every graph obtained by such erasures is a subgraph of a path and therefore a forest. For any square submatrix of its biadjacency matrix, two distinct perfect matchings in its induced bipartite graph would have an alternating cycle in their symmetric difference, impossible. The determinant expansion thus has at most one nonzero signed term, establishing the invariant.

For the inductive step, attach a new ear on active entry (r,c). Allow arbitrary erasures of now-active entries, including any of the three new child entries, but not of the retired parent; all other erasures are on edges already active before this step. Write the augmented matrix as
\[
\begin{pmatrix}
 A&\alpha e_r\\
 \beta e_c^\mathsf T&\gamma
\end{pmatrix},\qquad A_{r,c}=1,\quad \alpha,\beta,\gamma\in\{0,1\}.
\]
Consider each square minor. With neither new index, use the induction hypothesis. With just one new index, expand the new row or column, which has at most one nonzero among old indices. With both new indices, move them to last position, changing only allowable sign. If \(\gamma=0\), expand the last row then the last column (if either is zero then the determinant is zero); this yields, up to sign, an old minor. If \(\gamma=1\), use the last row to eliminate the last column's old-row entry, if present. Expand on the last column. The remaining old minor is unchanged unless both r,c are selected and \(\alpha=\beta=1\), in which case its sole change is replacing the parent entry 1 by 0. The parent was active at the previous stage, so this extra erasure is allowed by the inductive hypothesis as well. Thus every minor stays in {−1,0,1}. This proves the invariant and the theorem without any appeal to planar embedding, Camion's criterion, determinant computation, or cancellation claims.

## Separate note: the standard Pell case, not an arbitrary recurrence statement

The adjacent comment also mentions the **standard Pell numbers** \(P_0=0,P_1=1,P_{k+2}=2P_{k+1}+P_k\). Their positive sequence satisfies \(P_{k+1}\ge2P_k\) for k≥1. For any positive sum set with this doubling condition, its two-copy support graph is a forest: on a hypothetical finite cycle choose a vertex of largest label m. Its two distinct neighbors have labels at most m, producing two distinct sum values in (m,2m], but this interval contains at most one allowed weight. As in the base case above, every square minor then has at most one nonzero signed permutation term and TU follows. This handles standard Pell independently. It does not establish the broader “all Lucas sequences” speculation for arbitrary recurrences and initial data: the original MO thread already gives explicit Fibonacci-recurrence initial terms 2,6 with a determinant 2.
