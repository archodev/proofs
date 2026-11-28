# Sun C5.10 exact alternating derivative triple

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Full equation (5.11) for the alternating −2¹⁴ series, via exact normalization and Poisson moment evaluations.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 C5.10: alternating \(-2^{14}\) three-derivative identity

**Complete proof.** [Zhi-Wei Sun, arXiv:2603.29973v3, §5, C5.10, Eq. (5.11)](https://arxiv.org/html/2603.29973v3#S5) defines
\[
P(t)=896t^3+992t^2+296t+21,\qquad
h(t)=\frac{P(t)\Gamma(4t+1)^2}{(3t+1)(3t+2)2^{14t}\Gamma(t+1)^3\Gamma(2t+1)\Gamma(3t+1)},
\quad g(t)=e^{i\pi t}h(t).
\]
With \(W(t)=\sum_{n\ge0}g(n+t)\), the three proposed values are
\[
 W'(0)=32i,\qquad W''(0)=-256\pi,\qquad W'''(0)=64(288G-11\pi^2i).
\]
All are proved below without a numerical assumption. \(G=\sum_{n\ge0}(-1)^n/(2n+1)^2\). The proof also recovers the known \(W(0)=32/\pi\).

## 1. Reflected Gauss WZ certificate

The normalized Gauss seed (cf. [Au, arXiv:2312.14051, §3.3(1)](https://arxiv.org/html/2312.14051)) is used on the line \((a,b,c,m)=(1/2,1/2-t,1+t,k+2t)\):
\[
 F(t,k)=\frac{\Gamma(t+1/2)\Gamma(2t+1/2)}{\sqrt\pi\,\Gamma(1/2-t)\Gamma(2t)}
 \frac{\Gamma(k+2t+1/2)\Gamma(k+t+1/2)}{\Gamma(k+2t+1)\Gamma(k+3t+1)} .
\]
Contrary to its adjacent positive-scale examples, the second upper parameter has **negative slope**. The exact certificate \(M(t,k)=R(t,k)F(t,k)\) is
\[
\begin{aligned}
R(t,k)&=\frac{N(t,k)}{64t(k+2t+1)(k+3t+1)(k+3t+2)},\\
N(t,k)&=32k^4+(352t+136)k^3+(1472t^2+1144t+196)k^2\\
 &\quad +(2688t^3+3168t^2+1112t+110)k+(2t+1)P(t).
\end{aligned}
\]
For \((a)_j\) the rising factorial, the shift quotients are
\[
 U=\frac{F(t+1,k)}{F(t,k)}
 =-\frac{(t+1/2)^2(2t+1/2)_2(k+2t+1/2)_2(k+t+1/2)}
 {(2t)_2(k+2t+1)_2(k+3t+1)_3},\quad
 V=\frac{F(t,k+1)}{F(t,k)}
 =\frac{(k+2t+1/2)(k+t+1/2)}{(k+2t+1)(k+3t+1)}.
\]
Then \(V R(t,k+1)-R(t,k)=U-1\), verified by clearing denominators and expanding (exact replay below). Therefore \(\Delta_t F=\Delta_k M\); the relation extends over zeros of \(F\) by continuity. At \(k=0\), \(R(t,0)=P(t)/(64t(3t+1)(3t+2))\). Reflection gives \(1/\Gamma(1/2-t)=\Gamma(1/2+t)\cos(\pi t)/\pi\); then duplication twice gives exactly
\[
 M(t,0)=\frac{\pi}{32}\cos(\pi t)h(t).
\]
The positive power in \(h\) and the \((-1)^n\) from \(\cos(\pi(t+n))\) together produce the requested alternating branch. For each \(t>0\), \(F(t,k)=O(k^{-2t-1})\), \(R(t,k)=O(k)\); hence \(M(t,k)\to0\).

Put \(E(t)=\sum_{k\ge0}F(t,k)\) and \(d\mu=dx\,dy/\sqrt{x(1-x)y(1-y)}\). For real \(t>0\), two beta factors and geometric summation give
\[
 E(t)=C(t)\int_0^1\!\!\int_0^1
 \frac{(xy)^{2t}y^{-t}(1-y)^{2t}}{1-xy}\,d\mu,\qquad
 C(t)=\frac{\Gamma(t+1/2)}{\pi\,\Gamma(1/2-t)\Gamma(2t)}.
\]
Indeed the two gamma ratios in the kernel are integrals with added beta parameters \(1/2\) and \(2t+1/2\), respectively. For \(t>0\) drop \(x^{2t}\) when bounding the absolute value, then integrate in \(x\), using
\[
 \int_0^1\frac{dx}{\sqrt{x(1-x)}(1-xy)}=\frac{\pi}{\sqrt{1-y}}.
\]
This gives \(|E(t)|\le\pi|C(t)|B(t+1/2,2t)=|\cos(\pi t)|\Gamma(t+1/2)^3/[\pi\Gamma(3t+1/2)]\to0\), by reflection and Stirling (rate \(27^{-t}\)). Summation of the WZ identity in both indices now yields \(\sum_{n\ge0}M(t+n,0)=E(t)\). Hence for \(0<t<1/2\),
\[
 W(t)=\frac{32}{\pi}e^{i\pi t}\sec(\pi t)E(t). \tag{1}
\]

## 2. Exact Taylor expansion of \(E\)

In the double beta integral the expression with the factor \((xy)^{2t}\) removed is 1 for \(0<t<1/2\): integrate in \(x\) as above and then take \(B(1/2-t,2t)\). Subtract 1 first. The resulting \(((xy)^{2t}-1)/(1-xy)\) cancels the only singular joint corner. Uniformly on a sufficiently small complex disk about zero, near \(xy=1\) this ratio and each of its fixed-order \(t\) derivatives are bounded; elsewhere the beta weights with their slightly shifted exponents times any fixed powers of logarithms are integrable. This proves holomorphic Taylor extraction by dominated integration. The \(W\) series also converges normally there, from the exponential decay \(27^{-n}\) times a polynomial in \(n\), uniformly on compact subsets. Thus (1) applies to Taylor coefficients.

Since \(C(t)=(2t/\pi)(1-4t\ln2+O(t^2))\), put \(L_0=\ln(xy)\), \(B=-\ln y+2\ln(1-y)-4\ln2\), and obtain
\[
 E(t)=1+(4/\pi)I_1 t^2+(4/\pi)I_2 t^3+O(t^4),\quad
 I_1=\int\frac{L_0}{1-xy}\,d\mu,\quad I_2=\int\frac{L_0^2+L_0B}{1-xy}\,d\mu .
\]

For the conditional \(x\) integral with \(y\) fixed, set \(u=\sqrt{1-y}\), \(r=(1-u)/(1+u)\), \(x=\cos^2(\phi/2)\). The \(x\)-measure normalized by its mass \(\pi/u\) is the disk Poisson law at \(r\) on \(z=e^{i\phi}\) (use symmetry to extend to the full circle). Under the disk map \(z=(r+w)/(1+rw)\), \(w\) is uniform and
\[
 L_0=\ln r+2\Re(\log(1+w)-\log(1+rw)),\qquad |w|=1.
\]
The conditional mean is \(\ln r\). Parseval gives conditional variance \(2[\zeta(2)-2\operatorname{Li}_2(r)+\operatorname{Li}_2(r^2)]\), by the square-summable log Fourier coefficients. Write \(r=v^2\), \(\ell=\ln v\), \(L_\pm=\ln(1\pm v^2)\). The total remaining measure is \(4\pi\,dv/(1-v^2)\), and \(B=-6\ln2-2\ell+4L_--2L_+\). Consequently \(I_1=-\pi^3\) by geometric expansion of \(8\pi\int_0^1\ell/(1-v^2)\,dv\), while the \(\ell^2\) terms cancel and
\[
 \frac{I_2}{4\pi}=\int_0^1\frac{8\ell L_--4\ell L_+-12(\ln2)\ell+2\zeta(2)+4\operatorname{Li}_2(-v^2)}{1-v^2}\,dv.
\]
Use the dilogarithm duplication identity in obtaining the last term.

## 3. The Catalan cancellation

Let
\[
 K=\int_0^1 \ln(1+v^2)\frac{\operatorname{atanh}v}{v}\,dv,\qquad
 Q=\int_0^1 \frac{-\ln v\ln(1+v^2)}{1-v^2}\,dv.
\]
The first and third pieces of the last integral combine to \(14\zeta(3)-(\pi^2/2)\ln2\). Namely, \(4\int_0^1\ell L_-/(1-v^2)\,dv=7\zeta(3)-\pi^2\ln2\) follows by substituting \(s=v^2\) and taking \(\partial_a\partial_b B(a,b)\) at \(a=1/2,b=0\) after removing its \(a\)-independent pole. The value is \((\psi(1/2)+\gamma)\psi'(1/2)-\psi''(1/2)/2\). The other term uses \(\int_0^1\ell/(1-v^2)=-\pi^2/8\). The dilogarithm and constant piece integrates to \(8K\), by parts with \(\operatorname{atanh}v\), as \(\operatorname{Li}_2(-1)=-\zeta(2)/2\). Thus
\[
 I_2/(4\pi)=14\zeta(3)-(\pi^2/2)\ln2+4Q+8K. \tag{2}
\]

For completeness, a single unit-quadrant contour template evaluates \(K\) and \(Q\). Integrate the analytic differential
\[
 \log(1+z^2)\left[\operatorname{atanh}(z)\,dz/z-\lambda\log z\,dz/(1-z^2)\right]
\]
for \(\lambda=0,1\) respectively, principal branches. The interior has no poles, and the zero arc contributes nothing because \(\log(1+z^2)=O(z^2)\). For \(r\to1\) on arcs \(z=re^{i\theta}\), \(r\ge1/2\), use \(|1-z|\gg\theta\), \(|1+z^2|\gg\pi/2-\theta\), and the removable quotient \(\log z/(1-z^2)\) near \(z=1\), to get integrable radial log bounds. On the outward imaginary axis the real part is \(\lambda(\pi/2)U_0\), where \(U_0=\int_0^1\ln(1-v^2)\,dv/(1+v^2)=(\pi/4)\ln2-G\), by \(v=\tan t\) and the cosine logarithm Fourier series. On \(z=e^{i\theta}\), \(0<\theta<\pi/2\),
\[
 \log(1+z^2)=\ln(2\cos\theta)+i\theta,\quad
 \operatorname{atanh}z=\tfrac12\ln\cot(\theta/2)+i\pi/4,\quad
 -\log z\,dz/(1-z^2)=\frac{i\theta}{2\sin\theta}d\theta .
\]
The real circular arc integral is \(-(\tfrac12+\lambda)V_0\), with \(V_0=\int_0^{\pi/2}\theta\ln\cot(\theta/2)d\theta=\pi G-7\zeta(3)/4\). Indeed \(\int\ln(2\cos\theta)=0\) over the arc, and integration by parts using \(d\ln\cot(\theta/2)/d\theta=-1/\sin\theta\) gives the \(-\lambda V_0\) term. The Fourier expansion \(\ln\cot(\theta/2)=2\sum_{n\ {\rm odd}}\cos(n\theta)/n\) may be integrated via its \(L^2\) limit, giving \(V_0\) exactly. Taking into account the reversed imaginary-axis orientation, \(K+\lambda Q=\lambda(\pi/2)U_0+(\tfrac12+\lambda)V_0\). Therefore
\[
 K=\pi G/2-7\zeta(3)/8,\qquad
 Q=\pi^2\ln2/8+\pi G/2-7\zeta(3)/4 .
\]
Substituting in (2) cancels both \(\zeta(3)\) and \(\pi^2\ln2\), leaving \(I_2/(4\pi)=6\pi G\). Consequently
\[
 E(t)=1-4\pi^2t^2+96\pi G\,t^3+O(t^4).
\]
Finally \(e^{i\pi t}\sec(\pi t)=1+i\tan(\pi t)=1+i\pi t+i\pi^3t^3/3+O(t^5)\). Equation (1) proves all three stated derivative values, including the complex cubic coefficient and its sign.

## Priority and exact replay

Remark 5.10 credits the unshifted base to Wenchang Chu and Wenlong Zhang, *Accelerating Dougall's 5F4-sum and infinite series involving π*, Math. Comp. 83 (2014), Example 97, [DOI 10.1090/S0025-5718-2013-02701-9](https://doi.org/10.1090/S0025-5718-2013-02701-9). Guillera's subsequent WZ paper, [DOI 10.1007/s11139-018-9998-6](https://doi.org/10.1007/s11139-018-9998-6), addresses the Chu–Zhang examples, not the three stated shifted derivatives. Exact targeted searches for the source and equation numbers, the cubic fingerprint, \(18432G\), \(288G-11\pi^2i\), and later-proof trackers found no directly stated earlier evaluation of the triple; this is not an exhaustive priority guarantee. The classical Gauss seed and reused unit-quadrant contour template are not new; the reflected WZ line and its combination of moments are specifically verified here.

An independent replay script clears the rational WZ identity in SymPy, verifies its edge numerator, and independently checks the four quantities against direct differentiation of the original shifted alternating gamma series. The numerical check is not needed in the proof.
The replay completed: the exact rational identity and edge check passed, and all four direct checks agreed within 10⁻⁶⁶ (100 terms, 75-digit working precision). The [primary Guillera preprint](https://arxiv.org/abs/1611.04385) was checked separately; its accessible PDF does not contain the example number 97 or cubic coefficient 896, and it does not state the derivative triple.
