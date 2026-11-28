# A combinatorial explanation of the Amdeberhan Gaussian determinant

**Source:** [Original problem](https://mathoverflow.net/questions/451027/why-are-these-two-determinants-equal).

**Complete conceptual solution**, November 28, 2026. Tewodros Amdeberhan explicitly asks for a conceptual explanation, not another algebraic proof, in [MathOverflow 451027](https://mathoverflow.net/questions/451027/why-are-these-two-determinants-equal) (July 18, 2023). It has no public answer in the retrieved version; Per Alexandersson suggests trying Lindström–Gessel–Viennot without specifying paths, weights or bijection.

**Priority nuance.** The same unweighted path/forced-edge model appears, up to a diagonal reflection, in Fedor Petrov's linked [2019 answer to MO322894](https://mathoverflow.net/questions/322894/determinantal-symmetry-proof-requested-part-i), and explicitly in the combinatorial proof credited to Christian Krattenthaler in Amdeberhan–Koutschan–Zeilberger, [Yay for Determinants!, §7](https://arxiv.org/abs/2307.01912). The latter proof treats the ordinary binomial determinant. Amdeberhan's own 2019 answer already states the equivalent Gaussian determinant evaluation for one side, and [Paget–Wildon 2021, Proposition 8.3 / Corollary 8.4](https://alco.centre-mersenne.org/item/10.5802/alco.150.pdf) gives the essentially equivalent \(q^{-ij}\) determinant by algebraic row/column operations. These prior identities are not the requested weighted conceptual explanation. An exact-title and article search located no prior proof explicitly coupling the two weighted LGV models by box complement. The known path model is not claimed as new; the contribution here is that exact weighted coupling, and priority is not asserted exhaustively.

## The two metrics on the same paths

Let \(a,b,c\) be nonnegative integers, \(0\le i,j<c\), and let \(P\) run from \(A_i=(-a-i,0)\) to \(B_j=(0,b+j)\) by unit east and north steps. Define \(A(P)=\sum_{e\text{ east}}y(e)\). The weight generating function \(\sum_Pq^{A(P)}\) is \(\left[\begin{smallmatrix}i+j+a+b\\i+a\end{smallmatrix}\right]_q\): it counts north-before-east pairs in words with \(i+a\) east steps and \(j+b\) north steps (or follows from the last-step \(q\)-Pascal recurrence). On the same paths, weight each north step by \(q^{x(e)}\), and each east step by 1. These weights multiply to \(q^{-A(P)}\), since the net change of the function \(xy\) along a path is \(\sum_{e\text{ east}}y(e)+\sum_{e\text{ north}}x(e)=0\).
The single-path sum for the latter weighting is
\[
 \sum_Pq^{-A(P)}
   =q^{-(a+i)(b+j)}
      \left[\begin{matrix} i+j+a+b\\ i+a\end{matrix}\right]_q,
\]
because reversing a step word complements the north-before-east count in its rectangle.

By weighted Lindström–Gessel–Viennot, after factoring row/column monomials, both determinants are weighted sums on the **same** set \(\mathcal F\) of vertex-disjoint families \((P_0,\ldots,P_{c-1})\) where \(P_i:A_i\to B_i\). To see that only the identity pairing is possible, consider \(i<k\) paired to sinks in reverse order. On the first shared vertical line \(x=-a-i\), any disjoint path from \(A_k\) must be above the one from \(A_i\), because the latter includes height 0. At the shared rightmost line \(x=0\) it must instead be below, since its endpoint is lower. At successive common vertical lines the order cannot change without intersection: interval order at one line orders the east crossing edges, and thus their endpoints in the next line. This also rules out reversal when the common interval has only one vertical line.

Write \(S=\sum_{i=0}^{c-1} i\) and \(U=\sum_{i=0}^{c-1}i^2\), and \(A(\mathbf P)=\sum_iA(P_i)\). The first determinant in MO451027 is
\[
 q^{-(a+b)S}\sum_{\mathbf P\in\mathcal F}q^{A(\mathbf P)}.
\]
For the second, the exponent \(i^2+j^2-ij\) differs from the north-step single-path exponent \(-(a+i)(b+j)\) by the separable exponent \(i^2+bi+ab+j^2+aj\). The second determinant is therefore
\[
 q^{2U+(a+b)S+cab}\sum_{\mathbf P\in\mathcal F}q^{-A(\mathbf P)}.
\]
The determinant interpretation uses edge weights only; the separable monomials are factored from rows or columns before applying LGV.

## A specific weight-preserving bijection

In a family in \(\mathcal F\), the first \(i\) steps of \(P_i\) are forced north. Inductively, \(P_{i-1}\) occupies its first column from height 0 through height \(i-1\), so crossing into that column sooner would cause a collision. Likewise the final \(i\) steps are forced east: reverse each path, apply \((x,y)\mapsto(-y,-x)\), and use the same initial-step argument with \(a\) and \(b\) swapped. Remove the forced steps and translate the retained middle path by \((i,-i)\). It goes from \((-a,0)\) to \((0,b)\). Let \(h_{i,r}\) be its height at its \(r\)-th east step, \(1\le r\le a\).

These heights range from 0 to \(b\) and are weakly increasing in \(r\) by monotonicity of the path. For successive original paths \(P_i,P_{i+1}\), compare their vertical segments at the common column just before the \(r\)-th original east step of \(P_i\). The top of \(P_i\)'s segment is \(i+h_{i,r}\); the bottom of \(P_{i+1}\)'s segment is \(i+1+h_{i+1,r}\), since it has just completed its \(r\)-th east step. Thus nonintersection in the middle is equivalent to \(h_{i,r}\le h_{i+1,r}\). At the remaining shared columns, the latter path has already taken a forced final east step at its strictly higher final height, so no extra constraint occurs. Adjacent-path order implies all-pair disjointness, because all indices between two paths also meet any common column. Conversely these inequalities determine a unique family by reconstructing each middle path from its east-step heights then restoring the forced parts. This includes zero side lengths, interpreting an empty height array as the single compatible family.

Set \(V=\sum_{i,r}h_{i,r}\), the volume of the corresponding \(a\times c\) height array of bound \(b\), equivalently a boxed plane partition (in weakly increasing convention). The \(a\) middle east steps on \(P_i\) add \(ia+\sum_r h_{i,r}\), and its final \(i\) forced east steps add \(i(b+i)\). It follows that \(A(\mathbf P)=(a+b)S+U+V\). Thus the two determinant weights for this family are respectively \(q^{U+V}\) and \(q^{U+abc-V}\). The explicit involution
\[
 h_{i,r}\longmapsto b-h_{c-1-i,\,a+1-r}
\]
preserves weakly increasing order and replaces \(V\) by \(abc-V\). It preserves each family's weight from the first model to the second. This is the desired conceptual proof, with no determinant product evaluation or algebraic determinant identities beyond weighted LGV.
