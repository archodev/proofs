# Sun C5.9 exact Catalan three-derivative evaluation

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Equation (5.10), positive 4096 cubic-numerator series: exact values 0, −64π, 4608 Catalan.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 C5.9 (5.10): positive 4096 derivative triple

**Complete intended statement.** For [Sun arXiv:2603.29973v3, §5, Conjecture 5.9](https://arxiv.org/html/2603.29973v3#S5), set
\[
 g(t)=\frac{(368t^3+400t^2+118t+9)\Gamma(4t+1)^2}
 {(3t+1)(3t+2)4096^t\Gamma(t+1)^3\Gamma(2t+1)\Gamma(3t+1)},\qquad W(x)=\sum_{n\ge0}g(n+x).
\]
Then \(W'(0)=0,\ W''(0)=-64\pi,\ W'''(0)=4608G\), where \(G=\sum_{n\ge0}(-1)^n/(2n+1)^2\). This proves the intended cubic derivative, not a rejection based on the source's duplicated second-derivative label. It also rederives the already known base \(W(0)=16/\pi\). The positive Gauss line and its exact rational certificate are different from C5.8; here both upper parameters are fixed at \(1/2\).

## 1. Exact WZ and exponential row limit

Use the normalized [Au Gauss2F1 seed, arXiv:2312.14051 §3.3(1)](https://arxiv.org/html/2312.14051) at \((a,b,c,m)=(1/2,1/2,2t+1,k+t)\):
\[
 F(t,k)=\frac{\Gamma(2t+1/2)^2}{\pi\Gamma(2t)}\,
        \frac{\Gamma(k+t+1/2)^2}{\Gamma(k+t+1)\Gamma(k+3t+1)} .
\]
Put \(P(t)=368t^3+400t^2+118t+9\), and let
\[
R(t,k)=\frac{(32t+16)k^3+(288t^2+240t+52)k^2+(736t^3+880t^2+336t+40)k+(2t+1)P(t)}
 {32t(2t+1)(k+3t+1)(k+3t+2)} .
\]
With \(G_0=RF\), this is an exact WZ pair \(F(t+1,k)-F(t,k)=G_0(t,k+1)-G_0(t,k)\), as verified via the two ratios
\[
 U=\frac{F(t+1,k)}{F(t,k)}
 =\frac{(2t+1/2)_2^2(k+t+1/2)^2}{(2t)_2(k+t+1)(k+3t+1)_3},\qquad
 V=\frac{F(t,k+1)}{F(t,k)}
 =\frac{(k+t+1/2)^2}{(k+t+1)(k+3t+1)}.
\]
Clearing denominators in \(VR(t,k+1)-R(t,k)-U+1\) gives zero. The exact edge value is \(R(t,0)=P(t)/(32t(3t+1)(3t+2))\); gamma duplication twice gives
\(F(t,0)=2\pi t\,4096^{-t}\Gamma(4t+1)^2/[\Gamma(t+1)^3\Gamma(2t+1)\Gamma(3t+1)]\). Therefore \(G_0(t,0)=\pi g(t)/16\).

At fixed real \(t>0\), \(F(t,k)=O(k^{-2t-1})\) and \(G_0(t,k)=O(k^{-2t})\), so telescoping in \(k\) is valid. The row \(E(t)=\sum_{k\ge0}F(t,k)\) also has a useful double beta representation
\[
 E(t)=C(t)\int_0^1\!\!\int_0^1\frac{(xy)^t(1-y)^{2t}}{1-xy}\,d\mu,\qquad
 C(t)=\frac{\Gamma(2t+1/2)}{\pi\sqrt\pi\,\Gamma(2t)},\quad
 d\mu=\frac{dx\,dy}{\sqrt{x(1-x)y(1-y)}} .
\]
Indeed, use beta integrals for the two \(k\)-dependent gamma ratios and sum \((xy)^k\). Removing the factor \((xy)^t\) from the integral gives exactly 1: the \(x\)-integral of \((1-xy)^{-1}\) against the arcsine measure is \(\pi/\sqrt{1-y}\), and the \(y\)-integral then gives \(\mathrm B(1/2,2t)\). Just removing \(x^t\le1\) bounds \(E(t)\) by
\(\mathrm B(t+1/2,2t)/\mathrm B(1/2,2t)\), which tends to zero with exponential rate \(4/27\) by Stirling. This proves the row limit without differentiating it. Telescoping in \(t=n+x\) now proves \(W(x)=(16/\pi)E(x)\) for real \(x>0\).

Stirling also gives normal convergence of \(W\) on a complex disk near zero, with rate \(4/27\). The label \(E\) extends holomorphically there by subtracting the just-evaluated integral for 1, so that \((xy)^t-1=O(\log(xy))\) near the corner \(xy=1\), canceling its denominator. A small fixed bound on \(|t|\) leaves integrable powers times logarithms on other edges. Hence Taylor coefficients of \(E\) can be extracted from the normalized difference and no issue arises from the row sums at \(t=0\) before subtraction.

## 2. Distinct cubic double-arcsine coefficient

Since \(C(t)=(2t/\pi)(1-4t\log2+O(t^2))\), put \(L_0=\log(xy)\) to obtain
\[
 E(t)=1+\frac2\pi M_1t^2+\frac2\pi M_2t^3+O(t^4),\qquad
 M_1=\int\frac{L_0}{1-xy}\,d\mu,\quad
 M_2=\int\frac{\tfrac12L_0^2+L_0[2\log(1-y)-4\log2]}{1-xy}\,d\mu .
\]
Unlike C5.8 this beta deformation contains no \(y^t\) factor beyond the common power \((xy)^t\), and the \(1-y\) exponent is doubled.

Fix \(y\) and put \(u=\sqrt{1-y}\), \(r=(1-u)/(1+u)\), \(x=\cos^2(\phi/2)\). The \(x\)-kernel, normalized by its mass \(\pi/u\), is the Poisson harmonic probability with real pole \(r\) on the full circle (by reflection, as the integrands depend only on \(\cos\phi\)). Under \(z=(r+w)/(1+rw)\) with \(w\) uniform on the circle the logarithm becomes
\(L_0=\log r+2\Re[\log(1+w)-\log(1+rw)]\).
Its conditional mean is \(\log r\), and its second moment is
\(\log^2r+2[\zeta(2)-2{\rm Li}_2(r)+{\rm Li}_2(r^2)]\) by Parseval's identity on the square-integrable boundary logarithm. Put \(r=v^2\); then the product of the remaining arcsine measure and \(\pi/u\) becomes \(4\pi\,dv/(1-v^2)\). Also
\[
2\log(1-y)-4\log2=4\log(1-v^2)-4\log(1+v^2)-4\log2 .
\]
It follows that \(M_1=8\pi\int_0^1\log v/(1-v^2)\,dv=-\pi^3\), and \(M_2=4\pi I\), with
\[
 I=\int_0^1
 \frac{2\log^2v+8\log v\log(1-v^2)-8\log v\log(1+v^2)-8\log2\log v
       +\zeta(2)+2{\rm Li}_2(-v^2)}
      {1-v^2}\,dv .
\]
Here the elementary dilog identity \({\rm Li}_2(r^2)=2[{\rm Li}_2(r)+{\rm Li}_2(-r)]\) accounts for the sole dilogarithm.

## 3. Catalan cancellation

The elementary integrals needed are
\[
 \int_0^1\frac{\log v}{1-v^2}dv=-\pi^2/8,\qquad
 \int_0^1\frac{\log^2v}{1-v^2}dv=7\zeta(3)/4,\qquad
 4\int_0^1\frac{\log v\log(1-v^2)}{1-v^2}dv=7\zeta(3)-\pi^2\log2 .
\]
The first two follow geometrically. The third is \(\partial_a\partial_b{\rm B}(a,b)|_{a=1/2,b=0}\) with the \(a\)-independent pole removed, by \(s=v^2\). An expansion at \(b=0\) gives \((\psi(1/2)+\gamma)\psi'(1/2)-\psi''(1/2)/2\). In particular the three changed log terms from C5.8 leave its cubic integral unchanged: their integrated difference is \(-7\zeta(3)+(7\zeta(3)-\pi^2\log2)+\pi^2\log2=0\).

For a self-contained evaluation complete the dilog term using \({\rm Li}_2(-1)=-\zeta(2)/2\), and integrate by parts with primitive \(\operatorname{atanh}v\). Both boundary terms vanish. The elementary constants then leave
\[
 I=\tfrac{35}{2}\zeta(3)-\pi^2\log2+8J,\quad
 J=\int_0^1\log(1+v^2)\left[\frac{\operatorname{atanh}v}{2v}-\frac{\log v}{1-v^2}\right]dv.
\]
Integrate the associated differential in the unit quadrant counterclockwise with principal log branches. One may first use radius \(r<1\) and a tiny arc excluding zero. The tiny arc tends to zero (\(\log(1+z^2)=O(z^2)\)); the only limiting arc singularities at \(1,i\) are integrable logarithms. In particular \(\log z/(1-z^2)\) is removable at 1, and the bounds \(|1-re^{i\theta}|\gg\theta\), \(|1+r^2e^{2i\theta}|\gg\pi/2-\theta\) for \(r\ge1/2\) suffice for dominated convergence.

The real outward imaginary-axis integral is \((\pi/2)U_0\), with
\(U_0=\int_0^1\log(1-v^2)/(1+v^2)\,dv=(\pi/4)\log2-G\) by \(v=\tan t\) and the Fourier integral of \(\log\cos t\). On the arc \(z=e^{i\theta}\), the formulas
\(\log(1+z^2)=\log(2\cos\theta)+i\theta\),
\(\operatorname{atanh}z=\tfrac12\log\cot(\theta/2)+i\pi/4\), and
\(-\log z\,dz/(1-z^2)=i\theta\,d\theta/(2\sin\theta)\)
give real integral \(-5V_0/4\), where \(V_0=\int_0^{\pi/2}\theta\log\cot(\theta/2)d\theta\). Specifically \(\int_0^{\pi/2}\log(2\cos\theta)d\theta=0\) and integration by parts gives \(\int_0^{\pi/2}\theta^2/\sin\theta\,d\theta=2V_0\). The Fourier series \(2\sum_{n\text{ odd}}\cos(n\theta)/n\) for \(\log\cot(\theta/2)\) gives \(V_0=\pi G-7\zeta(3)/4\), by integrating against \(\theta\) (or first using Abel regularization). Thus \(J=(\pi/2)U_0+(5/4)V_0\) and \(I=6\pi G\). Finally
\[
 E(t)=1-2\pi^2t^2+48\pi Gt^3+O(t^4).
\]
Together with \(W=(16/\pi)E\), this proves the full triple.

## Exact priority and independent replay

Sun's Remark 5.9 gives the known unshifted scalar \(16/\pi\) with citation **Wenchang Chu and Wenlong Zhang**, *Accelerating Dougall's 5F4-sum and infinite series involving π*, Math. Comp. 83 (2014), Example 106, [DOI 10.1090/S0025-5718-2013-02701-9](https://doi.org/10.1090/S0025-5718-2013-02701-9). The old AMS PDF fetch returned 403; no claim about the rest of its contents is based on that failure. Exact source/number/4608 fingerprint, public proof registry, and related Au/Chen–Chu searches found no direct prior derivative triple. The generic Gauss seed and previous campaign C5.7/C5.8 double-arcsine computation are explicitly shared ingredients, but this line, polynomial certificate, beta ratio and cubic expression are distinct.

The independent replay script checks the WZ rational identity exactly and separately verifies the original gamma quotient's 100-term sums at 65 digits. No numerical premise.
