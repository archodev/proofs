# Sun C5.12 exact alternating derivatives

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Equations (5.13)–(5.14): full g₁₂ set of derivatives, credit the first derivative derivable from the older Hou–Sun result.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 C5.12: alternating \(-64\), four shifted evaluations

**Complete proof of both (5.13) and (5.14).** In [Zhi-Wei Sun, arXiv:2603.29973v3 §5, Conjecture 5.12](https://arxiv.org/html/2603.29973v3#S5), put
\[
 g(t)=e^{i\pi t}\frac{(28t^2+10t+1)\Gamma(2t+1)^6\Gamma(3t+1)}
 {(6t+1)64^t\Gamma(t+1)^9\Gamma(6t+1)},\qquad
 W(t)=\sum_{n=0}^\infty g(n+t).
\]
Then
\[
 W'(0)=3i,\quad W''(0)=-12\pi,\quad W'''(0)=288G-30\pi^2i,\quad
 \Im W^{(4)}(0)=1152\pi G,
\]
where \(G=\sum_{n\ge0}(-1)^n/(2n+1)^2\). We prove the stronger real-phase expansion
\[
 e^{-i\pi t}W(t)=3/\pi-(9\pi/2)t^2+48G t^3+O(t^4),
 \tag{A}
\]
whose entire Taylor series has real coefficients. Thus the fourth imaginary part needs no fourth-order calculation.

## 1. Exact continuation of the Hou–Sun WZ pair

We start from [Qing-Hu Hou and Zhi-Wei Sun, arXiv:2604.15172, Eq. (2.1)](https://arxiv.org/html/2604.15172#S2), specializing \(a=c=0\), reflecting the \(k\)-dependent gamma and continuing the integer \(n\) to a variable \(t\). The resulting WZ pair, verified independently here, is
\[
 F(t,k)=-\frac{6e^{i\pi t}4^k\Gamma(t+1/2)^3\Gamma(k+t+1/2)^3}
 {\pi^2\Gamma(t)^3\Gamma(k+3/2)\Gamma(3t+2k+3/2)},\quad M=RF,
\]
\[
 R=-\frac{(2k+1)\big((24t+4)k^2+(72t^2+36t+4)k+56t^3+48t^2+12t+1\big)}
 {8t^3(4k+6t+3)} .
\]
At an integer \(t\), \(e^{i\pi t}=(-1)^t\) is exactly the sign from that specialization; the continuation prescribed by the target is fixed here explicitly. Put \(U=F(t+1,k)/F(t,k)\) and \(V=F(t,k+1)/F(t,k)\). With the rising factorial,
\[
 U=-\frac{(t+1/2)^3(k+t+1/2)^3}{t^3(3t+2k+3/2)_3},\qquad
 V=\frac{4(k+t+1/2)^3}{(k+3/2)(3t+2k+3/2)_2}.
\]
The exact rational identity \(V R(t,k+1)-R(t,k)=U-1\) gives \(\Delta_t F=\Delta_k M\). Direct substitution yields \(R(t,0)=-(28t^2+10t+1)/(24t^3)\), so gamma duplication gives \(M(t,0)=g(t)\). Indeed at \(k=0\), \(F\) has \(\Gamma(t+1/2)^6/[\Gamma(t)^3\Gamma(3/2)\Gamma(3t+3/2)]\); apply \(\Gamma(3t+3/2)=(3t+1/2)\Gamma(3t+1/2)\) followed by duplication.

For fixed \(t>0\), duplicate the denominator \(\Gamma(3t+2k+3/2)\). Gamma ratios give \(F(t,k)=O(k^{-2})\), and multiplying its leading term by the leading term \(R(t,k)/k^2\to-(6t+1)/(4t^3)\) gives the nonzero boundary
\[
 \lim_{k\to\infty}M(t,k)=\frac{3\sqrt2}{4}e^{i\pi t}(6t+1)512^{-t}
 \frac{\Gamma(2t+1)^3}{\Gamma(t+1)^6}.
\]
The remaining boundary \(\sum_{k\ge0}F(t,k)\) vanishes as real \(t\to+\infty\). To see this, split the gamma quotient in \(k\) into
\[
 B(k+t+1/2,k+2t+1)
 \frac{\Gamma(k+t+1/2)^2}{\Gamma(k+2t+1)\Gamma(k+3/2)}.
\]
The second factor is at most \(\Gamma(k+t+1/2)^2/\Gamma(k+t+5/4)^2=O((k+t+1)^{-3/2})\) uniformly for \(t\ge1\), by log-convexity and the fixed-increment gamma-ratio bound. The integral for the first factor gives \(4^k B(k+t+1/2,k+2t+1)\le B(t+1/2,2t+1)\), by \(4x(1-x)\le1\). The omitted \(t\)-only factor in \(F\) is \(O(t^{3/2})\), and summation gives \(O(t B(t+1/2,2t+1))\to0\) by Stirling. In particular, there is no need to assume uniform convergence of the source's specialized integer limit when taking the shift.

Define \(E(t)=e^{-i\pi t}\sum_{k\ge0}F(t,k)\) and
\[
 T(t)=\sum_{n\ge0}(-1)^n(6(n+t)+1)512^{-(n+t)}
 \frac{\Gamma(2(n+t)+1)^3}{\Gamma(n+t+1)^6}.
\]
Summing the WZ identity first in \(k\) and then in \(n\), the proved two boundary limits give
\[
 e^{-i\pi t}W(t)=E(t)+(3\sqrt2/4)T(t). \tag{1}
\]
The identity initially holds for \(t>0\) and extends holomorphically to a complex disk about 0. By duplication and the uniform gamma-ratio asymptotics for compact parameter sets, \(F(t,k)/t^3=O((k+1)^{-2})\) on a small disk (removing the zero at \(t=0\)). The other series have exponential rates \(1/8\) and \(1/27\), respectively. These facts justify Taylor extraction and \(E(t)=O(t^3)\).

## 2. Cubic coefficient of the new boundary

Write \(a_k=(1/2)_k/k!\), and use the limit \(\Gamma(t)^{-3}/t^3\to1\). Inserting \(B(k+1/2,k+1)\) in the resulting series and using \(\Gamma(k+3/2)=(k+1/2)\Gamma(k+1/2)\) gives
\[
 [t^3]E(t)=-12\int_0^1x^{-1/2}\sum_{k\ge0}\frac{a_k[4x(1-x)]^k}{2k+1}\,dx.
\]
The interchange is by monotone convergence before the overall minus sign. The inner function is \(\arcsin(2\sqrt{x(1-x)})/(2\sqrt{x(1-x)})\), by integrating the binomial series; it extends continuously at the boundary. Set \(x=\sin^2\theta\), \(0\le\theta\le\pi/2\), and use
\(\arcsin(\sin 2\theta)=2\min(\theta,\pi/2-\theta)\). This yields
\[
 [t^3]E(t)=-24\int_0^{\pi/2}
 \frac{\min(\theta,\pi/2-\theta)}{\sin\theta}\,d\theta
 =48G-48B_0,\qquad B_0=\int_0^{\pi/4}\ln\cot(\theta/2)\,d\theta.
\]
For the last step use \(\int\csc\theta\,d\theta=\ln\tan(\theta/2)\), split at \(\pi/4\), and \(\int_0^{\pi/2}\ln\cot(\theta/2)\,d\theta=2G\); the latter follows from \(x=\tan(\theta/2)\) and \(\int_0^1(\arctan x)/x\,dx=G\) by integration by parts. All logarithmic endpoint integrals converge.

## 3. The classical shifted series, to cubic order

Let \(A(t)=8^{-t}(1/2)_t^3/(1)_t^3\) with gamma-defined generalized Pochhammers, and
\[
 S(t)=\sum_{n\ge0}2^{-n}\frac{(t+1/2)_n^2}{(t+1)_n(3/2-t)_n},\qquad H(t)=A(t)S(t).
\]
[Jesús Guillera, arXiv:1104.0396, Identity 3, Eq. (6)](https://arxiv.org/pdf/1104.0396) gives after multiplying by \(A(t)\)
\[
 T(t)=\frac{2\sqrt2}{\pi}\sec(\pi t)+\frac{16t^2}{2t-1}H(t). \tag{2}
\]
The branch here is real, since \(T\) includes only the integer \((-1)^n\). The gamma prefactor in \(T\) is exactly \(A\) by elementary duplication. From the arcsine series, \(H(0)=\sum a_n2^{-n}/(2n+1)=\sqrt2\pi/4\).

For the derivative, \(A'(0)=-9\ln2\). Let \(D_n=\psi(n+1/2)-\psi(1/2)\), and \(H_n=\sum_{j=1}^n j^{-1}\). Log differentiation of the coefficients gives
\[
 H'(0)+2H(0)=
 \sum_{n\ge0}\frac{a_n 2^{-n}}{2n+1}
 \left(3D_n-H_n+\frac{2}{2n+1}-9\ln 2\right).
\]
Here \(\psi(n+3/2)-\psi(3/2)=D_n+2/(2n+1)-2\). Put \(z=x^2/2\), \(u=\sqrt{1-z}\). The elementary generating functions
\[
 \sum a_nz^n=1/u,\quad
 \sum a_n D_n z^n=-\ln(1-z)/u,\quad
 \sum a_n H_n z^n=(2/u)\ln((1+u)/(2u))
\]
follow from the binomial series, differentiation of its exponent, and insertion of \(H_n=\int_0^1(1-y^n)dy/(1-y)\), respectively. Represent \(1/(2n+1)\) by \(\int_0^1 x^{2n}dx\) and its square by \(\int_0^1(-\ln x)x^{2n}dx\). All operations are absolutely convergent for \(0\le z\le1/2\). Therefore the derivative combination equals
\[
 \int_0^1\frac{-4\ln u-2\ln(1+u)-7\ln2-2\ln x}{u}\,dx .
\]
With \(x=\sqrt2\sin\theta\), \(0\le\theta\le\pi/4\), the integrand relative to \(\sqrt2\,d\theta\) becomes \(-2\ln\cot(\theta/2)-4\ln(2\sin 2\theta)\). The second logarithm integrates to zero by the classical elementary log-sine integral. Hence \(H'(0)+2H(0)=-2\sqrt2 B_0\). Equation (2) now gives
\[
 T(t)=2\sqrt2/\pi-3\sqrt2\pi t^2+32\sqrt2 B_0t^3+O(t^4).
\]
In (1) the \(B_0\) terms cancel and give (A). Since \(e^{-i\pi t}W(t)\) is real for real \(t\), its fourth Taylor coefficient is real. The imaginary cubic coefficient of \(W\) is \(\pi(-9\pi/2)-(\pi^3/6)(3/\pi)=-5\pi^2\), and the imaginary quartic is \(48\pi G\). Multiplying all coefficients by the appropriate factorials proves the four claims.

## Prior scope and replay

The base value \(3/\pi\) is already [Hou–Sun 2604.15172, Theorem 1.2, (1.4)](https://arxiv.org/html/2604.15172#S1). Their (1.5) and (1.6) also imply the real phase-stripped first derivative is zero: combine six times (1.5), minus three times (1.6), minus \(\ln64\) times (1.4). The harmonic factors and the rational numerator derivative match exactly:
\(6(20k+4)-3f(k)=P'(k)-6P(k)/(6k+1)\), where \(P(k)=28k^2+10k+1\) and \(f\) is the numerator in their (1.6). Thus \(W'(0)=3i\) is already a mechanical corollary. Combining the continued WZ identity with the \(t^3\) boundary and the cancellation in the old Guillera formula supplies the three remaining claimed evaluations together. Targeted exact searches found no prior direct evaluations of these orders, including in Hou–Sun's section on shifted derivatives (which treats other series), in MathOverflow, and in indexed trackers. Credit the WZ *seed* and classical shifted formula to those earlier authors; the new ingredient here is the explicit boundary's cubic evaluation and its cancellation.

An independent replay script clears the WZ rational identity and checks the edge. It also directly differentiates the defining series for an independent high-precision check; no numerical claim is used in the proof.
The replay completed successfully: the exact WZ identity, finite edge and quadratic certificate asymptotic passed, and all five direct quantities, including the known base and the imaginary fourth derivative, agreed to within 10⁻⁶³ (100 terms, 72-digit precision).
