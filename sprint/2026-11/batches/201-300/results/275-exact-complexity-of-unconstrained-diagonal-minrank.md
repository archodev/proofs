# Exact complexity of unconstrained diagonal minrank

**Source:** [Original problem](https://mathoverflow.net/questions/289367/about-reducing-the-rank-of-a-matrix-by-substract-a-diagonal-matrix).

**Scope and priority.** [Minji Kim's MO289367](https://mathoverflow.net/questions/289367/about-reducing-the-rank-of-a-matrix-by-substract-a-diagonal-matrix), Dec 2017, asks for a theory deciding whether a real positive-definite matrix \(Q\) can be made rank at most \(k<n\) by subtracting a real diagonal \(D\). There is no PSD requirement on \(Q-D\), and no sign restriction on \(D\). Eremenko identifies the additive inverse eigenvalue problem and references Phillips and Chu; the other answer/comments identify a path obstruction. The exact fixed-weight corank-two threshold is **already Fiedler's Tridiagonal Matrix Theorem** (1969), [original](https://www.aimath.org/WWN/matrixspectrum/fiedler.pdf), explicitly stated in [Fallat–Hogben (2007), Theorem 1.4](https://www.mat.uc.pt/~leal/FCT09/FH07.pdf); the Schur support proof below closely parallels [da Fonseca, On a characterization of tridiagonal matrices by M. Fiedler](https://www.mat.uc.pt/preprints/ps/p0330.pdf). No novelty or tally for that threshold. The new scope investigated here is the **unrestricted indefinite output problem with arbitrary \(k\)**, equivalently the symmetric rank-completion problem when every off-diagonal entry is given and just the diagonal is free. Exact-search terms included the MO ID/title, diagonal-only real symmetric completion, indefinite diagonal subtraction, and \(\exists\mathbb R\)-hardness. [Tunçel–Vavasis–Xu, arXiv:2209.05678](https://arxiv.org/abs/2209.05678) establish hardness of related **PSD-output** problems; running their \(P_3\to P_2\) reduction after dropping PSD is not justified (their converse uses PSD to ensure the introduced diagonal pivots are strictly positive). [Blekherman et al., arXiv:1909.06593](https://arxiv.org/abs/1909.06593) consider generic and typical ranks of partial symmetric patterns, different from fixed data. No exact prior on the indefinite diagonal-only hardness found in the focused search.

## Main result

**Theorem.** The following decision problem is complete for the existential theory of the reals under polynomial-time many-one reductions: given a rational real symmetric positive-definite \(Q\) and an integer \(k<n\), does there exist a real diagonal matrix \(D\) with \(\operatorname{rank}(Q-D)\le k\)? The promise on \(Q\) can be strengthened to strict diagonal dominance with one common positive diagonal entry. There is no semidefinite assumption on the resulting matrix.

Membership in \(\exists\mathbb R\) is immediate via \(\exists d,X,Y: Q-\operatorname{diag}(d)=XY^\top\), with \(n\times k\) factors \(X,Y\). This is a polynomial-size set of bilinear equations, and \(\operatorname{rank}\le k\) is equivalent to such a factorization, even if the symmetric result is indefinite.

### Step 1: source and removal of fixed diagonals

As hard source use the rational real symmetric partial-matrix rank-at-most-three problem, allowing both prescribed and unprescribed diagonal and off-diagonal entries. For exact provenance, Shitov [How hard is the tensor rank?, arXiv:1611.01559](https://arxiv.org/abs/1611.01559) constructs the symmetric partial matrix \(B^*\) from a system of real polynomial equations. Its equivalence to rank-three completion and the fact that every completion in this hardness construction is automatically symmetric (in fact of the form \(U[\xi]^\top U[\xi]\)) are reproduced explicitly in [Tunçel–Vavasis–Xu, Corollary 4.4 and Lemma 4.3, pp. 27–29](https://www.math.uwaterloo.ca/~ltuncel/publications/2209.05678.pdf). The specified basis \(I_3\) submatrix gives rank lower bound three, so rank-at-most-three and rank-three are equivalent on those instances. Encoding general real semialgebraic existence as polynomial equalities is standard via square and reciprocal auxiliary variables; the cited concrete result is sufficient.

If a source instance of target rank \(r\) has a prescribed diagonal entry \(a_{ii}=c\), replace vertex \(i\) by \(r+2\) twins. All off-diagonal entries between twins of \(i\) are prescribed to be \(c\), and each original specified entry between distinct vertices is imposed between every pair of their copies; originally unspecified pairs remain unspecified between those copies. All new diagonals are free. Vertices with free diagonal need not be duplicated. Any rank-at-most-\(r\) completion of the source lifts by duplicating the relevant rows and columns, with unchanged rank. Conversely, inside each twin group the principal block is \(cJ+\operatorname{diag}(d_j-c)\). If no \(d_j=c\) its rank is at least \(r+2-1=r+1\) by the rank-one inequality, impossible. Select one twin with the correct diagonal from each group, take the induced principal submatrix, and obtain a rank-at-most-\(r\) completion of the source. This is a polynomial-size reduction (here \(r=3\)). It does **not** assume PSD.

### Step 2: turn each free off-diagonal entry into a single free diagonal variable

Let \(A^*\) be the resulting partially specified symmetric source matrix on \(n_0\) vertices, all diagonals unspecified. There are \(m\) free unordered off-diagonal pairs. Start with these vertices and prescribed entries, and put zero at each free off-diagonal pair in the **new** problem. For each such pair \(e=\{i,j\}\), add three private vertices \((g_e,p_e,q_e)\). Their fixed off-diagonal entries form a unit-weight 3-path \(g_e-p_e-q_e\). Both endpoints \(g_e,q_e\) attach with weight 1 to both original vertices \(i,j\), and have no other original attachments; \(p_e\) has none. No entries connect different private gadgets. Every off-diagonal entry is now known. All diagonals, including the three per gadget, are free. Write \(c_e=e_i+e_j\) in the space of original vertices.

**Reverse direction, arbitrary real diagonal choices.** Let \(d_e\) be the chosen diagonal at \(p_e\). In the completed matrix choose pivot rows \((g_e,p_e)\) and pivot columns \((p_e,q_e)\) for every \(e\), using ordinary row/column elimination with possibly different row and column index sets. The combined pivot block is block diagonal with always invertible blocks
\[
 P_e=\begin{pmatrix}1&0\\d_e&1\end{pmatrix},
 \qquad P_e^{-1}=\begin{pmatrix}1&0\\-d_e&1\end{pmatrix}.
\]
For the original original-vertex block \(Z\), the correction term from this pivot is
\[
 [\,0\;\;c_e\,]P_e^{-1}
 \begin{bmatrix}c_e^\top\\ 0\end{bmatrix}
 =-d_e c_e c_e^\top.
\]
Thus the original-index submatrix inside the residual after pivoting is **exactly** \(Z+\sum_e d_e c_e c_e^\top\). It is a symmetric completion of \(A^*\), since only originally unspecified pair \(e\) and free diagonal entries change in each correction. The rank identity for a nonsingular pivot, valid with these row and column permutations, shows that the full rank is \(2m+\operatorname{rank}(\text{residual})\). In particular it is at least \(2m\) plus the minimum rank of \(A^*\), regardless of all endpoint diagonals. This is the step that does not carry over from the PSD theorem without changing its gadget.

**Forward direction.** Given any symmetric completion \(X\) of \(A^*\), put \(d_e=X_{ij}\) on the middle vertex of each gadget and both endpoint diagonals zero. Set the original diagonals of \(Z\) to the diagonal of \(X-\sum_e d_e c_e c_e^\top\). Eliminate the same pivot blocks. The only uneliminated gadget row is \(q_e\), the only gadget column is \(g_e\). With endpoint diagonals zero their pivot coupling vectors are \([1,0]\) and \([0,1]^\top\), respectively. Their residual entry is zero, since \([1,0]P_e^{-1}[0,1]^\top=0\). Their residual couplings to the original vertices also vanish:
\[
 c_e^\top-[1,0]P_e^{-1}[c_e^\top,0]^\top=0,
 \qquad c_e-[0,c_e]P_e^{-1}[0,1]^\top=0.
\]
Different gadgets remain uncoupled. The residual is therefore \(X\) with zero rows and columns adjoined, and the full rank is exactly \(2m+\operatorname{rank}(X)\).

This proves an exact optimum shift
\[
 \operatorname{minrank}_{\rm diagonal}(\text{new instance})
   =2m+\operatorname{minrank}_{\rm symmetric}(\text{original free-diagonal partial instance}).
\]
The gadget identity uses only elementary row/column operations and works over **any field**, though the hardness assertion here is over \(\mathbb R\). The number and values of entries and the target rank \(k=2m+3\) have polynomial encoding size. If an instance would have \(k\ge n\), one can directly handle those trivial-size source patterns or add a disjoint 2-path block (which has minimum rank 1), repeating as needed; for the hard source construction \(n_0\ge3\) and any nonempty added gadget already gives \(2m+3<n_0+3m\). Trivial all-specified cases can be recognized and mapped to fixed yes/no instances.

The input in MO is required to be positive definite, not the output. Set every input diagonal to the common rational \(1+\max_i\sum_{j\ne i}|a_{ij}|\); the symmetric input is then positive definite by strict diagonal dominance. Since the subtraction diagonal ranges freely, this does not change the family of possible completed matrices. This proves the claimed promise-preserving hardness.

## Fixed rank has an exact low-dimensional algorithm

For completeness, for each \(0\le r\le k\) and each \(r\)-element subset \(I\) of indices, try to realize rank exactly \(r\) with a nonsingular principal block on \(I\). Every symmetric rank-\(r\) matrix has such a block: coordinate vectors contain \(r\) representatives forming a basis modulo the radical of the associated bilinear form, whose Gram matrix in the quotient is nonsingular. Let \(C\) denote the known off-diagonal block on \(I\), with its own \(r\) diagonal variables free. If \(\det C\ne0\), rank \(r\) is equivalent to zero Schur complement, which is precisely the off-diagonal constraint
\[
 a_{ij}\det C = a_{iI}\operatorname{adj}(C)a_{Ij}
 \quad\text{for all distinct }i,j\notin I.
\]
Every remaining diagonal then has the uniquely forced value \(a_{iI}C^{-1}a_{Ii}\). For \(r=0\) check that all specified off-diagonal entries vanish. For fixed \(k\) this gives polynomial-time exact semialgebraic decision on rational data, using only \(r\) real variables per case and polynomially many cases. It does not conflict with the variable-\(k\) hardness. PSD versions of fixed-rank algorithms are prior, e.g. Section 2 of Tunçel–Vavasis–Xu.

## Known small-corank case (Fiedler)

For a connected path (including a one-vertex path), irreducible tridiagonal recurrence shows every completion has nullity at most one (a kernel vector is determined by one end coordinate). One is attainable by setting diagonals to make row sums zero. With disconnected support one can attain one kernel vector per component independently. In the connected nonpath case one can keep all prescribed real weights and attain nullity at least two, by Fiedler's exact theorem. Direct Schur proof: at any eliminated vertex choose its current diagonal \(d\ne0\) avoiding the finitely many roots \(a_{ij}d=a_{iv}a_{vj}\) for existing edges with both endpoint weights nonzero. Then the surviving support is exactly usual graph fill, making all neighbors into a clique and losing no old edge; Schur complement preserves nullity. If some vertex has degree at least three, pivot it to create a triangle, then remove all vertices outside that triangle without destroying its edges. Otherwise a connected nonpath is a cycle, reduce it to a triangle by pivoting vertices until three remain. A symmetric weighted triangle with all three weights \(a,b,c\ne0\) can be completed to rank one, e.g. with diagonal \(ab/c,ac/b,bc/a\) when \((a,b,c)=(a_{12},a_{13},a_{23})\). Lifting all free diagonals gives nullity two with the original weights. This simplified proof itself is in the spirit of the prior Gaussian-elimination proof, and does not constitute a separate solution.


## Strengthening: dense positive correlation inputs arbitrarily near equicorrelation

The hardness persists for rational positive definite correlation matrices with every entry strictly positive and arbitrarily close, in operator norm, to any fixed rational equicorrelation level \(c\in(0,1)\).

Let \(A\) be the zero-diagonal off-diagonal data of an instance of order \(n\) and target rank \(k\). Choose a positive rational \(M>\max_{ij}|a_{ij}|\). Add \(M\) to every original off-diagonal entry. Introduce \(k+3\) additional anchor indices, all of whose mutual and original-to-anchor off-diagonal entries are \(M\). Use target \(k+1\). In a rank-\(\le k+1\) completion, some anchor diagonal equals \(M\): otherwise its anchor principal matrix is \(MJ+\operatorname{diag}(d_i-M)\), of rank at least \((k+3)-1=k+2\). Pivot on one such index. The Schur complement's original principal submatrix has exactly the original off-diagonal data, and rank at most \(k\). Conversely, take all anchor diagonals equal to \(M\); pivot on one of them, and the other anchors vanish from the residual matrix. Choose original diagonals to be \(M\) plus those of the desired completion. Thus the minimum ranks differ by exactly one whenever the target test succeeds, and the decision equivalence holds for each instance.

Give the input (not its sought completion) the common diagonal \(M/c\), then divide it by \(M/c\). The resulting input of order \(N=n+k+3\) is
\[
Q=(1-c)I_N+cJ_N+(c/M)(A\oplus 0_{k+3}).
\]
For any rational tolerance \(\epsilon>0\), use the absolute row-sum norm of \(A\) to choose rational \(M\) of polynomial bit length with \((c/M)\lVert A\rVert_\mathrm{op}<\min\{\epsilon,1-c,c\}\). This gives the claimed closeness and positive definiteness, with unit diagonal, positive off-diagonals, and no change to the rank question under diagonal subtraction. The construction introduces no new independent result count beyond the main classification.

## Alternative source justification and additional prior audit

The hardness source can be justified without relying on how Shitov internally achieves symmetry or PSD: replace any rational partial rectangular rank-3 instance \(X\) of Shitov's theorem by \(\left(\begin{smallmatrix}0&X\\X^\top&0\end{smallmatrix}\right)\), with the entire two diagonal blocks fixed to zero, and complete symmetrically. The rank of each completion is twice the rank of the corresponding rectangular completion, so the target is now rank six. Run the same reduction, with eight clones per fixed diagonal instead of five. This gives a direct route from the main hardness theorem.

Additional exact prior search found Schaefer–Cardinal–Miltzow's [existential theory of the reals compendium](https://arxiv.org/html/2407.18006), catalog entries A16 (rank with variable entries), A17 (rank in an arbitrary linear matrix span) and A20 (graph minimum rank with the edge weights variable). None states the prescribed off-diagonal, arbitrary-real-diagonal, symmetric indefinite-output problem. By contrast, the [Tunçel–Vavasis–Xu decomposition theorem](https://www.math.uwaterloo.ca/~ltuncel/publications/2209.05678.pdf) is closely related genuinely earlier hardness for **PSD output**; membership in that smaller feasible set does not imply hardness for the present decision problem allowing indefinite outputs. The nonprincipal pivot above is expressly independent of any sign or nonvanishing condition on the center diagonals. The corank-two threshold is exact earlier Fiedler and is not a new result. No exact antecedent for indefinite diagonal-only variable-target rank complexity was found in the focused screen. This reduction and its inverse were independently audited in the parent thread, including the nonprincipal elimination and clone rank bound.
