# Strict signed-versus-probability gap on the 5:1 ellipse

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S5.SS4).

**Verified scope:** Exact inequality M⁺<M on the boundary E₅,₁ by a certified negative signed density value; not a support-shape classification.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [ellipse-five-one-positivity-gap.py](../replay/150/ellipse-five-one-positivity-gap.py)

---

# Boundary 5:1 ellipse has a strict positive-versus-signed energy gap

**Exact result (2026-11-28).** For the boundary \(\Gamma=E_{5,1}=\{(x,y):x^2+25y^2=25\}\), the signed maximizing measure has a continuous angular density \(\rho\), with \(2\pi\rho(\pi/3)<-17/10000\). In particular \(M^+(\Gamma)<M(\Gamma)\). This is a finite rational certificate with a proved infinite tail, not a numerical comparison of the two close energies. It does not certify the gap magnitude, the negative interval endpoints, the positive equilibrium support, or another aspect ratio.

**Exact target and precedent.** Steven Finch, [When Positivity Matters: Maximal Distance Integrals on Curves and Surfaces](https://arxiv.org/html/2611.31045v1#S5.SS4), §5.4 and Appendix C.1–3, reports a numerical gap near \(3.3\times10^{-7}\) and explicitly leaves rigorous verification open. Finch gives the kernel factorization and numerical Fourier Galerkin method; our added step is an a posteriori analytic-plus-rational error certificate. [ArXiv history](https://arxiv.org/abs/2611.31045) shows only v1 at check time. Searches for the exact 5:1 ellipse, the paper title, and its numerical signatures found no prior rigorous certificate. Larcher–Schmid–Wolf study the 2:1 ellipse numerically, not this 5:1 assertion; near-circle general results do not prove 5:1. This does not guarantee novelty. The filled ellipse is not the object here.

## 1. Infinite equation and signed maximizer

Write \(x(t)=(5\cos t,\sin t)\) and \(r=2/3\). The kernel is
\[
 |x(t)-x(s)|=6|\sin((t-s)/2)|A(t+s), \qquad
 A(v)=\sqrt{(1-re^{iv})(1-re^{-iv})}.
\]
Let \(c_1=1/2\) and \(c_k=c_{k-1}(2k-3)/(2k)\) for \(k\ge2\), so
\(\sqrt{1-z}=1-\sum_{k\ge1}c_kz^k\). The \(c_k\)'s are positive decreasing. Set \(a_m\) to be the complex Fourier coefficients of \(A\), with \(a_{-m}=a_m\). Absolute convergence multiplies the two square-root series, giving
\[
 a_0=1+\sum_{k\ge1}c_k^2r^{2k}, \quad
 h_m=-a_m=c_mr^m-\sum_{k\ge1}c_kc_{k+m}r^{2k+m}\quad(m\ge1).
\]
Here \(0<h_m\le c_mr^m\), since \(c_{k+m}\le c_m\) and \(\sum_{k\ge1}c_kr^{2k}=1-\sqrt{1-r^2}<1\).

Seek an even, \(\pi\)-periodic normalized density factor \(g(t)=2\pi\rho(t)=1+\sum_{j\ge1}x_j\cos(2jt)\) with \(x\in\ell^1\). The complex Fourier coefficient of \(|\sin(u/2)|\) at \(e^{iku}\) is \(2/[\pi(1-4k^2)]\). In the product kernel write \(k\) for the \(t-s\) index, \(m\) for the \(t+s\) index, and integrate against the \(s\)-index \(2j\). Then \(k+m=2i,\ k-m=2j\), so \(k=i+j,m=i-j\). Combining \(j\) and \(-j\) gives the zero nonconstant potential equations
\[
 \frac{2a_i}{1-4i^2}+
 \sum_{j\ge1}x_j
 \left(\frac{a_{i-j}}{1-4(i+j)^2}+
             \frac{a_{i+j}}{1-4(i-j)^2}\right)=0\quad(i\ge1).
\]
All odd modes vanish because the resulting potential is \(\pi\)-periodic; negative indices are symmetric. Equivalently \(x=b+Px\), where
\[
 D_i=\frac{a_0}{16i^2-1}+h_{2i},\quad
 b_i=\frac{2h_i}{(4i^2-1)D_i},\quad
 P_{ii}=0,\quad
 P_{ij}=\frac{h_{|i-j|}/[4(i+j)^2-1]+h_{i+j}/[4(i-j)^2-1]}{D_i} \quad(i\ne j).
\]
In particular \(D_i\ge1/(16i^2-1)\), \(P\ge0\) and \(b_i\le10c_ir^i\le5r^i\), because \((16i^2-1)/(4i^2-1)\le5\). See below for \(\|P\|_{1\to1}<19/20\). It follows that \(x=\sum_{n\ge0}P^nb\) exists in \(\ell^1\). This defines a continuous signed mass-one density whose potential is constant: every nonconstant Fourier coefficient vanishes, and the potential is continuous. All Fourier manipulations here use absolutely convergent series.

For the Euclidean kernel, energy \(I(\eta)\) of any nonzero signed mass-zero measure \(\eta\) on \(\Gamma\) is strictly negative, as in Finch Lemma A.2. For completeness, project onto \(u_\theta=(\cos\theta,\sin\theta)\), integrate over \([0,\pi]\) with factor \(1/2\), and use \(\int_0^\pi|\langle z,u_\theta\rangle|\,d\theta=2|z|\). The one-dimensional mass-zero identity \(I(\eta_\theta)=-2\int F_{\eta_\theta}(s)^2\,ds\) follows by integrating indicator differences. Zero planar energy would force \(F_{\eta_\theta}=0\) almost everywhere in \(s\) for almost every \(\theta\), hence all those projected measures are zero by right continuity of the CDF. The Fourier transform of \(\eta\) vanishes on those entire direction lines, a dense set, hence everywhere by continuity. Uniqueness of the Fourier transform of a finite measure shows \(\eta=0\) (or differentiate at zero and use polynomial density on the compact ellipse).

Thus if \(\mu\) is the continuous signed mass-one solution and \(\nu\ne\mu\) is any other signed mass-one measure, constant potential and strict negativity give \(I(\nu)=I(\mu)+I(\nu-\mu)<I(\mu)\). In particular \(M(\Gamma)=I(\mu)\). Probability measures on compact \(\Gamma\) are weakly compact; the continuous bounded kernel makes \(I\) weakly continuous. Therefore \(M^+\) is attained and cannot equal \(M\) if \(\rho\) is negative at one point, because continuity then gives negative measure to an open arc.

## 2. Infinite column bound

For the first summand of \(P_{ij}\), the ratio \((16i^2-1)/(4(i+j)^2-1)\) is at most 4 for all \(i,j\ge1\), and at most 1 for \(i<j\). For \(i=j+d>j\), it is
\[
 1+\frac{4d(3i+j)}{4(i+j)^2-1}
 \le 1+\frac{4d}{i+j}\le1+2d/j,
\]
using \((3i+j)(i+j)\le3(i+j)^2\le4(i+j)^2-1\). Hence the first column sum is bounded by \(2\sum_{d\ge1}c_dr^d+(2/j)\sum_{d\ge1}dc_dr^d\). The sums are \(1-1/\sqrt3<3/7\) and \(1/\sqrt3<3/5\), respectively. For the second summand use \(4(i-j)^2-1\ge3\) and \(c_{i+j}\le1/8\), giving a pointwise bound \((2/3)i^2r^{i+j}\). Since \(\sum_{i\ge1}i^2r^i=30\), the entire column \(j\ge20\) is bounded by \(6/7+6/(5j)+20(2/3)^j<19/20\); this decreases in \(j\) and the \(j=20\) check is rational.

For \(i>N\ge j\) with \(i>j\), the crude first summand bound \(4c_{i-j}r^{i-j}\le2r^{i-j}\) gives the combined tail
\[
 \sum_{i>N}P_{ij}\le 2r^{-j}S+(2/3)r^j T,\quad
 S=\frac{r^{N+1}}{1-r},\quad
 T=r^{N+1}\left[\frac{(N+1)^2}{1-r}+\frac{2(N+1)r}{(1-r)^2}
                  +\frac{r(1+r)}{(1-r)^3}\right].
\]
For columns \(j=1,\dots,19\), the supplied finite rational verifier combines exact coefficient intervals for rows \(1,\dots,80\) with this tail; it certifies every such column sum \(<83/100\). This proves the infinite operator norm bound.

## 3. A posteriori sign and exact replay

Use the explicit 40-entry rational trial vector \(x^0\) with denominator \(10^9\) in the companion code, and zero subsequent coefficients. For every \(a_0,h_m\) evaluated, truncate the internal sum at \(k=34\) and enclose the omitted term by the appropriate \(r^{70+m}/(1-r^2)\), including \(m=0\); this follows from \(c_k,c_{k+m}\le1\). For rows \(i\le80\), the code interval-bounds the raw residual \(D_i(b_i+(Px^0)_i-x^0_i)\), then bounds the absolute normalized residual by its worst numerator endpoint over the positive lower bound for \(D_i\). For rows \(i>80\), both surviving terms are nonnegative and the sum is at most \(5S+\sum_{j\le40}x^0_j[2r^{-j}S+(2/3)r^jT]\). It checks exactly
\[
 R=\|b+Px^0-x^0\|_1<10^{-5},
 \qquad
 g_0(\pi/3) = 1+\sum_{j=1}^{40}x_j^0
  \begin{cases}1 & 3\mid j,\\-1/2&3\nmid j\end{cases}
 <-19/10000.
\]
Thus \(\|x-x^0\|_1\le(1-\|P\|)^{-1}R<20\cdot10^{-5}\). This bounds \(\sup|g-g_0|\) by the same number, so \(g(\pi/3)<-17/10000\), completing the proof.

**Replay.** Companion ellipse-five-one-positivity-gap.py is pure Python standard library and performs only integer and fraction arithmetic. No downloaded data, optimization solver, numerical quadrature, trigonometric approximations, or hidden constants are needed. Running `python ellipse-five-one-positivity-gap.py prints `PASS: signed density factor 2*pi*rho(pi/3) < -17/10000`. Do not use Python's `-O` flag, since assertions are the certificate. The tentative coefficients originated from a floating solve, but correctness depends only on the exact rational a posteriori checks.
