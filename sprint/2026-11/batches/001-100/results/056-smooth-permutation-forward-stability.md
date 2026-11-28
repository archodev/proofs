# Exact forward-stability slope of smooth permutations

**Primary source:** [original statement](https://arxiv.org/html/2604.02964v2#S7.SS2).

**Scope:** Conj. 7.8(a): correct smooth-class mean slope ≈1.390264428665, as an exact root/reward expression.

**Source and result.** A. Hardt, R. Hodges and H. Yin, [*The record statistic and forward stability of Schubert products*, arXiv:2604.02964v2, §7.2](https://arxiv.org/html/2604.02964v2#S7.SS2), Conjecture 7.8(a), asserts that for independent uniform \(u,v\) in the smooth class \(\operatorname{Sm}_n=\operatorname{Av}_n(3412,4231)\), \(\mathbb E\operatorname{FS}(u,v)=c_{\rm sm}n+o(n)\) with \(c_{\rm sm}\in[1.35,1.40]\). We prove the conjecture and identify its constant:
\[
c_{\rm sm}=2-2\,\frac{r_0(2-2r_0+3r_0^2)}{4-8r_0+6r_0^2}
=1.390264428665\ldots,
\qquad 1-4r_0+4r_0^2-2r_0^3=0,\quad 0<r_0<\tfrac12.
\]
In fact \(\operatorname{FS}(u,v)/n\to c_{\rm sm}\) in probability. We use Bousquet–Mélou and Butler's classical recursive decomposition and refine it by the record statistic, then use direct-sum renewal to control all prefixes. Targeted searches have not found a prior solution of this exact limit or a prior record-marked generating function for this class; no priority assertion.

## 1. Count smooth permutations by records

Let \(A(x,q)=\sum_{\pi\in\operatorname{Sm}}x^{|\pi|}q^{R(\pi)}\) include the empty permutation, where \(R(\pi)\) is the number of left-to-right maxima. Complement the values of \(\pi\); the resulting class is \(\mathcal C=\operatorname{Av}(1324,2143)\) and the statistic becomes the number of left-to-right minima. This is the convention called smooth in [Bousquet–Mélou and Butler, *Forest-like permutations*, §§3.1–3.2](https://arxiv.org/abs/math/0603617) ([readable full text](https://sites.math.washington.edu/~billey/classes/schubert.library/bousquet-melou.butler.forestlike.pdf)), abbreviated BMB.

For a nonempty \(\sigma\in\mathcal C\), let \(a(\sigma)\) be the length of its final increasing run and \(m(\sigma)\) its number of right-to-left minima. Always \(a\le m\), and \(a=m\) exactly if the global minimum belongs to the final increasing run: all positions of the final run are right-to-left minima, and the global minimum is always a right-to-left minimum. Let \(S(v)=S(x,v,q)\) count nonempty \(\mathcal C\) by length \(x\), final-run length \(v\), and left-to-right minima \(q\). Let \(T(v)\) count its \(a=m\) subclass with the same weights. Write \(S_1=S(1)\), \(T_1=T(1)\), and \(S'_1=\partial_v S(v)|_{v=1}\), so \(A=1+S_1\).

BMB Propositions 9–10 have two disjoint cases. If the global minimum of the output is at the very end, remove it and standardize; the result is an arbitrary smaller smooth word, possibly empty. Otherwise there is a unique triple \((\tau,\sigma,k)\), with \(\sigma\) a nonempty smooth word, \(\tau\) a nonempty rooted tree-like word (its first letter is 1), and \(k=m(\sigma)\) or \(1\le k\le a(\sigma)\). To recover the output, raise the letters of \(\sigma\) by \(|\tau|\), insert 1 immediately before its \(k\)-th right-to-left minimum counted from right to left, then append \(\tau\) with its initial 1 removed. All these choices are permitted by BMB. If the insertion is immediately before the old global minimum, the old minimum is the only old left-to-right minimum lost, and the newly inserted 1 replaces it, so the record count is unchanged. If the insertion is any other allowed one, it follows the old global minimum (an old right-to-left minimum other than the global one is necessarily to its right), so every old left-to-right minimum remains and the new 1 contributes one. The appended tail never contributes a minimum.

Let \(\bar R(x,v)\) be BMB's unmarked generating function for rooted tree-like words by length and final ascent. The term accounting for those \(\tau\) of size at least 2, weighted by the final ascent in the output, is
\[
Q(v)=\bar R(x,v)-\frac{xv(1-x)}{1-xv}.
\]
Indeed, a \(\tau\) that is not fully increasing of size at least 2 gives the same final ascent as \(\tau\); a fully increasing \(\tau\) of size \(j\ge2\) gives ascent length \(j-1\). Thus remove \(xv/(1-xv)\) and add \(x^2v/(1-xv)\) to \(\bar R(x,v)\). When \(|\tau|\ge2\), the output is not in \(T\), since the global 1 precedes a nonempty last portion of raised \(\sigma\), with a descent to the ensuing nonempty smaller tail. By BMB Proposition 11 (rooted final-ascent identity) and Theorem 8 (unmarked rooted count), if \(r=(1-\sqrt{1-4x})/2\) then, writing \(g(v)=xv(1-x)/(1-xv)\),
\[
\bar R(x,v)=g(v)+x\bar R(x,v)+r\bigl(\bar R(x,v)-g(v)\bigr)=\frac{g(v)}{1-r}.
\]
The equality to the quotient solves the displayed linear identity using \(x=r(1-r)\). Consequently
\[
Q(v)=\frac{xvr(1-x)}{(1-xv)(1-r)},\qquad P(v):=\frac{Q(v)}{1-x}=\frac{xvr}{(1-xv)(1-r)}.
\]

By the above cases, the exact marked equations are
\[
\begin{aligned}
T(v)&=xqv(1+S_1)+xqv^2\frac{S(v)-S_1}{v-1}+x(1-q)vT(v),\\
S(v)&=T(v)+x\bigl(S(v)-T(v)\bigr)+Q(v)L,\qquad
L=S_1+q(S'_1-T_1).
\end{aligned}
\]
For the first line: appending a new 1 at the end gives the first contribution; for \(\tau=1\) and \(k\le a\) the output is in \(T\) and its final ascent has length \(k+1\), giving the sum \(\sum_{k=1}^{a}v^{k+1}\). Count each such case initially as gaining one record, then correct the sole overlap \(k=a=m\) on the \(T\) subclass by replacing its \(q\) with 1, giving the last term. For the second line: \(\tau=1\), \(k=m>a\) leaves the record count and the final ascent of \(\sigma\) unchanged and produces a word outside \(T\). For \(|\tau|\ge2\), each \(\sigma\) allows one choice before its global minimum without record gain, and \(a-\mathbf 1_{\sigma\in T}\) choices with gain, giving \(L\). This accounts for every case without double counting.

Putting \(v=1\) gives
\[
(1-x+xq) T_1=xq(1+S_1+S'_1),\qquad S_1=T_1+P(1)L,
\]
and hence \((x+Q(1))L=(1-xq)S_1-xq\). Express \(T(v)=S(v)-P(v)L\) in the first equation and multiply by \(v-1\). The coefficient of \(S(v)\) is the kernel \(v-1-xv(v-1+q)\). Its unique formal zero \(U=1+O(x)\) satisfies
\[
U-1=x\,U(U-1+q).
\]
At \(v=U\) the right side gives \(S_1=U-1+U P(U)L\); here we use \((1-x(1-q)U)(U-1)=xqU^2\). Formal substitution in \(S(v)\) is legitimate since each size coefficient is a polynomial in \(v\); cancellation by \(xqU\) can be done over \(\mathbb Q(q)[[x]]\) and the resulting coefficients remain polynomials in \(q\).
Writing \(B=U P(U)/(x+Q(1))=rU^2/(1-xU)\), solve for \(1+S_1\) to obtain
\[
\boxed{\quad A(x,q)=\frac{U-B}{1-(1-xq)B}
=\frac{U(1-(x+r)U)}{F(x,q)},\quad F(x,q)=1-xU-(1-xq)rU^2.\quad}
\]

## 2. Exact record density from the direct-sum decomposition

Return to \(\operatorname{Sm}=\operatorname{Av}(3412,4231)\), not its complement. Both forbidden patterns are direct-sum indecomposable (none of their proper prefixes is a set of their smallest values), so the class is closed under direct sum. Every permutation decomposes uniquely as a direct sum of indecomposables, and those components of a smooth permutation are smooth by pattern avoidance. Records are additive across components because every letter in each later component exceeds all letters of earlier components. Thus, if \(I(x,q)\) counts nonempty direct-sum indecomposable smooth permutations by size and records, \(A(x,q)=1/(1-I(x,q))\).

At \(q=1\) we have \(U=(1-r)^{-1}\) and therefore
\[
A(x,1)=\frac{1-3r+r^2}{1-4r+4r^2-2r^3},\qquad
I(x,1)=\frac{x(1-2r)}{1-3r+r^2}.
\]
The cubic \(1-4r+4r^2-2r^3\) is strictly decreasing on \([0,\frac12]\) and has a unique zero \(r_0\) there. It lies strictly between \(352/1000\) and \(353/1000\). Let \(\rho=r_0(1-r_0)\). The series \(I(x,1)\) is analytic on a disk of radius strictly larger than \(\rho\): \(r(x)\) has nonnegative Taylor coefficients and is analytic for \(|x|<1/4\), and the smallest modulus of a zero of \(1-3r+r^2\) is \((3-\sqrt5)/2>r_0\); use \(|r(x)|\le r(|x|)\). In particular \(I(\rho,1)=1\), and all exponential and polynomial moments needed below are finite. The bivariate series also converges absolutely and analytically near \((\rho,1)\), as the record count is at most the size (bound absolute weights by those at \(|x|\max(1,|q|)\) with \(q=1\)).

Define a random indecomposable block \(C\) by giving each individual block \(w\) probability \(\rho^{|w|}\), normalized by \(I(\rho,1)=1\). Let \(p=\mathbb E R(C)/\mathbb E|C|\). Writing \(N=U(1-(x+r)U)\) and \(I=1-F/N\), with \(N(\rho,1)\ne0\), gives
\[
p=\frac{I_q(\rho,1)}{\rho I_x(\rho,1)}
=\frac{F_q(\rho,1)}{\rho F_x(\rho,1)}.
\]
For verification, at \(q=1\) implicit differentiation gives \(U_q=xU/(1-2xU)=r/(1-2r)\), and
\[
F_q(\rho,1)=\frac{-r_0^2(2-2r_0+3r_0^2)}{(1-r_0)(1-2r_0)},
\qquad
F_x(\rho,1)=\frac{-4+8r_0-6r_0^2}{(1-r_0)^2(1-2r_0)}.
\]
The second identity differentiates \(F(x,1)=(1-4r+4r^2-2r^3)/(1-r)^2\); the term differentiating the denominator vanishes at the zero \(r_0\). This proves the formula for \(p\) in the opening result. The two test values of the cubic are \(757/1953125>0\) at \(r=352/1000\) and \(-768977/500000000<0\) at \(353/1000\). Bounding numerator and denominator of the positive rational expression for \(p\) termwise on this interval gives
\[
\frac{36645664}{120728375}<p<\frac{196482977}{639808000},
\]
so \(0.30353<p<0.30710\), in particular \(1.35<2-2p<1.40\) and \(p<1/2\).

## 3. Uniform law of large numbers for prefixes and the forward stability maximum

Draw independent copies \(C_1,C_2,\ldots\) of the block \(C\). Let \(E_n\) be the event that the cumulative lengths hit \(n\). Each particular finite sequence of blocks of total length \(n\) is a disjoint way to hit \(n\) and has probability \(\rho^n\). Thus \(\mathbb P(E_n)=\rho^n[x^n]A(x,1)\), and conditional on \(E_n\), their direct sum up to \(n\) is exactly a uniform smooth permutation of length \(n\).

The conditioning probabilities are bounded away from zero. For detail, \(I(x,1)\) is analytic beyond \(\rho\), has nonnegative coefficients, and its first two coefficients are positive (blocks 1 and 21). Then \(I(x,1)=1\) has no roots for \(|x|<\rho\), and its only root on \(|x|=\rho\) is \(\rho\) itself: equality in the triangle bound requires the powers at exponents 1 and 2 to have the same positive-real phase. The root is simple since \(I_x(\rho,1)>0\). By compactness and analyticity there is a disk slightly larger than \(\rho\) with no further roots. Subtract the simple pole of \(A(x,1)=1/(1-I(x,1))\), namely \((\rho I_x(\rho,1))^{-1}(1-x/\rho)^{-1}\); the remainder is analytic on that larger disk. Cauchy's coefficient estimate gives \(\rho^n[x^n]A(x,1)\to(\rho I_x(\rho,1))^{-1}>0\).

Let \(R_w(j)\) be the number of records in the first \(j\) positions. A record inside any block is precisely a record of the infinite direct-sum stream at that position. On the iid stream, by the strong law the sums \(D_k=\sum_{i=1}^k(R(C_i)-p|C_i|)\) satisfy \(D_k/k\to0\) almost surely, hence \(\max_{k\le n}|D_k|/n\to0\). Also \(\max_{k\le n+1}|C_k|/n\to0\) almost surely, by a union bound and Borel–Cantelli using the exponential tail. Any position \(j\le n\) is preceded by at most \(n\) whole blocks and followed at most to the end of its current block. The error within this last incomplete block for \(R_w(j)-pj\) is at most its length. Hence \(n^{-1}\max_{j\le n}|R_w(j)-p j|\to0\) almost surely on the stream. Conditioning on \(E_n\) of probability bounded below preserves convergence in probability. We have proved, for a uniformly random smooth \(w\),
\[
\max_{0\le j\le n}|R_w(j)-pj|=o_{\mathbb P}(n).
\]

Finally use the exact Hardt–Wallach maximum [equation (1.2) in Hardt–Hodges–Yin](https://arxiv.org/html/2604.02964v2#S1.E2): \(\operatorname{FS}(u,v)\) is the maximum of \(\Lambda_i(u)+\Lambda_i(v)+i-1\) over a range containing 1 and contained in \(1,\ldots,n+1\), where \(\Lambda_i\) counts nonrecords from position \(i\) on. All positions beyond \(n\) are records. Uniformly over this range,
\[
\Lambda_i(u)+\Lambda_i(v)+i-1
=2(1-p)n+(2p-1)(i-1)+o_{\mathbb P}(n).
\]
The deterministic affine term is largest at \(i=1\), since \(p<1/2\). The uniform error therefore implies that \(\operatorname{FS}(u,v)/n\to2(1-p)\) in probability. Since \(0<\operatorname{FS}\le2n\) by the same maximum formula, rescaled expectations converge as well. This completes the exact conjecture for independent uniforms (the argument in fact only uses uniform marginals).

## Verification and scope

A direct pattern test over every permutation of size \(0,\dots,8\) agrees coefficientwise with the boxed \(A(x,q)\). For instance at size 6 the computed polynomial is \(q^6+15q^5+70q^4+129q^3+109q^2+42q\). The check is auxiliary, and no finite-data assumption enters the proof. BMB's old formula marks the **length of the final ascent** only; that statistic is kept as a catalytic variable above, not mistaken for records. This note does not claim an exact \(O(1)\) remainder beyond the stated \(o(n)\).
