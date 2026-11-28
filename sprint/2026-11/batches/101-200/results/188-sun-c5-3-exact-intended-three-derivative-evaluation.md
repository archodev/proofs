# Sun C5.3 exact intended three-derivative evaluation

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Values 0, −12√3π, 1458 L₋₃(2); correct printed last coefficient/index and provide the full substantive proof.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 Conjecture 5.3: exact cubic derivative and correction

**Full intended triplet, including the correct cubic constant.** [Sun arXiv:2603.29973v3, §5, Conjecture 5.3, Eq. (5.3)](https://arxiv.org/html/2603.29973v3#S5) sets
\[
g_3(t)=\frac{(27t^2+18t+2)\Gamma(3t+1)^2}{(2t+1)729^t\Gamma(t+1)^4\Gamma(2t+1)},\qquad W(x)=\sum_{n\ge0}g_3(n+x).
\]
The exact evaluations are
\[
W(0)=\frac{9\sqrt3}{2\pi},\qquad W'(0)=0,\qquad
W''(0)=-12\sqrt3\pi,\qquad W'''(0)=1458L_{-3}(2).
\]
Here \(L_{-3}(2)=\sum_{n\ge0}[(3n+1)^{-2}-(3n+2)^{-2}]>0\). Equation (5.3) prints a second double prime rather than a triple prime, and additionally prints \(1456\) rather than \(1458\). The proof establishes the intended evaluation constructively and shows the third value exceeds the printed coefficient with corrected derivative order by exactly \(2L_{-3}(2)\). The companion zeroth-order identity is also recovered, but was already known.

## Exact shift transform

This is the \(a=1/3\) specialization of the free-\(a\) Gauss WZ bridge independently identified in the preceding C5.6 proof; its constants and level-six final integral are separate here. For reproducibility, set \(a=1/3,b=2/3\), \(P_a(t)=3t^2+2t+ab\), and
\[
 F(t,k)=\frac{\Gamma(t+a)^2\Gamma(t+k+b)^2}{\Gamma(t)^2\Gamma(k+b+1)\Gamma(2t+k+1)\Gamma(a)},\quad
 R(t,k)=-\frac{(k+b)[P_a(t)+(2t+a)k]}{t^2(k+2t+1)},\quad G=RF.
\]
This is a meromorphic WZ pair, \(F(t+1,k)-F(t,k)=G(t,k+1)-G(t,k)\), since
\[
 U=\frac{F(t+1,k)}{F(t,k)}
   =\frac{(t+a)^2(t+k+b)^2}{t^2(2t+k+1)(2t+k+2)},\quad
 V=\frac{F(t,k+1)}{F(t,k)}
   =\frac{(t+k+b)^2}{(k+b+1)(2t+k+1)}
\]
satisfy \(VR(t,k+1)-R(t,k)=U-1\) by clearing denominators. This identity uses only \(a+b=1\), and the specialized symbolic replay is provided below. Fixed-\(t\) estimates \(F(t,k)=O(k^{-1-a})\), \(G(t,k)=O(k^{-a})\) give for small real \(x>0\)
\[
 \sum_{n\ge0}G(n+x,0)=E(x)-\lim_{t\to+\infty}\sum_{k\ge0}F(t,k),\qquad E(x)=\sum_{k\ge0}F(x,k).
\]

For the limit, let \(p_t(k)\) be the normalized ordinary Gauss summand with parameters \((t,t,2t+a)\) and integer \(k\). It sums to 1 and is the negative-binomial mixture
\[
 p_t(k)=\mathbb E[(t)_k U_0^k(1-U_0)^t/k!],\qquad U_0\sim{\rm Beta}(t,a).
\]
Our \(F\) is obtained by replacing \(k\) by \(k+b\) in its gamma expression. Uniform Stirling ratios show \(F/p_t\) is bounded by \(C(1+t/(k+1))^b\) everywhere for \(t\ge1\), and tends uniformly to \(1+O(1/M)\) for \(k\ge Mt\) as \(t\to\infty\). The leading ratio is \(((t+k)^2/((k+1)(2t+k)))^b\). For fixed \(M\), the mass \(p_t\{k<Mt\}\) is exponentially small: below \(U_0=1-\epsilon\) the beta tail is bounded by \((1-\epsilon)^t\) times a power of \(t\), and above this cutoff the negative-binomial pgf at \(1/2\) bounds the conditional mass by \((2^{M+1}\epsilon)^t\). Choose \(0<\epsilon<2^{-M-1}\). The polynomial factor in \(F/p_t\) does not affect the small-\(k\) tail. Letting \(M\to\infty\) gives that the row limit is 1.

At the edge \(k=0\), \(\Gamma(b+1)=b\Gamma(b)\) and triplication give
\[
G(t,0)=-\frac{P_a(t)}{\Gamma(a)\Gamma(b)}
 \frac{\Gamma(t+a)^2\Gamma(t+b)^2}{(2t+1)\Gamma(t+1)^2\Gamma(2t+1)}
       =-\frac{2\pi}{9\sqrt3}g_3(t).
\]
For the last equality use \(\Gamma(a)\Gamma(b)=2\pi/\sqrt3\) and
\(\Gamma(t+a)^2\Gamma(t+b)^2=(4\pi^2/3)729^{-t}\Gamma(3t+1)^2/\Gamma(t+1)^2\), as well as \(9P_a(t)=27t^2+18t+2\). Thus
\[
                 W(x)=\frac{9\sqrt3}{2\pi}(1-E(x)).
\]
Both sides extend holomorphically near zero: \(W\) has exponential rate \(1/4\) and \(E\) uniform \(O(k^{-4/3})\) bounds on a small closed disk. This justifies termwise differentiation and avoids differentiating a limiting row sum.

## Boundary coefficients and level-six value

Write \(c=b=2/3\), \(B_0={\rm B}(c,1-c)=2\pi/\sqrt3\), \(\Psi=\psi+\gamma\). The factor \(1/\Gamma(x)^2=x^2/\Gamma(1+x)^2\) shows \(E(0)=E'(0)=0\). Logarithmic differentiation at zero then gives \([x^2]E=T(0)\) and \([x^3]E=2[T'(0)+\Psi(1-c)T(0)]\), where
\[
 T(\epsilon)=\sum_{k\ge0}\frac{{\rm B}(k+c+\epsilon,1-c)}{k+c}.
\]
Indeed \(F(x,k)/x^2\) at zero equals \({\rm B}(k+c,1-c)/(k+c)\), and its logarithmic derivative is \(2[\Psi(1-c)+\psi(k+c)-\psi(k+1)]\). Euler's hypergeometric transformation gives
\[
\begin{aligned}
T(\epsilon)
 &= {\rm B}(c+\epsilon,1-c)\int_0^1 z^{c-1}{}_2F_1(1,c+\epsilon;1+\epsilon;z)\,dz\\
 &= {\rm B}(c+\epsilon,1-c)B_0\,{}_3F_2(c,1-c,\epsilon;1,1+\epsilon;1).
\end{aligned}
\]
For the last line Euler's factor is \((1-z)^{-c}\) and the remaining upper parameters are \(\epsilon,1-c\); termwise beta integration is valid near zero. The \({}_3F_2\) has excess 1 irrespective of \(\epsilon\), so its Taylor differentiation is justified as well. Consequently
\[
 [x^2]E = B_0^2 = 4\pi^2/3,\qquad [x^3]E=2B_0^2[-3\log3+K],
 \qquad K=\int_0^1\frac{{}_2F_1(c,1-c;1;z)-1}{z}\,dz .
\]
Here \((\epsilon)_n/(1+\epsilon)_n=\epsilon/(\epsilon+n)\) for \(n\ge1\) and the digamma contribution \(\Psi(c)+\Psi(1-c)=-3\log3\) follows from triplication.

Using [Mehler–Dirichlet, NIST DLMF 14.12.1](https://dlmf.nist.gov/14.12.E1) for the Ferrers function \(P_{-c}(1-2z)\), subtracting its \(c=0\) formula, and making \(z=\sin^2(\theta/2)\) gives
\[
 K=\frac1\pi\int_0^\pi(\pi-u)\frac{\cos(u/6)-\cos(u/2)}{\sin(u/2)}\,du .
\]
In detail, the nonnegative cosine difference permits interchanging integrations, and the inner integral with \(s=\sin^2(u/2)\) is \(\int_s^1 dz/(z\sqrt{z-s})=(\pi-u)/\sin(u/2)\). Put \(t=u/6\). The quotient is
\[
 \frac{\cos t-\cos3t}{\sin3t}
 =\frac{4\sin t\cos t}{4\cos^2t-1}
 =-\tfrac12\frac{d}{dt}\log(4\cos^2t-1).
\]
Subtracting the logarithm's value \(\log3\) at \(t=0\) before integrating by parts gives
\[
 K=-\frac{18}{\pi}\int_0^{\pi/6}\log\left(\frac{\sin3t}{3\sin t}\right)dt
   =3\log3-\frac9\pi\,{\rm Cl}_2(\pi/3)
   =3\log3-\frac{27\sqrt3}{4\pi}L_{-3}(2).
\]
For the second equality, \(\int_0^{\pi/6}\log\sin 3t\,dt=-(\pi/6)\log 2\), while
\(\int_0^{\pi/6}\log\sin t\,dt=-(\pi/6)\log2-\tfrac12{\rm Cl}_2(\pi/3)\).
For the last equality, the sine series gives \({\rm Cl}_2(2\pi/3)=(\sqrt3/2)L_{-3}(2)\), and its parity split gives \({\rm Cl}_2(\pi/3)=\tfrac32{\rm Cl}_2(2\pi/3)\). Thus
\[
 E(x)=\frac{4\pi^2}{3}x^2-18\sqrt3\pi L_{-3}(2)x^3+O(x^4).
\]
The stated four values follow, including \(W'''(0)=(9\sqrt3/(2\pi))\cdot 6\cdot18\sqrt3\pi\,L_{-3}(2)=1458L_{-3}(2)\).

## Exact version, prior comparison and replay

[arXiv's version log](https://arxiv.org/abs/2603.29973) currently lists April 13, 2026 v3 as latest. The added Section 5 gives Conjecture 5.3 dated April 10; Eq. (5.3) literally reads \(1456\) and repeats the second derivative. [Remark 5.3](https://arxiv.org/html/2603.29973v3#S5) cites only the unshifted companion to **Wenchang Chu and Wenlong Zhang**, *Accelerating Dougall's 5F4-sum and infinite series involving π*, Math. Comp. 83 (2014), Example 81, [DOI 10.1090/S0025-5718-2013-02701-9](https://doi.org/10.1090/S0025-5718-2013-02701-9). The same classical exact unshifted value is printed in [Chen and Chu, *q-Analogues of π-Series*, Corollary 2.3 and A2, p. 98](https://cdm.ucalgary.ca/article/download/73497/57196) as the limit of their q-sum. That family perturbs complementary upper Pochhammers in opposite directions; it does not give the equal argument shift or evaluate its third derivative. [Au arXiv:2312.14051 §3.3(1)](https://arxiv.org/html/2312.14051) supplies the generic normalized Gauss seed, not the derivative evaluations. Exact-query screening for both \(1456\) and \(1458\), the source identifier and proof registries showed no earlier direct evaluation. No novelty is claimed for the base value or classical transforms. This is not counted solely as a typo counterexample: the two correctly printed derivative values and actual intended cubic value are computed in full.

The independent replay script verifies the rational WZ relation with exact SymPy arithmetic, and separately computes 190 terms of the original gamma derivative sums with mpmath, testing all four values (including zeroth) to \(10^{-60}\). The proof above uses no numerical premise.
