# Cigler's shifted Catalan Hankel ratios at a cube root of unity

**Source:** [Original problem](https://mathoverflow.net/questions/413261/hankel-determinants-for-q-catalan-numbers-where-q-is-a-root-of-unity).

Status (Nov 28, 2026): complete for order 3, including the explicitly missing ratio. Source is Johann Cigler's [MathOverflow 413261](https://mathoverflow.net/questions/413261/hankel-determinants-for-q-catalan-numbers-where-q-is-a-root-of-unity), January 2022, lines 28–51. Martin Rubey's sole answer gives generic-q, fixed-small-shift guesses, not the cubic evaluation for arbitrary k. Cigler himself gives the k=1 specialization in a comment. Exact URL/title and searches for cubic/root-of-unity shifted q-Catalan Hankel evaluations found no exact later formula; adjacent ordinary Catalan-power determinant results are different. No claim of exhaustive priority.

Let \(c_0(q)=1,\ c_{m+1}(q)=\sum_{j=0}^m q^j c_j(q)c_{m-j}(q)\), with \(d_s(N,q)=\det(c_{s+i+j}(q))_{0\le i,j<N}\) and empty determinant 1. Let \(\rho\) be either primitive cube root of unity, \(n\ge0,\ k\ge0\), and set
\[
 {\cal B}_k(n)=\frac{\binom{2n+2k}{k}}{\binom{2k}{k}},\qquad
 F_k(n;\rho)=\sum_{\ell=0}^k\binom{k}{\ell}\rho^\ell
                \frac{(2n)_\ell}{(2n+k+1)_\ell}
  ={}_2F_1(-k,2n;2n+k+1;-\rho).
\]
Rising factorials have \((a)_0=1\). Then the complete cubic answer is
\[
 \frac{d_{3k}(3n,\rho)}{d_{3k-1}(3n,\rho)}
  ={\cal B}_k(n)\frac{F_k(n;\rho)}{F_{k-1}(n;\rho)}\qquad(k\ge1),
 \qquad
 \frac{d_{3k+j}(3n,\rho)}{d_{3k+j-1}(3n,\rho)}
  ={\cal B}_k(n)\qquad(j=1,2).
\]
Every denominator is nonzero. For \(k=1\) the first formula is \(1+n(1+\rho)\), matching Cigler's comment for the upper-half-plane choice. The proof provides each determinant separately as a product times a single terminating sum.

## 1. Orthogonal polynomials and the jet minor

Over \(\mathbb Q(\rho)\), let \(a_h=\rho^{h-1}\) for \(h\ge1\) and set \(J e_h=e_{h+1}+a_h e_{h-1}\) on the formal basis \(e_0,e_1,\ldots\), omitting the second term at height 0. Set \(R_0=1,\ R_1=x,\ R_{h+1}=xR_h-a_hR_{h-1}\), so \(R_h(J)e_0=e_h\) by induction. For the moment functional \({\cal L}_x[f]=[e_0]f(J)e_0\), moving from height \(j\) to 0 in fewer than \(j\) steps is impossible. Therefore \({\cal L}_x[R_iR_j]=0\) for \(i<j\), and \({\cal L}_x[R_j^2]=a_1\cdots a_j\) from the single all-down path and monicity. Symmetry covers \(i>j\). The even moments are weighted Dyck walks. The first-return decomposition of a nonempty walk gives \(C(t)=1+tC(\rho t)C(t)\) for \(C(t)=\sum {\cal L}_x[x^{2j}]t^j\), since the inner walk's weight is multiplied by \(\rho\) per down-step when elevated by one. Thus \({\cal L}_x[x^{2j}]=c_j(\rho)\). Write \(y=x^2\), \(p_j(y)=R_{2j}(x)\) and \({\cal L}[f(y)]={\cal L}_x[f(x^2)]\). The \(p_j\) are monic orthogonal and \(h_j={\cal L}[p_j^2]=\rho^{j(2j-1)}\ne0\).

For \(N,s\ge0\), form a square matrix with columns \(1,y,\ldots,y^{N+s-1}\), first \(s\) rows the functionals \([y^i]\), and last \(N\) rows \({\cal L}[y^i\cdot]\). Its determinant in this monomial basis is \(d_s(N,\rho)\). The monic change to columns \(p_0,\ldots,p_{N+s-1}\) preserves the determinant. The last \(N\) rows vanish on the final \(s\) columns and their leading \(N\)-square is triangular with diagonal \(h_i\). Swapping column blocks yields
\[
 d_s(N,\rho)=(-1)^{Ns}d_0(N,\rho)\det([y^i]p_{N+j}(y))_{0\le i,j<s},
 \qquad d_0(N,\rho)=\prod_{i=0}^{N-1}h_i
 =\rho^{N(N-1)(4N-5)/6}.
\]

## 2. Cubic monodromy and block factorization

Let \(S_{-1}=0,\ S_0=1,\ S_{j+1}(X)=XS_j(X)-S_{j-1}(X)\). The 3-step transfer product of \(\begin{pmatrix}x&-a_h\\1&0\end{pmatrix}\) has trace \(x^3-(1+\rho+\rho^2)x=x^3\) and determinant 1. The trace is the same in any phase, either by cyclicity or direct multiplication. Extend to initial index 0 with \(R_{-1}=0\) and \(a_0=\rho^{-1}\). The powers of each phase's product obey the two-step companion recurrence by Cayley–Hamilton. Initial terms \(R_3=x^3+\rho^2x,\ R_4=x^4+\rho^2,\ R_5=(x^2-1)x^3\) then give
\[
 R_{3j}=S_j(X)+\rho^2xS_{j-1}(X),\quad
 R_{3j+1}=xS_j(X)+\rho^2S_{j-1}(X),\quad
 R_{3j+2}=(x^2-1)S_j(X),\qquad X=x^3.
\]
Define \(A_j(X^2)=S_{2j}(X)\), \(X B_j(X^2)=S_{2j+1}(X)\), \(B_{-1}=0\), and \(E_j=B_j-\rho B_{j-1}\). At \(z=y^3\) the three consecutive polynomials are
\[
 p_{3j}=A_j(z)+\rho^2 y^2B_{j-1}(z),\quad
 p_{3j+1}=(y-1)A_j(z),\quad
 p_{3j+2}=\rho^2A_j(z)+y^2 B_j(z).
\]
In each full triple replace the third column by \(p_{3j+2}-\rho^2 p_{3j}=y^2 E_j(z)\). In each triple with two or more columns replace the second by \(p_{3j+1}+p_{3j}=yA_j(z)+\rho^2y^2B_{j-1}(z)\). Group rows and columns by residue modulo 3, preserving order within groups: the two grouping permutations have the same sign, so their total sign is positive. The result is block lower triangular, with blocks the consecutive initial jets of \(A,A,E\).

For a sequence \(U_j\), write \(J_t(U)=\det([z^i]U_{n+j})_{0\le i,j<t}\), \(J_0(U)=1\). For the four shifts \(s=3k-1,3k,3k+1,3k+2\) the jet determinant in Section 1 is, respectively,
\[
 J_k(A)^2J_{k-1}(E),\quad
 J_k(A)^2J_k(E),\quad
 J_{k+1}(A)J_k(A)J_k(E),\quad
 J_{k+1}(A)^2J_k(E).
\]
The first formula uses \(k\ge1\); the rest include \(k=0\).

## 3. Explicit jets and the single sum

The recurrence for \(S_j\) gives \([z^i]A_j=(-1)^{j-i}\binom{j+i}{2i}\) and \([z^i]B_j=(-1)^{j-i}\binom{j+i+1}{2i+1}\), interpreting impossible degrees as zero. For \(A\), the binomial coefficient is a polynomial in \(u=(j+1/2)^2\) of degree \(i\) and leading coefficient \(1/(2i)!\): its linear factors are \(u-(h-1/2)^2\), \(1\le h\le i\). For \(B\), with \(v=j+1\),
\[
 \binom{j+i+1}{2i+1}=
        \frac{v\prod_{h=1}^i(v^2-h^2)}{(2i+1)!}.
\]
Thus the signed consecutive jet determinants for \(A,B\) are Vandermonde products, with sign \((-1)^{nt}\) in each at size \(t\). Their consecutive unsigned product ratios are
\[
 \frac{|J_{k+1}(A)|}{|J_k(A)|}=
 \frac{k!\,(2n+k+1)_k}{(2k)!}={\cal B}_k(n),\qquad
 \frac{|J_k(B)|}{|J_{k-1}(B)|}=
 \frac{(n+k)(k-1)!\,(2n+k+1)_{k-1}}{(2k-1)!}={\cal B}_k(n).
\]
Here \(A,B\) have real integer coefficients, so unsigned is literal and can equivalently mean removing the sign \((-1)^{nt}\).

Expand \(J_k(E)\) by deciding in each column between \(B_{n+j}\) and \(-\rho B_{n+j-1}\). A shifted choice immediately after an unshifted choice duplicates a column. Thus only an initial shifted prefix survives. For length \(\ell\) exactly the \(B\) degree \(n+\ell-1\) is omitted from \(n-1,\ldots,n+k-1\). Relative to the unshifted minor, the sign is \((-1)^\ell\), canceling the sign from \((-\rho)^\ell\). For \(n>0\), using \(v_j=n+j,\ 0\le j\le k\), the ratio of unsigned minors is
\[
 \frac{v_0}{v_\ell}\frac{\prod_{j=1}^k(v_j^2-v_0^2)}
          {\prod_{j<\ell}(v_\ell^2-v_j^2)
           \prod_{j>\ell}(v_j^2-v_\ell^2)}
 =\binom{k}{\ell}\frac{(2n)_\ell}{(2n+k+1)_\ell}.
\]
For \(n=0\), all nonempty prefixes contain \(B_{-1}=0\), consistent with the same formula. Hence \(J_k(E)=J_k(B)F_k(n;\rho)\). Substituting into Section 2 proves the advertised quotients, because \((-1)^n\) from each single new jet block cancels \((-1)^{3n}\) from Section 1.

## 4. Nonvanishing

For \(n=0\), \(F_k=1\). Let \(n>0,\ a=2n\), and \(f(z)={}_2F_1(-k,a;a+k+1;z)\). Its differential equation is
\[
 [D(D+a+k)-z(D+a)(D-k)]f=0,\qquad D=z\,d/dz,
\]
which also follows by comparing consecutive polynomial coefficients. For \(G=z^{a/2}f\), substitution yields
\[
 (1-z)(D^2-a(a+2k)/4)G+k(1+z)DG=0.
\]
On \(z=e^{i\theta}\), \(D=-i\,d/d\theta\) and \((1+z)/(1-z)=i\cot(\theta/2)\), so \(g(\theta)=G(e^{i\theta})\) solves the real ODE
\[
 g''-k\cot(\theta/2)g'+a(a+2k)g/4=0,\quad 0<\theta<2\pi.
\]
The real and imaginary parts are linearly independent over \(\mathbb R\); dependence would make \(g\) a constant complex multiple of its conjugate on an open arc, impossible because the former has only strictly positive integer frequencies \(n,\ldots,n+k\) and the latter only strictly negative ones. The Wronskian of independent real solutions never vanishes in the interval, so the two cannot simultaneously vanish. At \(z=1\), the beta integral \(f(1)=\int_0^1t^{a-1}(1-t)^{2k}\,dt/\int_0^1t^{a-1}(1-t)^k\,dt>0\). In particular \(F_k(n;\rho)=f(-\rho)\ne0\).
