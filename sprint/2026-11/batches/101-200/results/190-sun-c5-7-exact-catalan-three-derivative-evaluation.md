# Sun C5.7 exact Catalan three-derivative evaluation

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S5).

**Verified scope:** Equation (5.8): exact values 0, −256π, and 24,576 times Catalan's constant.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sun 2603.29973v3 C5.7: mixed \(\Gamma(4x+1)\Gamma(6x+1)\), Catalan cubic derivative

**Complete intended triple.** [Sun, arXiv:2603.29973v3, §5, Conjecture 5.7, Eq. (5.8)](https://arxiv.org/html/2603.29973v3#S5) defines
\[
g(t)=\frac{(296t^2+182t+15)\Gamma(4t+1)\Gamma(6t+1)}
{(2t+1)2^{14t}\Gamma(t+1)\Gamma(2t+1)^3\Gamma(3t+1)},\qquad W(x)=\sum_{n\ge0}g(n+x).
\]
Then \(W'(0)=0,\ W''(0)=-256\pi,\ W'''(0)=24576G\), with \(G=\sum_{k\ge0}(-1)^k/(2k+1)^2\). The third derivative is mis-typeset as a repeated second derivative, but the intended third value is proved exactly. The already-known unshifted value \(W(0)=64/\pi\) is also recovered.

## 1. Exact positive-parameter Gauss WZ bridge

Let
\[
 F(t,k)=\frac{\Gamma(2t+1/2)}{\sqrt\pi\,\Gamma(t)}
 \frac{\Gamma(k+2t+1/2)\Gamma(k+3t+1/2)}
      {\Gamma(k+2t+1)\Gamma(k+4t+1)} .
\]
This is [Au's normalized Gauss seed, arXiv:2312.14051, §3.3(1)](https://arxiv.org/html/2312.14051) at parameters \((a,b,c,m)=(1/2,t+1/2,2t+1,k+2t)\), a different line from the repeated-pair C5.3/C5.6 bridge. Let \(G_0(t,k)=R(t,k)F(t,k)\), where
\[
\begin{aligned}
R(t,k)&=\frac{N(t,k)}{32t(k+2t+1)(k+4t+1)(k+4t+2)(k+4t+3)},\\
N(t,k)&=32k^5+(448t+208)k^4+(2688t^2+2432t+496)k^3\\
 &\quad +(8576t^3+11328t^2+4536t+536)k^2\\
 &\quad +(14208t^4+24448t^3+14472t^2+3408t+258)k\\
 &\quad +9472t^5+20032t^4+15728t^3+5612t^2+876t+45.
\end{aligned}
\]
Using the rising factorial \((z)_p\), the shift ratios are
\[
 U=\frac{(2t+1/2)_2(k+2t+1/2)_2(k+3t+1/2)_3}{t(k+2t+1)_2(k+4t+1)_4},\qquad
 V=\frac{(k+2t+1/2)(k+3t+1/2)}{(k+2t+1)(k+4t+1)}.
\]
By exact rational arithmetic \(VR(t,k+1)-R(t,k)=U-1\), i.e. \(\Delta_tF=\Delta_kG_0\). The rational replay computes this with no approximation. One also obtains \(R(t,0)=(296t^2+182t+15)/(64t(2t+1))\). Two gamma duplications at the edge \(k=0\) immediately give
\[
 G_0(t,0)=(\pi/64)g(t).
\]
For fixed real \(t>0\), \(F(t,k)=O(k^{-t-1})\), \(R(t,k)=O(k)\); hence \(G_0(t,k)\to0\). The row sum \(E(t)=\sum_{k\ge0}F(t,k)\) has the double beta integral
\[
 E(t)=C(t)\!\int_0^1\!\!\int_0^1
 \frac{(xy)^{2t}}{1-xy}\,
 \frac{[y(1-y)]^t\,dx\,dy}{\sqrt{x(1-x)y(1-y)}},
 \qquad C(t)=\frac{\Gamma(2t+1/2)}{\pi\Gamma(t+1/2)\Gamma(t)} .
\]
In fact \(F\) becomes this expression with \(1/(1-xy)\) replaced by \((xy)^k\), by two beta formulas. The same integral with the factor \((xy)^{2t}\) removed equals exactly 1: integrate in \(x\) using
\(\int_0^1 dx/[\sqrt{x(1-x)}(1-xy)]=\pi/\sqrt{1-y}\), then take the remaining beta integral. Also \(x^{2t}\le1\) gives the sharp convenient bound
\[
 E(t)\le \frac{\mathrm B(3t+1/2,t)}{\mathrm B(t+1/2,t)}\longrightarrow0
\]
by Stirling, with exponential rate \(27/64\). Telescoping over both indices proves for \(t>0\)
\[
 W(t)=\frac{64}{\pi}E(t). \tag{1}
\]

## 2. Normalized double beta expansion

Subtract the unshifted integral 1 from the above formula for \(E(t)\). The integrand then has \((xy)^{2t}-1\), which cancels the \(1-xy\) denominator at the only joint singular corner \(x=y=1\). On sufficiently small closed disks around \(t=0\), powers of logs through any fixed order are integrable with the displayed arcsine weights; away from that corner use powers \(\Re t>-1/10\). This provides holomorphic continuation and termwise Taylor extraction. Independently the shifted \(W\) series converges normally near zero with exponential rate \(27/64\), so (1) also holds at the level of Taylor series.

Put \(d\mu=dx\,dy/\sqrt{x(1-x)y(1-y)}\) and \(L_0=\log(xy)\). Since
\(C(t)=(t/\pi)(1-2t\log2+O(t^2))\), it follows that
\[
 E(t)=1+\frac2\pi I_1 t^2+\frac2\pi I_2 t^3+O(t^4),
\quad
 I_1=\int\frac{L_0}{1-xy}\,d\mu,\quad
 I_2=\int\frac{L_0^2+L_0(\log[y(1-y)]-2\log2)}{1-xy}\,d\mu .
\]
For the inner \(x\)-integral, put \(u=\sqrt{1-y}\), \(r=(1-u)/(1+u)\), \(x=\cos^2(\phi/2)\). After normalization by \(\pi/u\) the \(x\)-weight is the Poisson harmonic probability with real disk pole \(r\), since \(1-yx=((1+u)^2/4)(1-2r\cos\phi+r^2)\); the even dependence on \(\phi\) permits full-circle averaging. Sending the pole to zero by \(z=(r+w)/(1+rw)\) changes \(L_0\) to
\[
 \log r+2\Re[\log(1+w)-\log(1+rw)],\qquad |w|=1.
\]
The mean difference of analytic logs is zero and Parseval gives the variance \(2\sum_{j\ge1}(1-r^j)^2/j^2=2[\zeta(2)-2{\rm Li}_2(r)+{\rm Li}_2(r^2)]\). The boundary logs lie in \(L^2\), so this use of Parseval is legitimate (or take radial limits there).

Next put \(r=v^2\). The remaining \(y\)-measure times \(\pi/u\) becomes \(4\pi\,dv/(1-v^2)\) after reversing endpoints, and \(\log[y(1-y)]-2\log2=2\log v+2\log(1-v^2)-4\log(1+v^2)\). Thus
\[
 I_1=8\pi\int_0^1\frac{\log v}{1-v^2}\,dv=-\pi^3,\qquad
 I_2=4\pi I,\quad I=\int_0^1\frac{H(v)}{1-v^2}\,dv,
\]
where, using the elementary dilogarithm duplication,
\[
 H(v)=8\log^2v+4\log v\log(1-v^2)-8\log v\log(1+v^2)+2\zeta(2)+4{\rm Li}_2(-v^2).
\]

## 3. Exact Catalan integral, via a unit-quadrant contour

The first term of \(H\) integrates to \(14\zeta(3)\) by geometric expansion. The second term integrates to \(7\zeta(3)-\pi^2\log2\): substitute \(s=v^2\) to identify it with \(\partial_a\partial_b\mathrm B(a,b)|_{a=1/2,b=0}\) after removing its \(a\)-independent simple pole at \(b=0\); the value is \((\psi(1/2)+\gamma)\psi'(1/2)-\psi''(1/2)/2\). Also \({\rm Li}_2(-1)=-\zeta(2)/2\); integrate its difference from \({\rm Li}_2(-v^2)\) by parts with primitive \(\operatorname{atanh}v\). Both boundary terms vanish. Hence
\[
 I=21\zeta(3)-\pi^2\log2+8J,\qquad
 J=\int_0^1\log(1+v^2)\left(\frac{\operatorname{atanh}v}{v}-\frac{\log v}{1-v^2}\right)\,dv .
\]

Integrate the analytic differential
\[
 \log(1+z^2)\left(\operatorname{atanh}z\,dz/z-\log z\,dz/(1-z^2)\right)
\]
on the boundary of the unit quadrant with principal branches. One may take radius \(r<1\) and a tiny quadrant removed at zero, then pass to limits. Near \(z=1\) the quotient involving \(\log z\) is removable; at \(z=i\) and in \(\operatorname{atanh}\) at \(z=1\) there are only integrable logarithmic singularities. On arcs \(z=re^{i\theta}\) with \(r\ge1/2\), \(|1-z|\gg\theta\), \(|1+z^2|\gg\pi/2-\theta\), yielding dominating endpoint log bounds. The zero arc vanishes since \(\log(1+z^2)=O(z^2)\).

The real part of the outward imaginary-axis integral is \((\pi/2)U_0\), where
\[
 U_0=\int_0^1\frac{\log(1-v^2)}{1+v^2}\,dv
 =(\pi/4)\log2-G
\]
by \(v=\tan t\) and standard integrals of \(\log\cos t\). On the circular arc \(z=e^{i\theta}\), \(0<\theta<\pi/2\),
\(\log(1+z^2)=\log(2\cos\theta)+i\theta\),
\(\operatorname{atanh}z=\tfrac12\log\cot(\theta/2)+i\pi/4\),
and \(-\log z\,dz/(1-z^2)=i\theta\,d\theta/(2\sin\theta)\).
The real arc integral therefore equals
\[
 -\frac{\pi}{4}\int_0^{\pi/2}\log(2\cos\theta)d\theta
 -\frac12\int_0^{\pi/2}\theta\log\cot(\theta/2)d\theta
 -\frac12\int_0^{\pi/2}\frac{\theta^2}{\sin\theta}d\theta
 =-\frac32 V_0 ,
\]
where the first term is zero and \(V_0=\int_0^{\pi/2}\theta\log\cot(\theta/2)d\theta\); the last uses \(d\log\cot(\theta/2)/d\theta=-1/\sin\theta\) and zero boundary terms. Fourier expansion \(\log\cot(\theta/2)=2\sum_{n\ {\rm odd}}\cos(n\theta)/n\), or its Abel regularization, gives \(V_0=\pi G-7\zeta(3)/4\) by integrating each cosine once. With the contour counterclockwise, \(J=(\pi/2)U_0+(3/2)V_0=\pi G+(\pi^2/8)\log2-21\zeta(3)/8\). Thus \(I=8\pi G\), and
\[
 E(t)=1-2\pi^2t^2+64\pi G\,t^3+O(t^4).
\]
Inserting this into (1) proves the complete triple with exact factors.

## Priority and replay

Sun's Remark 5.7 credits the old unshifted value to **Wenchang Chu and Wenlong Zhang**, *Accelerating Dougall's 5F4-sum and infinite series involving π*, Math. Comp. 83 (2014), Example 59, [DOI 10.1090/S0025-5718-2013-02701-9](https://doi.org/10.1090/S0025-5718-2013-02701-9). Their exact classical base is repeated in [Xiaojing Chen and Wenchang Chu, Theorem 3.6, DOI 10.1142/S1793042121500056](https://www.researchgate.net/publication/343043704_q-Analogues_of_Guillera%27s_two_series_for_p2_with_convergence_rate_27_64). That paper supplies a q-generalization and an Abel acceleration but does not explicitly evaluate the three diagonal-shift derivatives; its featured e-direction fixes other q-parameters. The certificate here uses instead an elementary Gauss seed shift, combined with a double-arcsine moment and exact contour cancellation. Targeted exact queries for Sun's conjecture number, derivative coefficient 24576, the gamma fingerprint, and related papers produced no direct earlier statement of this triple. No novelty claimed for the base or classical ingredients.

The independent replay script checks the rational identity and one-edge polynomial in SymPy, then separately compares 210 terms of the original gamma-quotient derivative sums with the four exact values at 65-digit precision. No numeric evidence is required by the proof.
