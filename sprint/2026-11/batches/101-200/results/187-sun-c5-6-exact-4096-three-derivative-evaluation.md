# Sun C5.6 exact 4096 three-derivative evaluation

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Intended equation (5.7): exact values 0, −32√2π, 3072 L₋₈(2).

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 Conjecture 5.6: positive 4096 shift, all three derivatives

**Complete proof of the intended statement (2026-11-28).** [Sun, arXiv:2603.29973v3, §5, Conjecture 5.6, Eq. (5.7)](https://arxiv.org/html/2603.29973v3#S5) defines
\[
g(t)=\frac{(48t^2+32t+3)\Gamma(4t+1)^2}{(2t+1)4096^t\Gamma(t+1)^2\Gamma(2t+1)^3}.
\]
The order-one, order-two, and order-three sums over \(t=k\in\mathbb Z_{\ge0}\) are respectively \(0,-32\sqrt2\pi,3072L_{-8}(2)\). The source typesets a second double prime for the last term; this proof settles the intended third derivative rather than relying on the duplicated label. Write \(\chi_{-8}(n)\) for the odd real Dirichlet character with signs \(+,+,-,-\) at \(1,3,5,7\pmod8\), and \(L=\sum_{n\ge1}\chi_{-8}(n)/n^2\).

## 1. An exact shifted Gauss WZ certificate

The useful kernel comes from the Gauss2F1 seed in [Au, arXiv:2312.14051, §3.3(1)](https://arxiv.org/html/2312.14051), not from a need to assume an unshifted identity. Allow any \(0<a<1\), set \(b=1-a\), and define
\[
 F(t,k)=\frac{\Gamma(t+a)^2\Gamma(t+k+b)^2}
 {\Gamma(t)^2\Gamma(k+b+1)\Gamma(2t+k+1)\Gamma(a)}.
\]
It is the normalized Gauss summand with parameters \((t,t,2t+a)\) and summation variable \(k+b\). Define \(P_a(t)=3t^2+2t+ab\) and
\[
R(t,k)=-\frac{(k+b)(P_a(t)+(2t+a)k)}{t^2(k+2t+1)},\qquad G(t,k)=R(t,k)F(t,k).
\]
This pair satisfies \(F(t+1,k)-F(t,k)=G(t,k+1)-G(t,k)\). Explicitly,
\[
 U=\frac{F(t+1,k)}{F(t,k)}=\frac{(t+a)^2(t+k+b)^2}{t^2(2t+k+1)(2t+k+2)},\qquad
 V=\frac{F(t,k+1)}{F(t,k)}=\frac{(t+k+b)^2}{(k+b+1)(2t+k+1)}.
\]
Clearing common denominators in \(VR(t,k+1)-R(t,k)-U+1\) gives zero identically, with \(b=1-a\). This is verified exactly for the formal parameter \(a\) by the replay below. At fixed \(t\), \(F(t,k)=O_t(k^{-1-a})\), \(G(t,k)=O_t(k^{-a})\), hence for any fixed small positive \(x\) telescoping first in \(k\) and then in \(t=n+x\) gives
\[
 \sum_{n\ge0}G(n+x,0)=\sum_{k\ge0}F(x,k)-\lim_{t\to+\infty}\sum_{k\ge0}F(t,k).
\]

The row limit is exactly \(1\). For a proof, let \(p_t(k)\) be the ordinary normalized Gauss summand with integer variable \(k\) (before any \(b\) shift), whose row sum is 1 by Gauss's formula. The ratio of \(F\) to \(p_t\) is
\[
 \frac{\Gamma(t+k+b)^2}{\Gamma(t+k)^2}
 \frac{\Gamma(k+1)}{\Gamma(k+b+1)}
 \frac{\Gamma(2t+k+a)}{\Gamma(2t+k+1)}.
\]
By Stirling ratio bounds this is bounded above by \(C(1+t/(k+1))^b\) for \(t\ge1,k\ge0\), and for \(k\ge Mt\) it is uniformly \(1+O(1/M)+o_{t\to\infty}(1)\). Indeed the leading product is \([(t+k)^2/((k+1)(2t+k))]^b\). For any fixed \(M\) the mass \(\sum_{k<Mt}p_t(k)\) is exponentially small. To see this, \(p_t\) is the negative-binomial mixture
\[
p_t(k)=\mathbb E\!\left[(t)_k U^k(1-U)^t/k!\right],\qquad U\sim {\rm Beta}(t,a),
\]
as is verified by integrating. For \(U\ge1-\varepsilon\), the pgf at \(1/2\) bounds that conditional mass by \((2^{M+1}\varepsilon)^t\); choose \(\varepsilon<2^{-M-1}\). The beta probability of \(U<1-\varepsilon\) is bounded by a polynomial in \(t\) times \((1-\varepsilon)^t\). The potentially polynomial \(O(t^b)\) ratio on \(k<Mt\) therefore causes no contribution. Then let \(M\to\infty\). This argument establishes the row limit independently, without asymptotic assumptions about nearby Chu–Zhang formulas.

For \(a=1/4,b=3/4\), write \(E(x)=\sum_{k\ge0}F(x,k)\) and \(W(x)=\sum_{n\ge0}g(n+x)\). At \(k=0\), \(R(t,0)=-3(48t^2+32t+3)/(64t^2(2t+1))\). Two gamma duplications and \(\Gamma(7/4)\Gamma(1/4)=3\pi\sqrt2/4\) give exactly \(G(t,0)=-\pi\sqrt2\,g(t)/16\). Thus
\[
                 W(x)=\frac{8\sqrt2}{\pi}\left[1-E(x)\right]. \tag{1}
\]
The series \(W\) converges normally near zero by its exponential rate \(1/4\), and \(E\) converges normally by the \(O(k^{-5/4})\) gamma-ratio bound uniform on a small closed disk. Hence the equality extends to complex \(x\) near zero and differentiating gives the requested series. No differentiation of the row limit itself is used.

## 2. The two nonzero boundary coefficients

Set \(\Psi(z)=\psi(z)+\gamma\) and \(B_0=\Gamma(1/4)\Gamma(3/4)=\pi\sqrt2\). The removable factor \(1/\Gamma(x)^2=x^2/\Gamma(1+x)^2\) shows \(E(0)=E'(0)=0\) and gives
\[
[x^2]E=\sum_{k\ge0}A_k,\qquad [x^3]E=2S,\quad
A_k=\frac{\mathrm B(k+3/4,1/4)}{k+3/4},\quad
S=\sum_{k\ge0}A_k\big[\Psi(1/4)+\psi(k+3/4)-\psi(k+1)\big].
\]
Here \(\mathrm B\) denotes Euler's beta function. To evaluate both, for \(c=3/4\) introduce
\[
 T(\epsilon)=\sum_{k\ge0}\frac{\mathrm B(k+c+\epsilon,1-c)}{k+c}
 =\mathrm B(c+\epsilon,1-c)\int_0^1 z^{c-1}\,{}_2F_1(1,c+\epsilon;1+\epsilon;z)\,dz.
\]
The beta and hypergeometric manipulations are valid near \(\epsilon=0\) by normal convergence (or first take real positive \(\epsilon\)). Euler's transformation of the integrand gives exactly
\[
 T(\epsilon)=\mathrm B(c+\epsilon,1-c)B_0\,
 {}_3F_2(c,1-c,\epsilon;1,1+\epsilon;1).
\]
Therefore \(T(0)=B_0^2=2\pi^2=[x^2]E\). Also \(S=T'(0)+\Psi(1-c)T(0)=B_0^2[-6\log2+K]\), where the \(-6\log2\) follows from digamma duplication twice and
\[
 K=\int_0^1\frac{{}_2F_1(c,1-c;1;z)-1}{z}\,dz.
\]
For the last assertion simply differentiate \((\epsilon)_n/(1+\epsilon)_n=\epsilon/(\epsilon+n)\) for \(n\ge1\) in the normally convergent \({}_3F_2\). The \({}_2F_1\) integral is the resulting coefficient sum.

## 3. Elementary Clausen evaluation of K

The [Mehler–Dirichlet formula, NIST DLMF 14.12.1](https://dlmf.nist.gov/14.12.E1) identifies
\[
 {}_2F_1(c,1-c;1;\sin^2(\theta/2))
 =\frac{\sqrt2}{\pi}\int_0^\theta\frac{\cos((c-1/2)u)}{\sqrt{\cos u-\cos\theta}}\,du .
\]
Subtract the same formula at \(c=0\), where the hypergeometric function is 1, and write \(z=\sin^2(\theta/2)\). The cosine difference is nonnegative for \(0<u<\pi\) at \(c=3/4\), so Tonelli justifies swapping integrations. For \(s=\sin^2(u/2)\), the inner integral is
\(\int_s^1 dz/(z\sqrt{z-s})=(\pi-u)/\sin(u/2)\). Consequently
\[
 K=\frac1\pi\int_0^\pi (\pi-u)\frac{\cos(u/4)-\cos(u/2)}{\sin(u/2)}\,du .
\]
Putting \(t=u/4\) makes the quotient \(1/(2\sin t)-\cot2t=\tfrac12(d/dt)\log[\tan(t/2)/\sin 2t]\). Since \(\tan(t/2)/\sin2t=1/[2\cos t(1+\cos t)]\), subtract its logarithm at \(t=0\) before integrating by parts. This yields
\[
 K=-\frac8\pi\int_0^{\pi/4}[\log\cos t+2\log\cos(t/2)]\,dt
 =6\log 2-\frac4\pi[\mathrm{Cl}_2(\pi/2)+4\mathrm{Cl}_2(3\pi/4)].
\]
Here \(\mathrm{Cl}_2(\theta)=\sum_{m\ge1}\sin(m\theta)/m^2\); one can use its derivative \(-\log|2\sin(\theta/2)|\) away from multiples of \(2\pi\). The even part of \(\mathrm{Cl}_2(3\pi/4)\) equals \(-\mathrm{Cl}_2(\pi/2)/4\); its odd part equals \(L/\sqrt2\), directly from sine values on odd residue classes mod 8. Hence
\[
 K=6\log2-\frac{8\sqrt2}{\pi}L,\qquad S=-16\sqrt2\pi L,\qquad
 E(x)=2\pi^2x^2-32\sqrt2\pi L\,x^3+O(x^4).
\]
Equation (1) now proves \(W'(0)=0\), \(W''(0)=-32\sqrt2\pi\), and \(W'''(0)=3072L\), as claimed.

## Priority and reproducibility

Sun explicitly credits the unshifted \(W(0)=8\sqrt2/\pi\) to **Wenchang Chu and Wenlong Zhang**, *Accelerating Dougall's 5F4-sum and infinite series involving π*, Math. Comp. 83 (2014), Example 82, [DOI 10.1090/S0025-5718-2013-02701-9](https://doi.org/10.1090/S0025-5718-2013-02701-9). This is not an Au example. [Chen and Chu, *q-Analogues of π-Series*, Corollary 2.3 and A3](https://cdm.ucalgary.ca/article/download/73497/57196) also record the same unshifted specialization and trace the corresponding q-analogue to Guo–Zudilin. The q-generalization varies complementary upper Pochhammer parameters in opposite directions, not the continuous \(k+x\) shift here. Au's general Gauss seed is credited as an ingredient, not cited as a preexisting evaluation of these Taylor coefficients. Targeted arXiv and web exact conjecture, coefficient, and derivative queries, along with inspecting the scope of arXiv:2607.27229v2 and arXiv:2609.22304v2, found no direct prior evaluation of this triple. The older Chu–Zhang PDF itself was unavailable through the open-source fetch (AMS 403); its exact unshifted example is supported both by Sun and the parallel Chen–Chu derivation.

Independent rational and numerical replay: the independent replay script verifies the meromorphic WZ identity over the rational function field with \(a\) free, then directly computes 160 terms of the original gamma derivative sums to high precision. The proof does not use numerical evidence.
