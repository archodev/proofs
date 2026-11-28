# Thin-ellipse tip profile and minimum signed-density asymptotic

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 2, both parts: explicit convergent tip profile and min ρ=(a/b)(min P+o(1)) with min P<0.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Thin ellipse: exact tip profile and negative \(a/b\) scaling of the minimum

**Result (2026-11-28).** Let \(\kappa=b/a\downarrow0\), and let \(\rho_\kappa(t)\,dt\) be the unique signed equilibrium measure of the distance kernel on \(E_{a,b}\), pulled back by \(x(t)=(a\cos t,b\sin t)\), so its angular mean is \(1/(2\pi)\). Then
\[
 \sup_{|x|\le\pi/(2\kappa)}
 \big|\kappa\rho_\kappa(\kappa x)-P(x)\big|\ \longrightarrow\ 0,
 \qquad
 \min_t \rho_\kappa(t)=\kappa^{-1}\,[m+o(1)] ,
 \qquad m=\min_{x\in\mathbb R}P(x)<0 .
\]
The same profile occurs at the other major tip. The even continuous function \(P\), which tends to zero at infinity, and hence the leading negative constant \(m\), have the exact uniformly convergent integral-series formulas below. No numerical profile or asymptotic fit enters the proof. For physical arclength density, multiply instead by \(a\kappa^2\) to obtain profile \(P(x)/\sqrt{1+x^2}\) and the corresponding leading negative minimum constant; the body scale \(a\) has no effect on angular density.

