# Cigler's shifted Catalan Hankel ratios at a fourth root of unity

**Source:** [Original problem](https://mathoverflow.net/questions/413261/hankel-determinants-for-q-catalan-numbers-where-q-is-a-root-of-unity).

The shifted (q)-Catalan determinants and shared orthogonal-polynomial method are defined in the [companion result](./243-cigler-s-shifted-catalan-hankel-ratios-at-a-cube-root-of-unity.md). This document gives the exact fourth-root identities separately posed in the same source, with a general fixed-order extension.

## 5. Order 4: all the explicitly conjectured quotients

The same source conjectures, with the denominator at shift \(4k-1\) in its \(j=0\) case (the displayed \(4kj-1\) is a manifest indexing typo), that for \(n\ge0\),
\[
 \frac{d_{4k+j}(4n,i)}{d_{4k+j-1}(4n,i)}={\cal B}_k(n)
 \quad(j=1,2,3),\qquad
 \frac{d_{4k}(4n,i)}{d_{4k-1}(4n,i)}
    =\frac{\binom{2n+2k-1}{k}}{\binom{2k-1}{k}}\quad(k\ge1).
\]
These hold for either \(q=i\) or \(q=-i\), and all denominators are nonzero. Use the same \(J,R_h,p_j\) and jet identity as Section 1 with \(\rho\) replaced by \(q\); the determinant factor \((-1)^{Ns}\) is 1 for \(N=4n\).

The four-step transfer has trace \(X=x^4\), determinant \(-1\). For clarity, if its four coefficients are \(a,b,c,d\) in chronological order, the trace is \(x^4-(a+b+c+d)x^2+ac+bd\); at coefficients \(1,q,-1,-q\) this is \(x^4\). With \(T_{-1}=0,T_0=1,T_{j+1}=XT_j+T_{j-1}\), initial terms \(R_4=X-qy-1\) and \(R_6=(y-1)X+1\), where \(y=x^2\), give
\[
 R_{4j}=T_j(X)-(1+qy)T_{j-1}(X),\qquad
 R_{4j+2}=(y-1)T_j(X)+T_{j-1}(X).
\]
Let \(z=y^4=X^2\), \(A_j(z)=T_{2j}(X)\), \(XB_j(z)=T_{2j+1}(X)\), \(B_{-1}=0\). Here \(B_j-B_{j-1}=A_j\) by the recurrence. For each fixed \(j\), denote \(P_r=p_{4j+r}(y)\). The four polynomials are
\[
\begin{aligned}
 P_0&=A_j-(1+qy)y^2B_{j-1},\\
 P_1&=(y-1)A_j+y^2B_{j-1},\\
 P_2&=y^2B_j-(1+qy)A_j,\\
 P_3&=(y-1)y^2B_j+A_j.
\end{aligned}
\]
Leave \(Q_0=P_0\), then take \(Q_1=P_1+Q_0\), \(Q_2=P_2+Q_0+qQ_1\), \(Q_3=P_3-Q_0+Q_2\). These operations also work for every initial partial block and preserve determinant. They give
\[
 Q_1=yA_j-qy^3B_{j-1},\qquad
 Q_2=y^2A_j+(1-q)y^3B_{j-1},\qquad
 Q_3=y^3(B_j+B_{j-1}).
\]
So grouping both rows and columns by residue modulo four gives a block lower triangular matrix with diagonal jets \(A,A,A,E\), now with \(E_j=B_j+B_{j-1}\). Consecutive jet determinants for \(A,B\) are exactly the unsigned products from Section 3, since the coefficients for \(T_j\) have the same binomials without the alternating signs. Replace \(E\)'s last jet block by the same Vandermonde expansion; with no sign change in shifted minors, its factor relative to \(B\) is \(F_k(n;1)\). At \(n>0\) the beta integral yields
\[
 F_k(n;1)=\frac{\int_0^1 t^{2n-1}(1-t^2)^k\,dt}
                  {\int_0^1 t^{2n-1}(1-t)^k\,dt}
           =\frac{B(n,k+1)}{2B(2n,k+1)}
           =\frac{(2n)_{k+1}}{2(n)_{k+1}}.
\]
For \(n=0\) its defining sum is 1. Thus the first three residue ratios increase one \(A\) block and equal \({\cal B}_k(n)\); the final residue ratio increases the \(E\) block and equals \({\cal B}_k(n)(2n+k)/(n+k)\), exactly the stated shifted binomial ratio. Positivity of the products and beta factor gives nonvanishing. The same priority scan as for order 3 did not find an exact order-four proof.

## 6. Arbitrary primitive order: an exact fixed-order matrix formula

This directly answers the general-order part in an explicit fixed-size sense: for every primitive order \(m\), all specialized determinants of size \(mn\) can be written using terminating scalar sums and determinants/inverses of size at most \(m\), independent of both \(n\) and the shift. The first \(\lceil m/2\rceil\) nonzero shift residues have the simple universal binomial quotient whenever defined. The formula does not assert that all arbitrary-order denominators are nonzero, or that every remaining residue has a scalar product evaluation.

Let \(q\) have exact order \(m\ge1\), \(\delta=(-1)^{m-1}\), \(a_h=q^{h-1}\) for all integer \(h\), and \(X=x^m,\ y=x^2,\ z=y^m=X^2\). Use the \(R_h\) recurrence of Section 1, extending to all negative indices by solving backward from \(R_0=1,R_{-1}=0\). The monodromy has determinant \(\prod_{h=0}^{m-1}a_h=\delta\) and trace \(X\). Indeed, trace expansion gives the sum over circular nonadjacent choices \(S\) of transition weights \(\prod_{h\in S}(-a_h)\), times \(x^{m-2|S|}\): an excursion from state 0 to 1 forces immediate return to 0, so it occupies a two-step interval, whereas each other position uses the \(x\) self-transition. Rotation of such a size-\(t\) sum multiplies it by \(q^t\); therefore all \(1\le t\le\lfloor m/2\rfloor\) terms vanish by primitivity. This includes \(m=2\), where the two ordinary single-position choices are valid, and \(m=1\), where there is only the leading term.

Use \(S_{-1}=0,S_0=1,S_{j+1}=XS_j-\delta S_{j-1}\), \(A_j(z)=S_{2j}(X)\) and \(X B_j(z)=S_{2j+1}(X)\), \(B_{-1}=0\). Cayley–Hamilton in every phase gives \(R_{h+m}-X R_h=-\delta R_{h-m}\) for all \(h\), hence
\[
 p_{mn+r}(y)=A_n(z)p_r(y)+B_{n-1}(z)D_r(y),\qquad
 D_r(y)=-\delta x^m R_{2r-m}(x),\quad 0\le r<m.
\]
For positive indices the degree of \(R_h\) is \(h\); for negative \(-s\) with \(s\ge2\) its degree is at most \(s-2\) by the backward recurrence, and \(R_{-1}=0\). Parity holds for all indices. Thus each \(D_r(y)\) has degree \(<m\) and is divisible by \(y^{\lceil m/2\rceil}\).

In the \(m\)-dimensional vector space of polynomials of degree \(<m\), define the linear map \(\mathsf D:p_r\mapsto D_r\); denote its matrix in the increasing monomial basis by \(D\). The first \(\lceil m/2\rceil\) rows of \(D\) vanish. This matrix is computed once from \(m,q\) alone. Inside each consecutive column block, use the monic triangular change from \(p_r\) to \(y^r\) in this base-index factor. Thus the columns become \(A_{n+t}(z)y^r+B_{n+t-1}(z)\mathsf D(y^r)\) for block \(t\ge0\). The change preserves determinant even in an incomplete final block. In the natural row/column order, the \((i,t)\) block of order \(m\) of full jets is
\[
 K_{it}=[z^i]A_{n+t}\,I+[z^i]B_{n+t-1}\,D.
\]
For shift \(s=mk+j,\ 0\le j<m\), take the first \(k\) full block rows and columns and the first \(j\) coordinates of the next block on each side.

Define the scalar polynomial
\[
 E_k(\lambda)=J_k(B)\,F_k(n;-1-\delta\lambda).
\]
Here \(F_k(n;w)\) is Section 3's sum with \(w\) replacing \(\rho\), and
\[
 J_k(B)=(-\delta)^{nk}\,
 \frac{\prod_{t=1}^k(n+t)\prod_{1\le u<v\le k}((n+v)^2-(n+u)^2)}
      {\prod_{i=0}^{k-1}(2i+1)!}.
\]
Indeed, \(A_t=B_t+\delta B_{t-1}\), and for \(S_{j+1}=XS_j-\delta S_{j-1}\) the same binomial coefficients in Section 3 carry sign \((-\delta)^{t-i}\). Expanding the shifted-prefix choices in the jets of \(A_t+\lambda B_{t-1}=B_t+(\delta+\lambda)B_{t-1}\) therefore yields exactly \(E_k(\lambda)\), as each previous-index sign is \(-\delta\).

The normalized jet factor from Section 1 is
\[
 \boxed{\quad
 \det E_k(D)\;
 \det\left(\left[E_{k+1}(D)E_k(D)^{-1}\right]_{[j],[j]}\right),
 \quad [j]=\{0,\ldots,j-1\}.
 \quad}
\]
The empty minor is 1. Multiply by \((-1)^{mns}d_0(mn,q)\) to recover \(d_s(mn,q)\). At a singular \(E_k(D)\), interpret the boxed product by replacing \(D\) everywhere by \(D+uI\) and evaluating the polynomial continuation at \(u=0\). It is polynomial in \(u\), since it equals the original jet determinant for generic \(u\). This continuation is well-defined: \(E_k\) is a nonzero polynomial, as \(E_k(0)=J_k(A)\ne0\), using the \(A\) Vandermonde and its appropriate signs.

To verify the box, first triangularize \(D\) over \(\mathbb C\) and group coordinates: the full \(km\)-square has one scalar \(k\)-square for each eigenvalue, and its determinant is \(\det E_k(D)\). Next, if \(E_k(D)\) is nonsingular, the first \(k\) full blocks are invertible. The scalar polynomial blocks belong to the commutative algebra generated by \(D\). The Schur complement when adding a full block is thus \(E_{k+1}(D)E_k(D)^{-1}\), by the determinant/adjugate identities over that commutative algebra, or by evaluating the scalar Schur-complement identity where defined. Taking only the first \(j\) coordinates of the added block restricts that Schur complement to its leading principal \(j\)-square. This proves the assertion, including the continuation.

For the first \(j\le\lceil m/2\rceil\) added coordinates, the top \(j\) rows of \(D\) vanish. Directly at the level of the jets, each newly added coordinate then multiplies its \(A\)-jet factor by \(J_{k+1}(A)/J_k(A)=(-\delta)^n{\cal B}_k(n)\), independent of the other blocks. The shift sign \((-1)^{mn}\) cancels \((-\delta)^n\). Equivalently the first \(j\) rows of the polynomial functional calculus for \(D\) are the corresponding rows of that polynomial evaluated at zero times the identity. This proves the universal binomial quotients whenever defined. The general matrix expression is stronger than merely computing each original Hankel determinant and may be specialized even where a given quotient is undefined.
