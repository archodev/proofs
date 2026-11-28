# Sun C5.8 exact Catalan three-derivative evaluation

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Equation (5.9), positive 1024 cubic-numerator series: exact values 0, −16π, 1152 Catalan.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 Conjecture 5.8 (5.9): exact positive 1024 derivative triple

**Complete mathematical resolution.** [Sun, arXiv:2603.29973v3 §5, Eq. (5.9)](https://arxiv.org/html/2603.29973v3#S5) sets
\[
 g(t)=\frac{(88t^3+108t^2+36t+3)\Gamma(4t+1)^2}
 {(3t+1)(3t+2)1024^t\Gamma(t+1)^3\Gamma(2t+1)\Gamma(3t+1)},\qquad W(x)=\sum_{n\ge0}g(n+x).
\]
Here \(W'(0)=0,\ W''(0)=-16\pi,\ W'''(0)=1152G\), where \(G=\sum_{n\ge0}(-1)^n/(2n+1)^2\). The last derivative is printed as a repeat of the second; this proves the intended third-order value, not a typo rejection. The proof also recovers the previously known \(W(0)=8/\pi\). The double-arcsine method comes from the immediately preceding C5.7 work, but the Gauss shift is different, with a distinct rational certificate, decay rate, quadratic/cubic coefficients, and contour weights.

## 1. Exact Gauss WZ kernel, edge and row limit

Use [Au's normalized Gauss seed, arXiv:2312.14051 §3.3(1)](https://arxiv.org/html/2312.14051) at \((a,b,c,m)=(1/2,t+1/2,2t+1,k+t)\), i.e.
\[
 F(t,k)=\frac{\Gamma(2t+1/2)}{\sqrt\pi\,\Gamma(t)}\,
 \frac{\Gamma(k+t+1/2)\Gamma(k+2t+1/2)}
 {\Gamma(k+t+1)\Gamma(k+3t+1)}.
\]
Let \(P(t)=88t^3+108t^2+36t+3\) and
\[
 R(t,k)=\frac{8k^3+(40t+20)k^2+(88t^2+80t+14)k+P(t)}
 {8t(k+3t+1)(k+3t+2)},\qquad G_0(t,k)=R(t,k)F(t,k).
\]
The ratios \(U=F(t+1,k)/F(t,k)\), \(V=F(t,k+1)/F(t,k)\) are
\[
 U=\frac{(2t+1/2)_2(k+t+1/2)(k+2t+1/2)_2}
 {t(k+t+1)(k+3t+1)_3},\qquad
 V=\frac{(k+t+1/2)(k+2t+1/2)}{(k+t+1)(k+3t+1)} .
\]
Clearing denominators gives exactly \(VR(t,k+1)-R(t,k)=U-1\), so this is a WZ certificate. At \(k=0\), the numerator of \(F\) is \(\Gamma(2t+1/2)^2\Gamma(t+1/2)\). Duplication twice gives
\(F(t,0)=\pi t\,\Gamma(4t+1)^2/(1024^t\Gamma(t+1)^3\Gamma(2t+1)\Gamma(3t+1))\).
Thus \(G_0(t,0)=\pi g(t)/8\).

For each real \(t>0\) the estimates \(F(t,k)=O(k^{-t-1})\) and \(R(t,k)=O(k)\) allow telescoping in \(k\). The row sum \(E(t)=\sum_{k\ge0}F(t,k)\) is the positive double beta integral
\[
 E(t)=C(t)\int_0^1\!\!\int_0^1
 \frac{(xy)^t[y(1-y)]^t}{1-xy}\,d\mu,\quad
 C(t)=\frac{\Gamma(2t+1/2)}{\pi\Gamma(t+1/2)\Gamma(t)},\quad
 d\mu=\frac{dx\,dy}{\sqrt{x(1-x)y(1-y)}} .
\]
This follows by two beta integrals and summing \((xy)^k\). Integrating \(x\) without \(x^t\) uses
\(\int_0^1 dx/[\sqrt{x(1-x)}(1-xy)]=\pi/\sqrt{1-y}\).
In particular, removing the whole \((xy)^t\) factor gives exactly the constant 1, while merely removing \(x^t\le1\) bounds \(E(t)\) above by
\[
 \frac{\mathrm B(2t+1/2,t)}{\mathrm B(t+1/2,t)}\to0
\]
with exponential rate \(16/27\) by Stirling. Telescoping in \(t=n+x\) now gives \(W(x)=(8/\pi)E(x)\) for real \(x>0\). The defining \(W\)-series converges normally in a complex disk about zero (rate \(16/27\)). After subtracting the unshifted integral 1, the factor \((xy)^t-1\) cancels the corner denominator \(1-xy\); the difference integral is holomorphic near zero by dominated convergence, including fixed powers of logs. Therefore the WZ identity also holds for the Taylor expansions at zero.

## 2. Exact double-arcsine coefficient reduction

Writing \(L_0=\log(xy)\), and using \(C(t)=(t/\pi)[1-2t\log2+O(t^2)]\), obtain
\[
 E(t)=1+\frac{M_1}{\pi}t^2+\frac{M_2}{\pi}t^3+O(t^4),\quad
 M_1=\int\frac{L_0}{1-xy}\,d\mu,\qquad
 M_2=\int\frac{\tfrac12 L_0^2+L_0[\log(y(1-y))-2\log2]}{1-xy}\,d\mu.
\]
The factor \(\tfrac12\) in the cubic moment is crucial: C5.7 shifts \(m=k+2t\) instead of \(k+t\).

For fixed \(y\) set \(u=\sqrt{1-y}\), \(r=(1-u)/(1+u)\), and \(x=\cos^2(\phi/2)\). The normalized \(x\)-kernel, before normalization of total mass \(\pi/u\), is proportional to \((1-2r\cos\phi+r^2)^{-1}\), the Poisson harmonic probability at \(r\) upon full-circle reflection. Under \(z=(r+w)/(1+rw)\), this becomes uniform in \(w\) and \(L_0\) becomes
\(\log r+2\Re[\log(1+w)-\log(1+rw)]\).
Thus the conditional mean is \(\log r\) and the conditional second moment is
\[
 \log^2r+2[\zeta(2)-2{\rm Li}_2(r)+{\rm Li}_2(r^2)],
\]
by Parseval (the boundary logarithms lie in \(L^2\)). Put \(r=v^2\). The \(y\)-measure with the mass \(\pi/u\) becomes \(4\pi\,dv/(1-v^2)\), and
\(\log(y(1-y))-2\log2=2\log v+2\log(1-v^2)-4\log(1+v^2)\).
It follows that
\[
 M_1=8\pi\int_0^1\frac{\log v}{1-v^2}\,dv=-\pi^3,\qquad
 M_2=4\pi I,
\]
\[
 I=\int_0^1\frac{6\log^2v+4\log v\log(1-v^2)-8\log v\log(1+v^2)+\zeta(2)+2{\rm Li}_2(-v^2)}
 {1-v^2}\,dv .
\]
The dilogarithm argument uses \({\rm Li}_2(r^2)=2[{\rm Li}_2(r)+{\rm Li}_2(-r)]\).

## 3. Exact contour evaluation with the new coefficient weights

Geometric expansion gives \(\int_0^1\log^2v/(1-v^2)\,dv=7\zeta(3)/4\). Substituting \(s=v^2\) identifies the second term's integral with \(\partial_a\partial_b\mathrm B(a,b)|_{a=1/2,b=0}=7\zeta(3)-\pi^2\log2\); the \(a\)-independent simple pole at \(b=0\) drops out. Use \({\rm Li}_2(-1)=-\zeta(2)/2\) to integrate the last two terms by parts with \(\operatorname{atanh}v\). Both boundary terms vanish. Thus
\[
 I=\frac{35}{2}\zeta(3)-\pi^2\log2+8J,\qquad
 J=\int_0^1\log(1+v^2)
 \left[\frac{\operatorname{atanh}v}{2v}-\frac{\log v}{1-v^2}\right]dv .
\]
Integrate the analytic differential
\(\log(1+z^2)[\operatorname{atanh}z\,dz/(2z)-\log z\,dz/(1-z^2)]\) counterclockwise around the unit quadrant with principal branches. One can use radius \(r<1\), exclude a tiny quadrant at zero and pass to limits. The quotient \(\log z/(1-z^2)\) is removable at \(z=1\), and the remaining endpoint singularities are integrable logs (on arcs, \(|1-re^{i\theta}|\gg\theta\) and \(|1+r^2e^{2i\theta}|\gg\pi/2-\theta\) for \(r\ge1/2\)). The tiny arc tends to zero because \(\log(1+z^2)=O(z^2)\).

The real outward imaginary-axis integral is \((\pi/2)U\), with \(U=\int_0^1\log(1-v^2)/(1+v^2)\,dv=(\pi/4)\log2-G\), using \(v=\tan t\) and the Fourier integral of \(\log\cos t\). On the arc \(z=e^{i\theta}\), one has
\(\log(1+z^2)=\log(2\cos\theta)+i\theta\),
\(\operatorname{atanh}z=\tfrac12\log\cot(\theta/2)+i\pi/4\),
and \(-\log z\,dz/(1-z^2)=i\theta\,d\theta/(2\sin\theta)\).
Consequently the real arc integral is
\[
 -\frac{\pi}{8}\int_0^{\pi/2}\log(2\cos\theta)d\theta-\frac14 V-\frac12\int_0^{\pi/2}\frac{\theta^2}{\sin\theta}d\theta
 =-\frac54V,\qquad V=\int_0^{\pi/2}\theta\log\cot(\theta/2)d\theta.
\]
Here the first integral is zero, and integration by parts gives the last integral as \(2V\), since \((\log\cot(\theta/2))'=-1/\sin\theta\) and boundary terms vanish. The Fourier expansion \(\log\cot(\theta/2)=2\sum_{n\ {\rm odd}}\cos(n\theta)/n\) (or Abel regularization) gives \(V=\pi G-7\zeta(3)/4\). Therefore \(J=(\pi/2)U+(5/4)V\), and
\[
 I=\frac{35}{2}\zeta(3)-\pi^2\log2+4\pi U+10V=6\pi G.
\]
So \(E(t)=1-\pi^2t^2+24\pi Gt^3+O(t^4)\), proving the intended \(g\)-derivative triple exactly by \(W=(8/\pi)E\).

## Priority and replay

The unshifted scalar \(8/\pi\) is cited by Sun in Remark 5.8 to **Wenchang Chu and Wenlong Zhang**, *Accelerating Dougall's 5F4-sum and infinite series involving π*, Math. Comp. 83 (2014), Example 110, [DOI 10.1090/S0025-5718-2013-02701-9](https://doi.org/10.1090/S0025-5718-2013-02701-9). No derivative is cited there. Direct fetch of the AMS paper returned 403; no assertion about its entire content beyond the cited unshifted example is made. Targeted exact-source, shifted coefficient 1152, gamma fingerprint, and public proof registry searches gave no direct prior evaluation of this triple. The generic Au Gauss seed and the shared C5.7 method are credited. This file records the distinct exact certificate and cubic coefficient, not the neighboring conjecture.

The independent replay script verifies the rational identity and edge in exact SymPy arithmetic, then checks the source gamma quotient directly through 330 terms at 65 digits. The analytic proof uses no numerical assumptions.
