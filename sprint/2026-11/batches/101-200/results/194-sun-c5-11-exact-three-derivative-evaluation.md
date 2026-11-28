# Sun C5.11 exact three-derivative evaluation

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Equation (5.12): exact intended triple 0, −128√2π, 18432 L₋₈(2); unshifted initial value in the same bundle.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 C5.11: full derivative triple and its unshifted companion

**Complete exact resolution.** [Sun arXiv:2603.29973v3 §5, Conjecture 5.11, (5.12)](https://arxiv.org/html/2603.29973v3#S5) uses
\[
g(t)=\frac{(360t^3+612t^2+230t+15)\Gamma(6t+1)^2}
{(3t+1)(3t+2)2^{15t}\Gamma(t+1)\Gamma(2t+1)\Gamma(3t+1)^3},\qquad W(x)=\sum_{n\ge0}g(n+x).
\]
Then \(W'(0)=0,\ W''(0)=-128\sqrt2\pi,\ W'''(0)=18432L_{-8}(2)\). This proves the intended third derivative (the source repeats the double prime), not a typo-only disproof. It also proves the unshifted value \(W(0)=32\sqrt2/\pi\) recorded in Sun's Remark 5.11 as their earlier conjecture [30], Eq. (5.20). Let \(L=L_{-8}(2)=\sum_{n\ge1}\chi_{-8}(n)/n^2\) with odd signs \(+,+,-,-\) mod 8, and \(G=\sum_{n\ge0}(-1)^n/(2n+1)^2\).

## 1. New Gauss line, exact certificate and vanishing row limit

Use the normalized [Gauss seed in Au, arXiv:2312.14051 §3.3(1)](https://arxiv.org/html/2312.14051) at
\(a=t/2+1/4,\ b=t/2+3/4,\ c=2t+1,\ m=k+t\). Set
\[
F(t,k)=\frac{\Gamma(c-a)\Gamma(c-b)\Gamma(m+a)\Gamma(m+b)}
 {\Gamma(a)\Gamma(b)\Gamma(c-a-b)\Gamma(m+1)\Gamma(c+m)} .
\]
On incrementing \(t\), the two upper parameters are swapped relative to the change \(a\mapsto a+1\), while \(c\mapsto c+2,\ m\mapsto m+1\). With \(P(t)=360t^3+612t^2+230t+15\), let
\[
 R(t,k)=\frac{64k^3+(160t+144)k^2+(240t^2+432t+92)k+P(t)}
 {64t(k+3t+1)(k+3t+2)},\qquad G_0(t,k)=R(t,k)F(t,k).
\]
This is a WZ pair. In fact the exact ratios \(U=F(t+1,k)/F(t,k)\), \(V=F(t,k+1)/F(t,k)\) are
\[
 U=\frac{(c-a)(c-b)_2(m+a)_2(m+b)}{at(m+1)(m+c)_3},\qquad
 V=\frac{(m+a)(m+b)}{(m+1)(m+c)};
\]
unit-rising-factorial notation is used. Clearing denominators gives \(VR(t,k+1)-R(t,k)=U-1\), and the replay verifies it symbolically. At \(k=0\), \(R=P/[64t(3t+1)(3t+2)]\). Gamma duplication gives
\[
 F(t,0)=\sqrt2\pi t\,2^{-15t}
 \frac{\Gamma(6t+1)^2}{\Gamma(t+1)\Gamma(2t+1)\Gamma(3t+1)^3}
 \quad\text{and hence}\quad G_0(t,0)=\frac{\pi\sqrt2}{64}g(t).
\]
For fixed real \(t>0\), \(F(t,k)=O_t(k^{-t-1})\), \(G_0(t,k)=O_t(k^{-t})\), which allows telescoping in \(k\).

The row \(E(t)=\sum_{k\ge0}F(t,k)\) tends to zero as \(t\to+\infty\). Indeed the normalized Gauss sum with integer \(K=m\) is a probability distribution, explicitly \(\Pr(K=k)=\mathbb E[(a)_k U_0^k(1-U_0)^a/k!]\), \(U_0\sim\mathrm{Beta}(b,c-a-b)=\mathrm{Beta}(t/2+3/4,t)\). Its mass \(K\ge\lfloor t\rfloor\) is exponentially small: for \(U_0\le1/2\) apply the pgf at \(s=4/3\) to get \(s^{-\lfloor t\rfloor}(3/2)^a\), and \(\Pr(U_0>1/2)\) is exponentially small because \(u^{1/2}(1-u)\) has strict maximum at \(1/3\) and is decreasing past \(1/2\). To see the latter directly, factor the density as \([u^{1/2}(1-u)]^{t-1}u^{1/4}\), and bound the denominator from a small fixed interval around \(1/3\). Shifting each \(K\ge\lfloor t\rfloor\) by the fractional part of \(t\) changes its gamma weight by a uniformly bounded factor: the ratio for \(\delta\in[0,1]\) is asymptotic uniformly to \([(K+a)(K+b)/((K+1)(K+c))]^\delta\), all arguments being large with bounded pairwise ratios for \(K\ge t-1\). This proves \(E(t)\to0\). The WZ telescope thus yields
\[
                        W(x)=\frac{32\sqrt2}{\pi}E(x)\qquad(x>0).
\]

## 2. Duplication produces a double-arcsine moment, with covariance

Put \(d\mu=dx\,dy/\sqrt{x(1-x)y(1-y)}\) on \((0,1)^2\). For small \(t>0\), duplication of the two \(m\)-dependent upper gammas, followed by duplication of \(\Gamma(2m+1)\), puts the beta factors at \((t+1/2+2m,1/2-t)\) and \((m+1/2,2t+1/2)\). Consequently
\[
 E(t)=C(t)\int_{(0,1)^2}\frac{(x^2y)^t}{1-x^2y}
                      \left(\frac{x}{1-x}\right)^t(1-y)^{2t}\,d\mu,\qquad
 C(t)=\frac{2^{1/2-3t}\Gamma(3t+1/2)}
 {\Gamma(t+1/2)\Gamma(t)\Gamma(1/2-t)\Gamma(2t+1/2)} .
\]
For example
\(\Gamma(m+a)\Gamma(m+a+1/2)/\Gamma(m+1)
=2^{1-2a}\Gamma(2a+2m)\Gamma(m+1/2)/\Gamma(2m+1)\).
The integral with the factor \((x^2y)^t\) removed is exactly 1, by the same beta expression with \(m=k\) and Gauss's classical summation. Subtract this integral before expanding: \((x^2y)^t-1\) removes the singular denominator at \(x=y=1\), and on a sufficiently small complex disk all fixed logarithmic moments are integrable at the other sides. The shift sum \(W\) converges normally by its geometric rate \(27/32\). Thus the one-sided WZ identity and local expansion extend holomorphically through zero.

The gamma prefactor satisfies \(C(t)=(\sqrt2/\pi)t(1-5t\log2+O(t^2))\). Writing \(Z=\log(x^2y)\), we obtain
\[
 E(t)=1+\frac{\sqrt2}{\pi}(M_1t^2+M_2t^3)+O(t^4),
\quad M_1=\int\frac{Z\,d\mu}{1-x^2y},\quad
 M_2=\int\frac{\tfrac12Z^2+Z[\log(x/(1-x))+2\log(1-y)-5\log2]}{1-x^2y}\,d\mu .
\]
For fixed \(x\), the arcsine \(y=\cos^2(\phi/2)\), weighted by \(1/(1-x^2y)\), has total mass \(\pi/\sqrt{1-x^2}\); after reflection to the whole circle it is the Poisson probability at \(r=(1-\sqrt{1-x^2})/(1+\sqrt{1-x^2})\). Map uniformly distributed \(w_0\) on the unit circle by \(z=(r+w_0)/(1+rw_0)\). The conditional means become \(\mathbb E Z=\log r\), \(\mathbb E\log(1-y)=2\log((1-r)/2)\). The centered variables are twice the real parts of
\[
 A(w_0)=\log(1+w_0)-\log(1+rw_0),\qquad
 B(w_0)=\log(1-w_0)-\log(1+rw_0).
\]
Thus \(\operatorname{Var}Z=2[\zeta(2)-2{\rm Li}_2(r)+{\rm Li}_2(r^2)]\) by Parseval, while
\[
 \operatorname{Cov}(Z,\log(1-y))
 =2[{\rm Li}_2(-1)-{\rm Li}_2(-r)-{\rm Li}_2(r)+{\rm Li}_2(r^2)]
 =-\zeta(2)+{\rm Li}_2(r^2).
\]
The boundary logs are square integrable. For the covariance, the coefficient product multiplied by \(n^2\) is \((-1)^n(1-r^n)-r^n(1-r^n)\), giving the displayed result.

Put \(r=w^4\) with \(0<w<1\). Then \(x=2w^2/(1+w^4)\); the remaining arcsine measure times its \(y\)-mass becomes \(2\sqrt2\pi\,dw/(1-w^2)\). Therefore \(M_1=8\sqrt2\pi\int_0^1\log w/(1-w^2)\,dw=-\sqrt2\pi^3\), and \(M_2=2\sqrt2\pi I\), where \(\ell=\log w,\ L_\pm=\log(1\pm w^2)\), and
\[
 I=\int_0^1 \frac{16\ell^2+8\ell L_-+16\ell L_+-32\log2\,\ell-\zeta(2)-2{\rm Li}_2(w^4)+3{\rm Li}_2(w^8)}{1-w^2}\,dw .
\]
Indeed \(\log(x/(1-x))+4\log((1-r)/2)-5\log2
=2\ell+2L_-+4L_+-8\log2\). The dilog term follows by adding half the variance to twice the covariance.

## 3. Octic quadrant contour and exact cancellation

Use
\[
 \int_0^1\frac{\ell}{1-w^2}\,dw=-\pi^2/8,\quad
 \int_0^1\frac{\ell^2}{1-w^2}\,dw=7\zeta(3)/4,\quad
 4\int_0^1\frac{\ell L_-}{1-w^2}\,dw=7\zeta(3)-\pi^2\log2 .
\]
The first two follow from geometric expansion; the third is \(\partial_a\partial_b\mathrm B(a,b)|_{a=1/2,b=0}\) after removing the \(a\)-independent pole, by \(s=w^2\), and equals \((\psi(1/2)+\gamma)\psi'(1/2)-\psi''(1/2)/2\). Set
\[
 Q_+=-\int_0^1\frac{\ell L_+}{1-w^2}dw,\quad
 K_\pm=\int_0^1\frac{\operatorname{atanh} w\,L_\pm}{w}dw,\quad
 K_4=\int_0^1\frac{\operatorname{atanh} w\log(1+w^4)}{w}dw .
\]
The dilog part in \(I\) vanishes at \(w=1\); integration by parts with primitive \(\operatorname{atanh} w\) gives \(16K_-+16K_++24K_4\) because its derivative is
\(-[16L_-+16L_++24\log(1+w^4)]/w\).
Consequently
\[
 I=42\zeta(3)+2\pi^2\log2-16Q_++16K_-+16K_++24K_4 .
\]

All four constants follow by a single unit-quadrant contour pattern, using principal branches. Let \(q(\theta)=\log\cot(\theta/2)\), \(V=\int_0^{\pi/2}\theta q(\theta)\,d\theta\), \(T=\int_{\pi/4}^{\pi/2}q(\theta)\,d\theta\). Fourier expansion \(q(\theta)=2\sum_{n\ {\rm odd}}\cos(n\theta)/n\) (or Abel regularization) yields
\[
 V=\pi G-\tfrac74\zeta(3),\quad
 \int_0^{\pi/2}q(\theta)\,d\theta=2G,\quad
 T=2G-\sqrt2 L .
\]
The last identity uses \(\sin(n\pi/4)=\chi_{-8}(n)/\sqrt2\) for odd \(n\). For each of \(K_-,K_+,K_4\) integrate \(\operatorname{atanh}z\,\log(1-z^2)\,dz/z\), or its analog with \(1+z^2\) or \(1+z^4\), around the quadrant. The outward imaginary side has zero real part, and on the arc \(z=e^{i\theta}\) one has \(\operatorname{atanh}z=\tfrac12 q(\theta)+i\pi/4\). The three real logarithms have zero mean over \(0<\theta<\pi/2\) (respectively \(\log(2\sin\theta)\), \(\log(2\cos\theta)\), and \(\log|2\cos2\theta|\)). Their phases are respectively \(\theta-\pi/2,\ \theta,\ 2\theta-\pi\mathbf1_{\theta>\pi/4}\). Hence the real-line integrals are exactly half the integral of the phase times \(q(\theta)\), giving
\[
 K_-=-7\zeta(3)/8,\quad K_+=\pi G/2-7\zeta(3)/8,\quad
 K_4=V-\tfrac\pi2 T=\pi L/\sqrt2-7\zeta(3)/4 .
\]
For \(Q_+\), integrate \(-\log z\log(1+z^2)\,dz/(1-z^2)\) in the same quadrant. The real outward imaginary integral is \((\pi/2)\int_0^1\log(1-v^2)/(1+v^2)dv=(\pi/2)[(\pi/4)\log2-G]\) by \(v=\tan t\). The real arc integral is \(-\tfrac12\int_0^{\pi/2}\theta^2/\sin\theta\,d\theta=-V\), by integration by parts. Thus \(Q_+=\pi^2\log2/8+\pi G/2-7\zeta(3)/4\).

For rigor, these contours can use radius \(r_0<1\) and a tiny removed quadrant at zero, then take limits. The tiny contribution vanishes (the new logarithmic factors are \(O(z^2)\) or better). The apparent \(\log z/(1-z^2)\) singularity at 1 is removable. At endpoints use dominating powers of logarithms; for the new split at \(\theta=\pi/4\) the exact bound
\(|1+r_0^4e^{4i\theta}|^2=(1-r_0^4)^2+4r_0^4\cos^2(2\theta)\)
gives an integrable majorant \(C+|\log|\theta-\pi/4||\) when \(r_0\ge1/2\). The phase is bounded everywhere. Similar endpoint bounds apply to the other two logarithms.

Inserting the four exact contour values gives \(I=12\sqrt2\pi L\), since all \(\zeta(3),\,\pi G,\,\pi^2\log2\) terms cancel. Thus
\[
 E(t)=1-2\pi^2t^2+48\sqrt2\pi L\,t^3+O(t^4),
\]
and the exact \(W=(32\sqrt2/\pi)E\) proves all four evaluations.

## Priority and replay

The primary current source gives the derivatives as Conjecture 5.11 and credits its unshifted value only as Sun's prior conjecture in *New series involving binomial coefficients (II)*, equation (5.20), cited in Remark 5.11. Exact-target searches for the source identifier, polynomial and 18432 coefficient, including proof registries, gave no prior derivative evaluation; no prior direct base proof was found in the same bounded sweep either. The classical Gauss seed and shared arcsine/contour strategy from C5.7–5.9 are credited, but this uses the new half-slope Gauss certificate, the additional covariance, and the distinct octic phase split. Separate tally status of the companion original (5.20) is left to the campaign, not assumed.

The independent replay script checks the rational WZ relation and edge exactly, then independently checks 1000 terms of the source derivatives and base at 65 digits.
