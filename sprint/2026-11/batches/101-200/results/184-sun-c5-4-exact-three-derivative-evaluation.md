# Sun C5.4 exact three-derivative evaluation

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Full intended derivative triple (0,−18√3π,2187 L₋₃(2)), with the WZ identity and boundary factors.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 Conjecture 5.4: positive 729 shift, full intended derivative triple

**Result (2026-11-28):** The order-1, order-2 and order-3 derivative sums are exactly \(0,-18\sqrt3\,\pi,2187L_{-3}(2)\). [Sun's Conjecture 5.4, section 5](https://arxiv.org/html/2603.29973v3#S5) labels the last derivative as a second derivative a second time, as it does in some adjacent displays; the substantive intended third-derivative statement is proved, not rejected on the typo. At integer \(k\), the factorial ratio equals both \(\binom{3k}{k}^2\binom{4k}{k}\) as in Remark 5.4 and \(\binom{3k}{k}\binom{4k}{2k}\binom{2k}{k}\).

Let \(P(t)=66t^2+37t+4\), \(g(t)=P(t)\Gamma(3t+1)\Gamma(4t+1)/((2t+1)729^t\Gamma(t+1)^3\Gamma(2t+1)^2)\), \(L=L_{-3}(2)=\sum_{n\ge0}[(3n+1)^{-2}-(3n+2)^{-2}]\), and \(W(x)=\sum_{n\ge0}g(n+x)\). For complex \(x\) in any small closed disk around zero, Stirling gives normal convergence of \(W\), with exponential rate \(16/27\) times polynomial growth, so \(W^{(r)}(0)\) is the corresponding sum.

## 1. Exact shifted WZ identity

Use [Au, *Wilf–Zeilberger seeds and non-trivial hypergeometric identities*, arXiv:2312.14051, Example XVI and Lemma 5.4](https://arxiv.org/html/2312.14051). It evaluates the nonzero row-limit of the four-parameter kernel; the following independent certificate identifies the needed continuous diagonal shift precisely.

Set
\[
F(t,k)=\frac{4^t\Gamma(k+2/3)\Gamma(k+1/3)\Gamma(2k-3t+1)\Gamma(t+4/3)(t-2k-1)\Gamma(2t+1/2)}
{\Gamma(t)\Gamma(k-t+5/3)\Gamma(1/3-t)\Gamma(t+1/2)\Gamma(k-t+4/3)\Gamma(2k+t+2)}.
\]
Put \(G(t,k)=R(t,k)F(t,k)\), with
\[
R(t,k)=\frac{(2k+t+1)(3k-3t+1)(3k-3t+2)
(72k^2t-216kt^2-108kt+198t^3+243t^2+86t+8)}
{81t(2t+1)(2k-3t)(2k-3t-1)(2k-3t-2)(2k-t+1)}.
\]
This is an exact WZ pair: \(F(t+1,k)-F(t,k)=G(t,k+1)-G(t,k)\). To check by rational polynomial arithmetic, the ratios \(U=F(t+1,k)/F(t,k)\), \(V=F(t,k+1)/F(t,k)\) are
\[
U=-\frac{2(2k-t)(3t+2)(3t+4)(4t+1)(4t+3)(3k-3t+1)(3k-3t+2)}{81t(2k-3t)(2t+1)(2k-3t-2)(2k-3t-1)(2k-t+1)(2k+t+2)},
\]
\[
V=\frac{(3k+1)(3k+2)(2k-3t+1)(2k-3t+2)(2k-t+3)}
{(2k-t+1)(2k+t+2)(2k+t+3)(3k-3t+4)(3k-3t+5)}.
\]
Expanding common denominators verifies \(VR(t,k+1)-R(t,k)=U-1\). Exact SymPy replay: the independent replay script.

Take a nonzero small real \(x\), say \(0<|x|<1/24\), and use \(t=n+x\). For fixed \(t\) on this progression the row \(F(t,k)=O_t(k^{-2-2t})\) and \(G(t,k)=O_t(k^{-1-2t})\) as \(k\to\infty\). The telescoping identity thus gives
\[
\sum_{n\ge0}G(n+x,0)=\sum_{k\ge0}F(x,k)-\lim_{n\to\infty}\sum_{k\ge0}F(n+x,k).
\]
Au's displayed Example XVI kernel at \((a,b,c,d)=(0,x,-3x,0)\) equals \(4^{-x}F(n+x,k)\), exactly (including the linear factor). Its Lemma 5.4 row limit is \(4^{-b}\csc(\pi c)\sin(\pi(-2a+2b+c-2d+1/3))\), giving
\[
\lim_{n\to\infty}\sum_{k\ge0}F(n+x,k)=-\frac{\sin(\pi(1/3-x))}{\sin(3\pi x)}.
\]
For the other endpoint \(k=0\), \(R(t,0)=(t+1)(3t-2)(3t-1)P(t)/(243t^2(t-1)(2t+1)(3t+1))\). Gamma reflection in \(\Gamma(1-3t),\Gamma(1/3-t),\Gamma(4/3-t),\Gamma(5/3-t)\), followed by triplication and duplication, gives
\[
G(t,0)=\frac{8\pi}{81\sqrt3}\bigl(3/4-\sin^2(\pi t)\bigr)\frac{\sin(\pi(1/3-t))}{\sin(3\pi t)}g(t).
\]
For example the reflection factor \(\sin(\pi(4/3-t))\sin(\pi(5/3-t))=3/4-\sin^2(\pi t)\), the other reflected ratio is \(\Gamma(1-3t)/\Gamma(1/3-t)=\sin(\pi(1/3-t))\Gamma(t+2/3)/(\sin(3\pi t)\Gamma(3t))\), and the identity \(\Gamma(2t+1/2)/\Gamma(t+1/2)=4^{-t}\Gamma(4t+1)\Gamma(t+1)/\Gamma(2t+1)^2\) cancels \(4^t\). All sine quotients on the edge are unchanged by \(t\mapsto t+1\).

Consequently with \(E(x)=\sum_{k\ge0}F(x,k)\) one has the exact continuous formula
\[
 W(x)=\frac{81\sqrt3}{8\pi}\frac{1}{3/4-\sin^2\pi x}
 \left[1+\frac{\sin(3\pi x)}{\sin(\pi/3-\pi x)}E(x)\right]. \tag{*}
\]
All terms extend holomorphically across \(x=0\); uniform gamma ratios for small \(x\) yield local normal convergence for \(E\). Formal expansion uses no differentiation of a nonuniform large-\(n\) limit.

## 2. Exact boundary coefficients (residue proof, independently checked)

Let \(a=1/3\), \(b=2/3\), \(M=\pi/\sqrt3\), \(A(z)=1/(z+a)-1/(z+b)\) and \(\Psi(z)=\psi(z)+\gamma\). From the gamma kernel,
\[
F(x,k)=-xA(k)[1+xB(k)+O(x^2)],
\quad
B(z)=\Psi(z+a+1)+\Psi(z+b+1)-2\Psi(2z+1)-2\Psi(2z+2)+3-M-3\log3.
\]
Here \(\Psi(a)=-M/2-(3/2)\log3\), \(\Psi(b)=M/2-(3/2)\log3\), by triplication and reflection. The \(4^x\) in \(F\) cancels the \( -2\log 2\) from \(\Psi(1/2)\). Immediately \([x]E=-\sum_k A(k)=-M\).

Define \(H(z)=B(z)-\tfrac12[(z+a)^{-1}+(z+b)^{-1}]\),
\[
D(z)=-4\pi\cot(2\pi z)+\pi\cot(\pi(z+a))+\pi\cot(\pi(z+b)),\qquad J(z)=H(z)+D(z)/2.
\]
The digamma shift and reflection formulas give \(H(-1-z)=H(z)+D(z)\); \(D\) is odd under this reflection, so \(J\) is even. Thus \(\mathcal R(z)=A(z)J(z)\pi\cot(\pi z)\) is reflection-odd about \(-1/2\), and its reflected poles have equal residues. On symmetric expanding squares centered at \(-1/2\), vertical edges a fixed distance from the real pole progressions (e.g. half-widths \(N+1/12\)), the contour function is \(O(\log N/N^2)\), by using symmetry to reduce to the right half where fixed-shift digamma has sectorial logarithmic growth. Therefore the total right-half residue sum is zero. The center has no pole: the possible simple pole in \(J\) is killed by the cotangent's zero there. The right-half residues are:

* At each integer \(k\ge0\), \(D(z)/2=-1/(z-k)+O(z-k)\), and \(\pi\cot\pi z=1/(z-k)+O(z-k)\). The residue is \(A(k)H(k)-A'(k)\).
* At right-half noninteger half-integers the cotangent vanishes and all poles in \(J\) are at most simple.
* At \(n-a,n-b\) for \(n\ge1\), \(J\) has residue \(1/2\) from the corresponding shifted cotangent. Pairing both progressions gives combined sum
  \[
  \frac{\pi}{2\sqrt3}\sum_{n\ge1}\left(\frac1{n-a}+\frac1{n+a}-\frac2n\right)
  =\frac32M(\log3-1)
  \]
  by the digamma shifts.
* At \(z=-a\), the residues within \(J\) from \(\Psi(z+a)\), the half rational correction, and \(D/2\) are \(-1,1/2,1/2\), so \(J\) is regular. Inserting constants gives \(J(-a)=-3/2-M+(3/2)\log3\). Thus the residue of \(\mathcal R\) is \(-M J(-a)=M^2+(3/2)M(1-\log3)\).

The last two bullets sum to \(M^2\). It follows that \(-\sum A(k)H(k)=M^2-\sum A'(k)=M^2+9L\). Since \(\sum A(k)[(k+a)^{-1}+(k+b)^{-1}]=9L\), this gives
\[
 E(x)=-Mx+\left(M^2+\frac92 L\right)x^2+O(x^3).
\]

Now \(1/(3/4-\sin^2\pi x)=(4/3)(1+(4/3)\pi^2x^2+O(x^4))\) and \(\sin(3\pi x)/\sin(\pi/3-\pi x)=2\sqrt3\,\pi x+2\pi^2x^2+O(x^3)\). Substituting in (*) yields
\[
 W(0)=\frac{27\sqrt3}{2\pi},\qquad W'(0)=0,\qquad
 W''(0)=-18\sqrt3\,\pi,\qquad
 W'''(0)=486(M^2+\tfrac92L)-162\pi^2=2187L.
\]

## 3. Independent real-integral check of the boundary coefficient

Here is a second evaluation of the only nontrivial constant above. Put \(T=\sum A(k)(B(k)+M)\), \(w(t)=1/(1+t+t^2)\), \(U_r(t)=\sum_{n\ge1,\ n\equiv r\pmod3}t^n/n\). From \(A(k)=3\int_0^1 t^{3k}(1-t)\,dt\), summing the digammas as shifted harmonic series gives
\[
T=3\int_0^1 w(t)\left[
3U_1(t)/t+3U_2(t)/t^2+3-6\log3+2\log(1-t^3)
+(t^{3/2}+t^{-3/2})\log\frac{1-t^{3/2}}{1+t^{3/2}}\right]dt.
\]
For the even/odd harmonic part, with \(y=t^{3/2}\), the two generating functions for \(H_{2k}\), \(H_{2k+1}\), multiplied by \(1-y^2\), are respectively \(-[(1+y)\log(1-y)+(1-y)\log(1+y)]/2\) and \(-[(1+y)\log(1-y)-(1-y)\log(1+y)]/(2y)\). For the first terms use \(U'_1=1/(1-t^3)\), \(U'_2=t/(1-t^3)\), \(d=U_1-U_2\), \(d'=w\), \(d(1)=M/3\), and \(U_1=-\log(1-t)/3+\log(1+t+t^2)/6+d/2\). Integrating by parts, or differentiating the stated primitives, gives
\[
\int_0^1 w(t)\left(U_1/t+U_2/t^2\right)dt=M/3+L-(M/6)\log3+J_0/3,
\quad J_0=\int_0^1 w(t)\log(1-t^3)\,dt .
\]
In detail, the decompositions \(w/t=1/t-(t+1)w\) and \(w/t^2=1/t^2-1/t+tw\) leave a term \(\int d/t=L\), a boundary \([U_1-U_2/t]_0^1=M/3\), and a term \(-\int w(U_1+td)=J_0/3-(M/6)\log3\).

In the last term of \(T\), set \(t=s^2\). The factor \(2(s^4+s^{-2})/(1+s^2+s^4)\) equals \(2+2/s^2-4(1+s^2)/(1+s^2+s^4)\). The first part against \(\ell(s)=\log((1-s^3)/(1+s^3))\) integrates by parts with primitive \(2(s-1/s)\) to \(-2M\); boundary terms vanish at both ends. Therefore
\[
 T=9L-\tfrac{15}{2}M\log3+9J_0-12V_0,
 \qquad V_0=\int_0^1\frac{1+s^2}{1+s^2+s^4}\log\frac{1-s^3}{1+s^3}\,ds .
\]
For \(J_0\), put \(t=\sin\theta/\sin(\pi/3-\theta)\), so \(w(t)dt=2d\theta/\sqrt3\) and \(0\le\theta\le\pi/6\). Then \(1-t^3=(3\sqrt3/4)\sin(\pi/6-\theta)/\sin^3(\pi/3-\theta)\). Integrate with \((d/d\theta)\mathrm{Cl}_2(2\theta)=-2\log(2\sin\theta)\), and \(\mathrm{Cl}_2(\pi/3)=\frac32\mathrm{Cl}_2(2\pi/3)=(3\sqrt3/4)L\) from the absolutely convergent sine series. This gives \(J_0=(M/2)\log3-\tfrac32L\).

For \(V_0\), put \(s=(1-t)/(1+t)\). The measure becomes \([1/(t^2+3)+1/(1+3t^2)]\,dt\) and the logarithm becomes \(\log(t(3+t^2)/(1+3t^2))\). Scale the first component by \(t/\sqrt3\) and the second by \(\sqrt3 t\); the first logarithm at the reciprocal argument is the negative of the second. Thus inversion in the first component followed by \(v=\tan\phi\) gives
\[
 V_0=\frac1{\sqrt3}\left(2\int_0^{\pi/3}-\int_0^{\pi/2}\right)
 \left[\log\tan\phi+\log(5+4\cos2\phi)-\log(3\sqrt3)\right]d\phi .
\]
The log-tangent contribution inside parentheses is \(-\mathrm{Cl}_2(2\pi/3)-\mathrm{Cl}_2(\pi/3)\). The quadratic-log contribution is \((\pi/3)\log 2-2\operatorname{Im}\mathrm{Li}_2(-e^{2\pi i/3}/2)\), by its uniformly convergent Fourier expansion. For \(z=-e^{2\pi i/3}/2=1/4-i\sqrt3/4\), the triangle \(0,1,z\) lies below the real axis and its angles are \(\pi/3,\pi/6,\pi/2\). The standard Bloch–Wigner triangle identity gives
\(\operatorname{Im}\mathrm{Li}_2(z)-(\pi/6)\log2=-[\mathrm{Cl}_2(2\pi/3)+\mathrm{Cl}_2(\pi/3)]/2\), since \(\arg(1-z)=\pi/6\). Therefore the two nonconstant logarithm contributions cancel, leaving \(V_0=-(M/4)\log3\). It follows that \(T=-9L/2\), independently giving \([x^2]E=M^2+9L/2\).

## Source and priority scope

Au's paper already proves \(W(0)\) and a several-parameter WZ bridge, and evaluates two different first-harmonic directions explicitly. It does **not** list these three continuous-shift derivatives or evaluate the needed second coefficient of the boundary kernel. The proof above specializes and certifies the existing bridge, then explicitly evaluates that coefficient. The existing general bridge is marked prominently to distinguish what is new. It is not enough to cite the zeroth-order formula alone. Exact source-title/identifier, coefficient fingerprints, the balanced-gamma followups [arXiv:2607.27229v2](https://arxiv.org/html/2607.27229v2) and [arXiv:2607.15303](https://arxiv.org/abs/2607.15303), and targeted public proof registry queries did not turn up a direct published evaluation of this triple. Small numerical independent replay from the original gamma quotient and symbolic certificate live in the independent replay script. No external write.