**Target and priority.** [Finch, arXiv:2611.31045v1 §7 item 2](https://arxiv.org/html/2611.31045v1#S7) asks both how the minimum of the signed angular density behaves as \(b/a\to0\) and whether a fixed tip profile exists under \(t\mapsto(a/b)t\). The asymptotic above answers both. The abstract limiting profile is specified by a convergent resolvent series, not claimed to have a closed elementary expression or a precisely located minimizing point. Finch §§5.3–5.6 provide numerical motivation only. Exact searches by paper title, author, thin profile, parabolic blowup and kernel found no prior result; [arXiv history](https://arxiv.org/abs/2611.31045) showed v1 only. Existing near-round and discretized results are not this singular regime. This is not a novelty guarantee.

## 1. Explicit exact formula for the profile

Put \(v(x)=\sqrt{1+x^2}\), and define
\[
 s_\infty(x,y)=
 \frac{|x+y|}{8v(x)\,[1+(x-y)^2/4]^{3/2}},\qquad
 S_\infty h(x)=\int_{\mathbb R}s_\infty(x,y)h(y)\,dy,
\]
\[
 u(x)=|x|\sqrt{1+x^2/4}-x^2/2,\qquad
 f_\infty(x)=-\frac{u'(x)}{4v(x)}\quad(x\ne0),\quad f_\infty(0)=0,\qquad
 L_\infty=(I-S_\infty)/2.
\]
With the common point convention at the jump, the odd primitive and the even density profile are
\[
 H_\infty=\frac12\sum_{n\ge0}L_\infty^n f_\infty,\qquad
 P(x)=f_\infty'(x)-
       \frac12\sum_{n\ge0}\int_{\mathbb R}
          \partial_x s_\infty(x,y)\,(L_\infty^n f_\infty)(y)\,dy .
\]
At the origin use either equal one-sided limits for \(P\) (not the distributional derivative across the jump). Both displayed series converge uniformly. In particular, \(\displaystyle m=\min_{\mathbb R}P\) is a specification in elementary kernels and uniformly convergent integrations; no inversion of an unverified limit operator is needed. The primitive has \(H_\infty(0+)=-1/4\), \(H_\infty(0-)=1/4\), \(H_\infty(\pm\infty)=0\), and \(P=H_\infty'\) away from the jump. Thus \(\int_0^\infty P(x)\,dx=1/4\) in the improper sense (absolute integrability need not be assumed for the proofs below).

## 2. Exact primitive equation on the thin ellipse

Normalize \(a=1\), which only divides all distances by a constant. In the subsequent proof \(0<\kappa\le1/64\) suffices. Write
\[
 q_\kappa(t)=\sqrt{\sin^2t+\kappa^2\cos^2t},\qquad
 K_\kappa(t,s)=2|\sin((t-s)/2)|\,q_\kappa((t+s)/2).
\]
The distributional mixed derivative on the angle circle is
\[
 \partial_t\partial_s K_\kappa(t,s)
 =-2q_\kappa(t)\delta_{t=s}+B_\kappa(t,s),\qquad
 B_\kappa(t,s)=
 \frac{\kappa^2|\sin((t-s)/2)|}{2q_\kappa((t+s)/2)^3}.
\]
Indeed with \(d=(t-s)/2,\ m=(t+s)/2\), the mixed derivative is \((\partial_m^2-\partial_d^2)/4\); use \(q_\kappa''+q_\kappa=\kappa^2/q_\kappa^3\), and the cusp in \(|\sin d|\) contributes exactly the diagonal delta. Integrating the mixed derivative over its periodic second argument gives zero, so \(B_\kappa/(2q_\kappa)\) has row mass one.

Let \(\mu_0=(\delta_0+\delta_\pi)/2\) be the two-tip law and \(U_0(t)=\int K_\kappa(t,s)d\mu_0(s)\). Denote by \(S_\kappa\) the reflected positive Markov operator with angle-circle density
\[
 s_\kappa(t,s)=\frac{\kappa^2|\sin((t+s)/2)|}
                   {4q_\kappa(t)q_\kappa((t-s)/2)^3}.
\]
All integrals in the angle variable use ordinary \(ds\), not normalized circle measure. This is exactly the preceding row kernel with \(s\) reflected. It commutes with reflection \(t\mapsto-t\) and with simultaneous \(\pi\)-translation. On an odd function it is minus the unreflected operator.

If a measure is \(d\mu_0+dH_\kappa\) with \(H_\kappa\) odd and \(\pi\)-periodic, differentiation and integration by parts give for its potential \(U\) away from the two tips
\[
 U'(t)=U_0'(t)+2q_\kappa(t)\big[H_\kappa(t)+S_\kappa H_\kappa(t)\big].
\]
Thus the signed equilibrium equation is
\[
 (I+S_\kappa)H_\kappa=f_\kappa,\qquad
 f_\kappa(t)=-U_0'(t)/(2q_\kappa(t)).
\]
The value \(f_\kappa=0\) is assigned at the two tips, the mean of the one-sided values. This equation can be used to construct the signed equilibrium, rather than assuming its existence. The inversion in §3 yields a bounded odd, \(\pi\)-periodic solution. As \(|U_0'|\le q_\kappa\) by the speed bound on each distance, \(\|f_\kappa\|_\infty\le1/2\). The integral part \(S_\kappa H_\kappa\) is \(C^1\) (§4), while \(f_\kappa\) is smooth away from the tips and jumps from \(+1/4\) to \(-1/4\) at each (the derivative of the one contributing cusp has right value \(\kappa/2\), and \(q_\kappa(0)=\kappa\)). By oddness the integral part is zero at the tip. Thus \(dH_\kappa+d\mu_0\) has no atoms, and its angular density is \(H_\kappa'(t)\) extended continuously to the tips by the equal one-sided derivatives. It has mass one by periodicity, and the displayed derivative identity makes its potential constant. The integration by parts identity holds for this continuous piecewise derivative and the explicit jumps; distributional differentiation is also sufficient. Strict conditional negative definiteness of Euclidean distance (Finch Lemma A.2 via Crofton) and energy expansion make this the unique signed maximizer.

## 3. Uniform bounded inversion from overlap of one- and two-step rows

The important estimate is
\[
 \left\|\left[(I-S_\kappa)/2\right]^2\right\|_{\infty\to\infty}
 \le 1-\eta\qquad(0<\kappa\le1/64)
\]
for an absolute \(\eta>0\). This controls the inverse despite geometric degeneration of the ellipses.

Here is a concrete uniform overlap proof. Given starting angle \(t\), let \(D=\mathrm{dist}(t,\pi\mathbb Z)\). If \(D\ge8\kappa\) choose direction \(\varepsilon=+1\). For any \(u=t+\varepsilon\kappa x\) with \(0\le x\le2\), and \(s=u+\varepsilon\kappa y\) with \(1\le y\le4\), the distance from \((u+s)/2\) to the nearest multiple of \(\pi\) is at least \(D-4\kappa\ge D/2\). Thus \(|\sin((u+s)/2)|\ge D/\pi\), whereas \(q_\kappa(u)\le\kappa+D+2\kappa\le(11/8)D\). If \(D<8\kappa\), choose \(\varepsilon\) pointing away from the nearest major tip (either direction at the tip). Under the same choices of \(u,s\), the midpoint is at distance between \(\kappa/2\) and \(12\kappa\) from that tip and remains in its nearest-tip half-neighborhood, so its sine in absolute value is at least \(\kappa/\pi\); also \(q_\kappa(u)\le11\kappa\). In both cases \(q_\kappa((u-s)/2)\le3\kappa\). Therefore for all these moves
\[
 s_\kappa(u,s)\ge \frac{a_0}{\kappa},\qquad a_0=10^{-4}
\]
(a smaller fixed constant would also suffice). In particular for \(s=t+\varepsilon\kappa y,\ 3\le y\le4\), the one-step density is at least \(a_0/\kappa\). The two-step density is at least \(a_0^2/\kappa\), by integrating \(u=t+\varepsilon\kappa x,\ 1\le x\le2\), for which the second offset \(y-x\) lies in \([1,3]\). The common interval has length \(\kappa\), so \(\int\min(2s_\kappa(t,s),s_\kappa^{(2)}(t,s))\,ds\ge a_0^2\). Since both rows have mass one, the total variation of \((\delta_t-2S_\kappa(t,\cdot)+S_\kappa^2(t,\cdot))/4\) is at most \(1-a_0^2/2\). This proves the claim with \(\eta=a_0^2/2\).

Put \(L_\kappa=(I-S_\kappa)/2\); \(\|L_\kappa\|\le1\), and
\[
 (I+S_\kappa)^{-1}=\frac12\sum_{n\ge0}L_\kappa^n,\qquad
 \|L_\kappa^n\|\le(1-\eta)^{\lfloor n/2\rfloor}.
\]
The identity follows by summing the geometric series of bounded operators. Work, for example, in the space of bounded Borel functions with sup norm so assigned point values at jumps are unambiguous. The same proof applies to \(S_\infty\) once its row mass one is shown in §4: on the real line use \(v(u)\le1+|u|\), the midpoint factor \(|u+s|/2\), and step scales in \([1,4]\) as above (split \(|t|\ge8\) versus \(|t|<8\)). One can use the same \(a_0\), since the denominator involving offset is at most \(3^3\) and the respective midpoint lower bounds are at least \(|t|/2\) or \(1/2\). This proves the uniformly convergent profile resolvent.

## 4. Convergence, localization, and the minimum

Here and below \(C\) denotes a positive absolute constant whose value may change. Let \(d(t,s)\in[0,\pi]\) be circular distance and \(D(t)=\mathrm{dist}(t,\pi\mathbb Z)\). Uniformly in the thinning family,
\[
 |s_\kappa(t,s)|+\kappa|\partial_t s_\kappa(t,s)|
 \le C\frac{\kappa}{(\kappa+d(t,s))^2}
\]
at every point of differentiability of the kernel, enough for integration. Indeed \(q_\kappa((t-s)/2)\ge C^{-1}(\kappa+d(t,s))\), \(q_\kappa(t)\ge\max(\kappa,|\sin t|)\), \(|q_\kappa'|\le1\), and the numerator sine is at most \(|\sin t|+d(t,s)/2\). For the derivative, a derivative of either denominator gives only an extra \(C/\kappa\), and differentiation of the absolute sine costs only a bounded factor in place of the numerator, with the factor \(\kappa/q_\kappa(t)\le1\) in the scaled derivative. The cusp as \(t+s\) crosses a multiple of \(2\pi\) is harmless for a first derivative: for each \(t\) it is a null set of \(s\), and the bounds are locally integrable uniformly. Therefore \(S_\kappa h\) is continuously differentiable for bounded Borel \(h\) by dominated difference quotients and continuity of the integrated derivative. The analogous estimates for \(s_\infty\), \(\partial_xs_\infty\) and \(S_\infty\) hold with \(d(t,s)\) replaced by \(|x-y|\) and scale 1. These also follow by passing to the limit of the bounds on compact coordinate sets.

The forcing and scaled derivative have uniform localization:
\[
 |f_\kappa(t)|\le C(1+D(t)/\kappa)^{-2},
 \qquad
 \kappa|f_\kappa'(t)|\le C(1+D(t)/\kappa)^{-3}
 \quad\text{away from the jumps, with one-sided extension.}
\]
For proof it is enough to use \(0<t\le\pi/2\) by symmetry. Put \(u=\sin(t/2),v=\cos(t/2)\), \(F(z)=z\sqrt{\kappa^2+(1-\kappa^2)z^2}\), so \(U_0=F(u)+F(v)\) and \(u^2+v^2=1\). If \(w=\sqrt{\kappa^2+(1-\kappa^2)z^2}\), then \(F'=w+(1-\kappa^2)z^2/w\), \(F''=2(1-\kappa^2)z/w+(1-\kappa^2)\kappa^2z/w^3\). Using \(w-z=\kappa^2(1-z^2)/(w+z)\) for \(0\le z\le1\), these give \(|F'-2z|\le C\kappa^2/(\kappa+z)\), \(|F''-2|\le C\kappa^2/(\kappa+z)^2\). Since \(u\) is comparable to \(t\), \(v\ge1/\sqrt2\), and \(q_\kappa(t)\) is comparable to \(\kappa+t\), subtract the constant \(u^2+v^2\) before differentiating \(U_0\), to obtain the asserted bounds for \(-U_0'/2q_\kappa\) and its derivative.

Now write \(t=\kappa x,s=\kappa y\). Direct substitution into the kernel gives
\[
 \kappa s_\kappa(\kappa x,\kappa y)\to s_\infty(x,y)
\]
locally uniformly; its \(x\)-derivative converges similarly on compact sets off the cusp line \(x+y=0\). Retaining that line as a null set in the \(y\)-integral does not affect convergence. With \(s\) represented in \([-\pi,\pi]\) and \(x\) in a fixed compact interval, \(d(\kappa x,\kappa y)\ge\kappa(|y|-|x|)\) when \(|y|>|x|\); this holds also if the shortest difference wraps across the end of the domain. Thus the tails of both rescaled kernels and derivatives are uniformly \(O((1+|y|-|x|)^{-2})\) for \(|y|>|x|\). Splitting a large compact \(y\)-interval and a small neighborhood of the cusp line if desired yields locally uniform convergence of the rows and derivative rows in \(L^1(dy)\), with kernels extended by zero outside the rescaled fundamental interval. In particular \(S_\infty\) is Markov. Also
\[
 \frac{U_0(\kappa x)-1}{\kappa^2}\to u(x)/2
\]
locally with derivatives from either side of zero: the same-tip distance converges after scaling to \(|x|\sqrt{1+x^2/4}\), and the opposite-tip difference to \(-x^2/2\), averaged by \(1/2\). This follows directly by the sine/cosine formulas, uniformly through the one-sided endpoints after factoring the absolute \(x\) out of the same-tip square root. As \(q_\kappa(\kappa x)/\kappa\to v(x)\), this proves \(f_\kappa(\kappa x)\to f_\infty(x)\) with their rescaled ordinary derivatives on compacts, including one-sided limits and the chosen point convention for the functions.

The row convergence implies that uniformly bounded families of rescaled functions converging locally uniformly are carried to locally uniformly converging functions by these operators (truncate \(y\) to a compact interval and then use the uniform row tails). Induct for each finite number of iterates \(L_\kappa^n f_\kappa\). The uniform geometric remainder from §3 then gives \(H_\kappa(\kappa x)\to H_\infty(x)\) locally uniformly, including the common jump convention. Differentiate the equation \(H_\kappa=f_\kappa-S_\kappa H_\kappa\) on either side, and use the derivative-row convergence just proved. This shows \(\kappa\rho_\kappa(\kappa x)\to P(x)\) locally uniformly, including the one-sided limit at 0. The formula for \(P\) in §1, and its uniform convergence, follow by differentiating the integral part and using the uniform \(L^1\) derivative-row bound and the geometric bound on the series. In particular \(P\) is continuous and even. The same reasoning shows \(H_\infty\) is odd with exactly the stated jump: \(f_\infty(0+)=-1/4\), and the integral part is continuous and odd, zero at 0.

The localization is uniform on the expanding domain, not just on fixed compact coordinates. Consider any bounded family \(h_\kappa\) uniformly tending to zero as \(D(t)/\kappa\to\infty\). \(S_\kappa h_\kappa\) also has this property: if \(D(t)\ge A\kappa\), on \(d(t,s)\le A\kappa/2\) one has \(D(s)\ge A\kappa/2\); on the complement the row mass is \(O((1+A)^{-1})\). Start with \(f_\kappa\), apply this to each finite \(L_\kappa^n f_\kappa\), and use the uniform geometric remainder to get localization of \(H_\kappa\). Apply the same argument with the scaled derivative kernel and the forcing derivative bound to \(H_\kappa'=f_\kappa'-(S_\kappa H_\kappa)'\). It follows that \(\kappa\rho_\kappa(t)\) tends uniformly to zero far from either scaled tip. Passing to the local limit gives \(P(x)\to0\) and \(H_\infty(x)\to0\) as \(|x|\to\infty\). Combining these far tails with local uniform convergence gives the uniform convergence on the expanding interval claimed at the beginning. Periodicity under a half-turn covers the full ellipse. Taking minima and then using \(m<0\) from §5 proves the leading asymptotic. For arclength density, \(d\ell=a q_\kappa(t)\,dt\) and \(\kappa/q_\kappa\le1\), so the same uniform convergence and tail argument applies after multiplying the pointwise limit by \(1/v(x)\).

## 5. The limiting minimum is strictly negative

Suppose for contradiction that \(P\ge0\). Since \(H_\infty\) tends to zero at both infinities and has jump \(-1/2\), the even law \(\theta=2P(x)\,dx\) is a probability and \(d\theta=\delta_0+2\,dH_\infty\). The derivative \(dH_\infty\) is now a finite signed measure, so integration by parts is legitimate. On the parabola \((x^2/2,x)\), put
\[
 D(t,s)=|t-s|\sqrt{1+(t+s)^2/4}.
\]
Its mixed derivative is \(-2v(t)\delta_{t=s}+B_\infty(t,s)\) with
\[
 B_\infty(t,s)=\frac{|t-s|}{4[1+(t+s)^2/4]^{3/2}},
\]
so reflecting \(B_\infty/(2v)\) gives exactly \(S_\infty\). For each \(t\), the distance difference \(D(t,s)-D(0,s)\) is bounded uniformly in \(s\) by target displacement, and \(\partial_tD(t,s)\) is bounded by \(v(t)\) away from the diagonal. The derivative in \(s\) of this last function has only the displayed integrable kernel and the delta. Thus one can differentiate integrated distance differences and integrate by parts against \(H_\infty\), with no boundary contribution since \(H_\infty\to0\). For \(t\ne0\) this gives
\[
 \begin{aligned}
 \frac{d}{dt}\left(\int[D(t,s)-D(0,s)]\,d\theta(s)-\frac{t^2}{2}\right)
 &=u'(t)+4v(t)\,[H_\infty(t)+S_\infty H_\infty(t)]\\
 &=0.
 \end{aligned}
\]
The expression in parentheses is continuous in \(t\) and zero at 0, hence always zero. This establishes the parabolic constant-potential difference equation without presupposing any moment of \(\theta\).

For \(t,s\ge0\) let \(p(v)=\sqrt{1+v^2/4}-v/2\) and
\[
 R(t,s)=\tfrac12\big[|t-s|p(t+s)+(t+s)p(|t-s|)\big].
\]
For random \(s=|X|\), \(X\sim\theta\), the difference identity above, averaged over \(\pm s\), says
\[
 E\big[R(t,s)-R(0,s)-\min(t,s)^2\big]=0.
\]
This follows by writing the parabolic chord length as its horizontal term \(|t^2-s^2|/2\) plus the transverse gain whose symmetric average is \(R\). Since \(v p(v)+p(v)^2=1\) and \(0<p(v)\le1\), set \(a=t+s,b=|t-s|\) to get \(R\le1+\min(t,s)\) (use \(b\,p(a)\le1\), \(a\,p(b)\le1+2\min(t,s)\)). Therefore \(E\min(t,s)^2\le1+\sqrt{E\min(t,s)^2}\), uniformly, so monotone convergence gives \(S=Es^2<\infty\).

Now \(W(t)=E D(t,X)-t^2/2\) itself is finite and constant, and
\[
 W(t)=-S/2+E(s^2-t^2)_++ER(t,s).
\]
Since \(R(t,s)\to1\) for each fixed \(s\) as \(t\to\infty\), and \(R\le1+s\), the constant is \(1-S/2\). Hence \(E(R-1)\le0\). The function \(p\) is decreasing and strictly convex, and pairing its larger value with larger weight gives
\[
 R(t,s)\ge\frac{a+b}{2}\,\frac{p(a)+p(b)}2
  \ge\frac{a+b}{2}\,p((a+b)/2)\ge t p(t)
\]
because \((a+b)/2=\max(t,s)\) and \(vp(v)=1-p(v)^2\) is increasing. Thus \(t^2(R-1)\ge-1\), and the fixed-\(s\) expansion \(p(v)=v^{-1}-v^{-3}+O(v^{-5})\) gives \(t^2(R-1)\to2s^2-1\). Fatou yields \(2S-1\le0\).

On the other hand \(W(0)=E\sqrt{s^2+s^4/4}\), so strict concavity of \(z\mapsto\sqrt{z+z^2/4}\) gives \(1-S/2\le\sqrt{S+S^2/4}\). Together with \(S\le1/2\) this forces \(S=1/2\) and equality in Jensen. Thus \(s=1/\sqrt2\) almost surely, and the even law \(\theta\) consists of equal masses at the two corresponding parameters. But that law has \(W(0)=3/4\) and \(W(1/\sqrt2)=1/\sqrt2-1/4\ne3/4\). Contradiction. Hence the continuous decaying function \(P\) has and attains a strictly negative global minimum. As it also has positive improper half-line integral \(1/4\), the parabolic profile genuinely changes sign.
