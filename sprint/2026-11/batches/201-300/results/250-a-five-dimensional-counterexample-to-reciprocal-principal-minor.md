# A five-dimensional counterexample to reciprocal principal-minor diagonal conjugacy

**Source:** [Original problem](https://arxiv.org/abs/1606.07729).

**Complete**, November 28, 2026. [Jiro's April 2016 MathOverflow conjecture 235344](https://mathoverflow.net/questions/235344/conjecture-on-matrix-with-reciprocal-principal-minors) asks whether an invertible irreducible real matrix \(A\) with all corresponding principal minors equal to those of \(A^{-1}\) must be diagonally similar to \(A^{-1}\), perhaps after transposition. The answer is no, already in order five, and five is minimal. The root proposed a valid size-six construction; the smaller construction and minimality argument are below.

**Important same-source history.** Sebastian Jiro Schlecht and Emanuel A. P. Habets, [On Lossless Feedback Delay Networks, arXiv:1606.07729v1](https://arxiv.org/pdf/1606.07729), Theorem 7 and Appendix B, explicitly assert and purport to prove the complex statement with conjugation, which restricts to this exact real conjecture. Schlecht's [2017 dissertation](https://theses.eurasip.org/wp-content/uploads/sebastian-jiro-schlecht-feedback-delay-networks-in-artificial-reverberation-and-reverberation-enhancement.pdf), Theorem 10 and Appendix 4.B, repeats it. The induction from size four assumes that corresponding principal restrictions of \(A\) and \(A^{-1}\) remain inverse pairs; in general they do not. This exact theorem is contradicted by the matrix below, even if complex diagonal similarities are allowed. This is not a counterexample to the stronger-hypothesis claim about matrices lossless for all choices of delays: the witness only has self-inversive principal minors. The original MO page has no visible answer; two comments are collapsed. Exact title, identifier, related principal-minor-equivalence, signal-processing, and counterexample catalog searches so far found no earlier valid counterexample or erratum, but not an exhaustive priority claim. The related 2015 MO221337 asks only for the rank-one-block condition; its known 4×4 example is orthogonal and is not a counterexample here.

## 1. Explicit rational counterexample

Take the following two matrices:
\[
 A=\frac1{15}\begin{pmatrix}
 6&-12&3&3&3\\
 -3&6&6&6&6\\
 10&5&-20&-5&25\\
 10&5&25&10&-35\\
 10&5&-5&-5&10
 \end{pmatrix},\qquad
 B=\frac1{15}\begin{pmatrix}
 6&-3&6&6&6\\
 -12&6&3&3&3\\
 5&10&-20&-5&25\\
 5&10&25&10&-35\\
 5&10&-5&-5&10
 \end{pmatrix}.
\]
All entries of \(A\) are nonzero, so it is irreducible under the source's definition. Here is a block certificate for inverse and all minors. Put \(p=(1,2)^\mathsf T,\ v=(2,1)^\mathsf T,\ p_\perp=(-2,1)^\mathsf T,\ v_\perp=(-1,2)^\mathsf T\), \(u=\mathbf1_3/3,\ q=\mathbf1_3/5\), and
\[
 M=p_\perp v_\perp^\mathsf T/5,\qquad
 Q=I_3-2(1,-1,0)^\mathsf T(1,0,-1),\qquad
 N=Q-J_3/3.
\]
Then \(A=\begin{pmatrix}M&pq^\mathsf T\\uv^\mathsf T&N\end{pmatrix}\) and \(B=\begin{pmatrix}M^\mathsf T&vq^\mathsf T\\up^\mathsf T&N\end{pmatrix}\). The rank-one term defining \(Q\) uses vectors of scalar product 1, so \(Q^2=I\). Both vectors have sum zero, so \(Q\) commutes with the centered projection and fixes constants on the left and right. Thus \(Nu=0,\ q^\mathsf TN=0,\ N^2=I_3-J_3/3\). Also \(Mv=0,\ M^\mathsf T p=0,\ M M^\mathsf T=I_2-pp^\mathsf T/5\) and \(q^\mathsf Tu=1/5,\ v^\mathsf Tv=5\). These identities give \(AB=I_5\) by multiplication, hence \(B=A^{-1}\).

A cut transpose of the first block preserves every principal minor. For any chosen indices on both sides, with all blocks/vectors restricted accordingly, the determinant identity is
\[
 \det\begin{pmatrix}M&p q^\mathsf T\\u v^\mathsf T&N\end{pmatrix}
 =\det M\det N
 -(v^\mathsf T\operatorname{adj}(M)p)
   (q^\mathsf T\operatorname{adj}(N)u).
\]
This follows by the Schur complement and the rank-one determinant formula when \(M\) is invertible, and polynomial continuation handles singular \(M\). Transposing \(M\) and swapping \(p,v\) preserves both factors in this expression. If one side is empty, ordinary transpose or no change suffices. So \(A\) and \(A^{-1}\) have equal corresponding minors for every index subset.

To exclude diagonal similarities, suppose \(B=D^{-1}AD\). The top-right block forces all three second-block diagonal entries \(d_j\) to agree, and first-block entries proportional to \(p_i/v_i\). Thus \(d_2/d_1=4\). But \(B_{12}/A_{12}=1/4\), impossible. If \(B=D^{-1}A^\mathsf TD\), the top-right block \(vu^\mathsf T\) of \(A^\mathsf T\) and \(vq^\mathsf T\) of \(B\) instead force all diagonal entries to be constant within each block, since \(q\) is proportional to \(u\). Then its second diagonal block would require \(N^\mathsf T=N\), which is false. The arguments allow complex nonzero diagonal entries as well.

A short exact independent replay with SymPy is below (also available as [Python](../replay/250/replay-1.py)):
~~~python
from itertools import combinations
from sympy import Matrix, eye
V = Matrix([[6,-12,3,3,3],[-3,6,6,6,6],[10,5,-20,-5,25],
            [10,5,25,10,-35],[10,5,-5,-5,10]])
W = Matrix([[6,-3,6,6,6],[-12,6,3,3,3],[5,10,-20,-5,25],
            [5,10,25,10,-35],[5,10,-5,-5,10]])
assert V*W == 225*eye(5)
assert all(V.extract(s,s).det() == W.extract(s,s).det()
           for k in range(6) for s in combinations(range(5),k))
assert all(x != 0 for x in V)
~~~

## 2. Why size four cannot fail

Call matrices diagonally equivalent when one is diagonally similar to the other or to its transpose. The equivalence of principal minors is abbreviated PME. For sizes two and three, Hartfiel–Loewy already proved irreducible PME implies diagonal equivalence; size one is immediate. We use [Chatterjee–Ghosh–Gurjar–Raj, arXiv:2410.01961v1](https://arxiv.org/html/2410.01961v1), Lemma 3.1, Lemma 2.15 and Claim 4.1, to reduce every size-four irreducible PME pair to either diagonal equivalence or a single cut transpose followed by diagonal equivalence. Indeed, Claim 4.1 supplies a common diagonal shift such that both adjugates are dense; PME persists under common diagonal shifts and adjugation, and the dense size-four classification is Lemma 3.1. Lemma 2.15 transports the same empty or one-cut sequence back. The version on arXiv correctly states “DE” in Lemma 3.1. An invertible \(A\) is irreducible iff \(A^{-1}\) is, because the inverse of an invertible block-upper-triangular matrix is block-upper-triangular with the same zero block.

Assume now \(A\) is an irreducible size-four PME matrix with its own inverse, in the one-cut case. Relabel the cut sides as two-by-two blocks, and denote the cut transpose by \(C\):
\[
 A=\begin{pmatrix}M&pq^\mathsf T\\uv^\mathsf T&N\end{pmatrix},
 \qquad C=\begin{pmatrix}M^\mathsf T&vq^\mathsf T\\up^\mathsf T&N\end{pmatrix}.
\]
The four displayed factor vectors are nonzero because each off-diagonal block has rank one (rank zero would violate irreducibility). The full transpose of \(C\) is the cut transpose using the opposite side, with these factor choices. Thus we can assume \(A^{-1}=D^{-1}CD\) with \(D=\operatorname{diag}(D_1,D_2)\) invertible diagonal (choose the other block as first if needed). From the top-right equation of \(CDA=D\), there is a scalar \(\lambda\) with
\[
 M^\mathsf T D_1 p=-\lambda v,\qquad q^\mathsf T D_2N=\lambda q^\mathsf T.
\]
The bottom-left equation then gives \(ND_2u=\lambda u\). Put \(K=D_2N,\ r=D_2u\). Thus \(K-\lambda I\) has right kernel containing the nonzero \(r\), and its image lies in the kernel of the nonzero \(q^\mathsf T\). In dimension two this gives
\[
 K-\lambda I=c\,(q_2,-q_1)^\mathsf T(r_2,-r_1)
\]
for some \(c\), including zero. Reading its two off-diagonal entries and using \(r_i=(D_2)_{ii}u_i\) gives \(N_{12}=-c u_1q_2,\ N_{21}=-c u_2q_1\).

No coordinate \(q_i\) can vanish: the associated second-block column would then have all off-diagonal entries zero, both across the cut and inside \(N\), contradicting irreducibility. Likewise no \(u_i\) can vanish by the corresponding row argument. Now let \(E=\operatorname{diag}(1,1,q_1/u_1,q_2/u_2)\). The off-diagonal identities for \(N\) imply \(E_2^{-1}N^\mathsf T E_2=N\), and the rank-one cross blocks give \(E^{-1}A^\mathsf TE=C\). Since \(C\) is diagonally similar to \(A^{-1}\), size four satisfies the original conjecture. Combined with the five-by-five witness this proves optimality.

## Additional audit of the published assertion and scope

Exact arithmetic replay verified all 32 principal minors, \(AB=I\), and \(\det A=1\). The corresponding principal restrictions of \(A,B\) omitting their first row and column both have determinant \(2/5\), so they cannot be inverse to each other. This concretely exhibits why the induction in arXiv:1606.07729 Appendix B and the dissertation Appendix 4.B cannot proceed by deleting a row and column. Their hypotheses on the whole pair do not descend to an inverse pair.

The IEEE article is bibliographically verified at DOI [10.1109/TSP.2016.2637323](https://ieeexplore.ieee.org/document/7778213), but the publisher page does not expose the final text to this web view; theorem numbers and wording above are verified from the public arXiv version and dissertation. Exact erratum searches found none.

The witness is not unilossless, and does not by itself refute the stronger-hypothesis headline theorem. For example with delays \((1,1,5,1,1)\),
\[
 \det(\operatorname{diag}(z,z,z^5,z,z)-A)
 =\frac{(z-1)(z+1)^2}{15}
  (15z^6-47z^5+65z^4-67z^3+65z^2-47z+15).
\]
The degree-six factor is \(-1\) at \(z=1\) and tends to \(+\infty\) on the positive real axis, so it has a real root \(>1\). All equal delays give a unit-modulus spectrum, illustrating that the stronger condition must really quantify across delays.
