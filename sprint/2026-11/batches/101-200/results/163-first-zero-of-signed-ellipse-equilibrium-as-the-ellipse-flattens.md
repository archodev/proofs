# First zero of signed ellipse equilibrium as the ellipse flattens

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 1 first-zero location: only the two minor-axis endpoints at κ*≈0.384598, and larger aspect ratios are strictly positive. Separate from the global no-reentry C7.1.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [ellipse-aspect-ratio-threshold-certificate.cpp](../replay/163/ellipse-aspect-ratio-threshold-certificate.cpp)
- [ellipse-threshold-middle-certificate.cpp](../replay/163/ellipse-threshold-middle-certificate.cpp)
- [ellipse-thin-dual-certificate.py](../replay/163/ellipse-thin-dual-certificate.py)

---

# Finch Conjecture 7.1: exact first zero on the minor axis, and a uniform thin-end obstruction

**Scope, 2026-11-28.** There is a uniquely defined first critical aspect ratio \(\kappa_* \in (55553/144447,27777/72223)\) (approximately .384598). As the aspect ratio decreases from 1, the first zeros of the signed density are **exactly the two ends of the minor axis**. The signed density is strictly positive everywhere for every \(\kappa>\kappa_*\); at \(\kappa_*\) it is nonnegative with just those two zeros; and \(M^+<M\) for \(1/3\le\kappa<\kappa_*\), as well as for every \(0<\kappa\le1/250\). **The all-ratio non-reentry assertion is not fully solved; the intermediate interval \(1/250<\kappa<1/3\) is uncovered apart from isolated ratios.** All three finite verifiers passed. No widespread numerical stability is assumed.

Primary [Finch, arXiv:2611.31045v1, §7 and Conjecture 7.1](https://arxiv.org/html/2611.31045v1#S7), with §§5.5–5.6 for numerics. It explicitly asks the first-zero location and conjectures a single threshold; it provides no determinant, derivative or interval certificate. Title/author and exact conjecture searches surfaced no exact prior, nor any newer arXiv version. Classical near-roundness results do not give this ratio or this location; this is not a novelty guarantee.

## 1. Signed equilibrium on any nondegenerate ellipse

Write \(\gamma\) in arclength and \(L(s,t)\) for the off-diagonal second derivative \(\partial_s^2|\gamma(s)-\gamma(t)|\). The unit-speed local chord expansion makes \(L\) continuous across the diagonal; the distributional derivative has an additional \(2\delta_t\). Therefore \(\int L(s,t)ds=-2\) by periodicity. The compact operator \(Tf=-\int L(s,t)f(t)dt/2\) on continuous functions preserves the integral. The Fredholm alternative gives a nonzero fixed function because the adjoint fixes the nonzero integral functional. Any fixed function has constant distance potential; if its total mass were zero, strict conditional negative definiteness (Finch Lemma A.2, or the standard Crofton proof) would force it to vanish. Normalize to mass 1. Constant potential and strict conditional negative definiteness identify this with the unique signed maximizing measure, and it inherits the ellipse reflection and half-turn symmetries. The probability maximum is attained, so \(M^+=M\) holds exactly when this signed density is nonnegative. Independently, any probability whose energy equals the signed supremum has constant potential: take directional variations of its measure in both signs towards each point mass.

## 2. Exact Fourier certificate through \(r=.45\)

For \(\gamma(t)=(a\cos t,b\sin t)\), let \(r=(a-b)/(a+b)=(1-\kappa)/(1+\kappa)\) and \(R=27/50=.54\). Let \(c_m>0\) be the binomial coefficients in \(\sqrt{1-z}=1-\sum_{m\ge1}c_mz^m\), so \(c_1=1/2,\ c_m=(2m-3)c_{m-1}/(2m)\). The distance kernel is \((a+b)|\sin((t-s)/2)|A(t+s)\) with
\[
 A(v)=\sqrt{(1-re^{iv})(1-re^{-iv})},\quad
 a_0-1=\sum_{k\ge1}c_k^2r^{2k},\qquad
 h_m=-a_m=c_mr^m-\sum_{k\ge1}c_kc_{k+m}r^{2k+m}.
\]
Here \(a_m\) are the complex Fourier coefficients of \(A\). For the angular density factor \(g(r,t)=2\pi\rho_r(t)=1+\sum_{i\ge1}x_i(r)\cos(2it)\), constancy of potential is equivalent to
\[
 x=b+Qx,\quad b_i=\frac{2(16i^2-1)}{4i^2-1}h_i,\quad
 Q_{ii}=-(a_0-1)-(16i^2-1)h_{2i},
\quad
 Q_{ij}=(16i^2-1)\left[\frac{h_{|i-j|}}{4(i+j)^2-1}
                          +\frac{h_{i+j}}{4(i-j)^2-1}\right] \quad(i\ne j).
\]
Indeed the distance modes satisfy \(k+m=2i,k-m=2j\), where \(k\) is the Fourier mode of the difference factor and \(m\) that of the sum factor; the Fourier coefficient of \(|\sin(u/2)|\) is \(2/[\pi(1-4k^2)]\). Combine \(j\) and \(-j\), move the unit diagonal to the left, and clear \(16i^2-1\).

All series now use \(s=r/R\). Specify weights \(w_1,\ldots,w_8=(2052,812,348,187,137,133,160,219)\) and \(w_j=(j+10)^2\) for \(j\ge9\). Then \(i^2\le w_i\le17(i+10)^2\). The weighted norm on coefficient arrays is \(\sum_{n\ge0,i\ge1}w_i |x_{i,n}|\). Let \(\mathcal Q_{ij}\) be the coefficientwise absolute majorant at \(s=1\), by replacing every term sign in the preceding formulas by positive, using
\[
 H_0=\sum_{k\ge1}c_k^2R^{2k},\quad
 H_m=c_mR^m+\sum_{k\ge1}c_kc_{k+m}R^{2k+m}.
\]
Thus \(\|Q\|\le\sup_j\sum_i w_i\mathcal Q_{ij}/w_j\). The certificate proves this is \(<.98\), and \(\|b\|<12000\). Consequently the unique series solution \(x=(I-Q)^{-1}b\) has \(\sum_{n,i}w_i|x_{i,n}|<600000\), and upon evaluation has the signed constant-potential density above. Each series coefficient \(x_{i,n}\) vanishes unless \(i\le n\) and \(i\equiv n\bmod2\), by induction on degree using \(Q(0)=0\); this makes coefficient recursion truly finite.

### Infinite majorant checks

For \(m\ge1\), \(H_m\le(6/5)c_mR^m\) by monotonicity of \(c_m\) and \(1+\sum c_kR^{2k}=2-\sqrt{1-R^2}<6/5\). \(H_0\le R^2/[4(1-R^2)]<.103\). For \(j>100\), the first off-diagonal ratio \((16i^2-1)/(4(i+j)^2-1)\) is at most 1 for \(i<j\), and \(w_i\le w_j\) there. For \(i=j+d\), it is at most \(1+2d/j\); multiplied by \(w_i/w_j\) it is at most \(1+4d/j+5d^2/j^2+2d^3/j^3\). The binomial sums \(\sum c_dR^d<.325\) and \(\sum d^k c_dR^d<1,2,5\) for \(k=1,2,3\) follow by differentiating \(1-\sqrt{1-R}\). The first off-diagonal sum is therefore \(<(6/5)(.65+.04+.001+.00001)\). The other off-diagonal ratio is at most \((16/3)i^2\) and its column sum \(<10^7R^j\), using \(w_i\le17(i+10)^2\le2057i^2\), \(c_m\le1/2\), and \(\sum i^4R^i<1000\). The remaining diagonal part is bounded by \(10^6R^{200}\), using decreasing \(j^2R^{2j}\) for \(j\ge100\). These together are \(<.98\).

For each small column \(j\le100\), the verifier uses \(i\le200\) and spatial tail \(10^{-12}\). Indeed the first ratio is always at most 4, and the second at most \((16/3)i^2\); use \(w_i\le121i^2\) for \(i>200\) and \(R^{i-j}\le R^{i-100}\). The entire spatial tail is at most \(700\sum_{i>200}i^4 R^{i-100}\le700\cdot 201^4\cdot1000 R^{101}<10^{-12}\) (use \(201+k\le201(1+k)\) and the standard geometric fourth-moment sum \(\sum_{k\ge0}(k+1)^4R^k<1000\)). The analogous RHS tail in \(10\sum_iw_iH_i\) is smaller than \(10^{-12}\) by the same estimates with exponent \(201\) in place of \(101\). In each \(H_m\) calculation truncate its internal binomial sum after \(k=32\) and use the geometric majorant \(R^{66+m}/(1-R^2)\). The finite weighted column maximum is less than .98 (diagnostic .978516), and the RHS majorant less than 12000 (diagnostic 6117.23).

### Angular monotonicity and minor-axis crossing

Set \(u=\cos2t\), and \(G(r,u)=1+\sum_i x_i(r)T_i(u)\). The included `ellipse-threshold-certificate.cpp` computes the Taylor coefficients to degree \(N=176\) by exact interval dependency, evaluating each coefficient of \(b+Qx\) in increasing degree. It proves
\[
 \partial_uG(r,u)/r>0\quad(0<r\le.45,\,-1\le u\le1),\qquad
 \partial_r G(r,-1)<0\quad(0\le r\le.45)
\]
and brackets the zero between \(r=.44446\) and \(r=.44447\).

Here are the complete continuum error bounds. On \(0\le r\le.45\) put \(S=.45/R=5/6\). From the weighted coefficient norm and \(|T'_i(u)|\le i^2\le w_i\), the discarded tail for \(F=\partial_uG/r\) is at most \(600000 S^N/R\); for \(G(r,-1)\) it is at most \(600000 S^{N+1}\); for \(\partial_rG(r,-1)\) at most \((N+1)600000 S^N/R\). The last bound uses the decrease of \(nS^{n-1}\) for \(n\ge N+1\). For the retained finite polynomial, form coefficientwise triangle-inequality bounds on \(F_{rr},F_{uu},\partial_r^3G(r,-1)\) using \(\sup|T_i'''|\le i^2(i^2-1)(i^2-4)/15\) for \(i\ge3\) and \(S\) for monomials. (The derivative endpoint bound follows from the Gegenbauer derivative formula; its trigonometric Fourier coefficients are nonnegative by expanding \((1-ze^{it})^{-k}(1-ze^{-it})^{-k}\), so its maximum magnitude is at 1.) Scan the retained polynomials on uniform grids with 512 cells respectively in \(r\) and \(u\); linear interpolation error on an interval of length \(\Delta\) is at most \(\|f''\|_\infty\Delta^2/8\), and bilinear interpolation adds the two such errors. The code applies these allowances and analytic tails. At grid points, evaluate \(T_i'(u)=iU_{i-1}(u)\) by the scalar Chebyshev recurrence with error at most \(10^{-8}\): arguments are exact dyadics; local error is at most \(8\epsilon(i+1)\) by \(|U_{i-1}|\le i\) (bootstrapped), propagated by the homogeneous \(U_j\) bounded by \(j+1\), then multiplied by \(i\). With \(\epsilon\le2^{-64}\), \(i\le176\), this is strictly below \(10^{-8}\). All other operations use interval bounds widened on each arithmetic operation by \(|x|2^{-62}+2^{-2000}\) on the rounded endpoint \(x\). In binary round-to-nearest with at least 64 significand bits this exceeds both the original roundoff and the rounding of the outward subtraction/addition; the absolute term safely handles zero and tiny values. Fused contraction and fast-math are disabled.

**Replay:** `g++ -O3 -std=c++17 -frounding-math -ffp-contract=off ellipse-aspect-ratio-threshold-certificate.cpp -o ellipse-threshold-check && ./ellipse-threshold-check`. Do not use `NDEBUG`. It passed (exit 0). Diagnostics: angular grid minimum .108614 with total error .00821808; axis derivative grid upper −.110268 with total error .000303299. Sign margins after error at .44446 and .44447 were respectively \(+3.6653\cdot10^{-7}\) and \(-9.00263\cdot10^{-7}\). The verified signs are strict; diagnostics are rounded for display.

For \(r=0\), \(G\equiv1\). For every \(0<r\le.45\), strict angular monotonicity means the unique minimizing \(u\) is \(-1\), corresponding to exactly \(t=\pi/2,3\pi/2\). The minor-axis value decreases strictly through its unique root by the derivative bound. This classifies all rounder ellipses and rigorously answers the first-zero location in the source, independently of the thinner unresolved range.

## 3. All sufficiently thin ellipses have a strict gap (no effective cut claimed)

Suppose for contradiction there exists a sequence \(\kappa\to0\) with \(M^+=M\) on the boundary ellipse \((x,y)=(\cos t,\kappa\sin t)\). Choose the maximizing probability \(\mu_\kappa\), which then has constant potential by signed directional variation. Average over both axis reflections if necessary. Let \(s=|x|\in[0,1]\) be the horizontal absolute coordinate of a source point under this measure. Potential at the major-axis endpoint is at least its horizontal distance mean, namely 1 by symmetry. At the minor endpoint, each term of the kernel is \(\sqrt{s^2+\kappa^2d^2}\) with \(|d|\le2\), hence at most \(s+4\kappa^2\) if \(s\ge1/2\) and at most \(s+2\kappa\) otherwise. Thus constancy gives \(D=E(1-s)\le4\kappa^2+2\kappa P(s<1/2)\le4\kappa^2+4\kappa D\), and \(D\le8\kappa^2\) for \(\kappa\le1/8\).

Fold by reflection to the right half. Parametrize the folded law by the even random variable \(T=\pm\sqrt{2(1-s)}/\kappa\), sign from the vertical coordinate. Its law has \(ET^2\le16\), hence is tight. Along a subsequence it converges weakly to an even probability \(\theta\) with finite \(S=E_\theta T^2\le16\). At any fixed target local parameter \(t\), the corresponding ellipse point is
\[
 x_\kappa(t)= (1-\kappa^2 t^2/2,\ \kappa^2 t\sqrt{1-\kappa^2t^2/4}).
\]
Take the potential difference between this point and \(x_\kappa(0)\) and divide by \(\kappa^2\). Inside the folded same-tip contribution the limiting distance is \(d(t,T)=|t-T|\sqrt{1+(t+T)^2/4}\); from the opposite tip the difference tends to \(-t^2/2\) after this scaling, since the horizontal separation is \(2-\kappa^2(t^2+T^2)/2\) and the vertical separation is \(O(\kappa^2)\) for bounded \(T\). Both calculations converge uniformly on bounded \(T\) sets. Furthermore every scaled distance difference is bounded globally by \(|x_\kappa(t)-x_\kappa(0)|/\kappa^2\le\sqrt{t^4/4+t^2}\), independently of the source; the moment bound controls uniformly the probability outside a fixed large \(T\) set. Thus weak convergence gives the exact limiting identity that
\[
 W(t)=E_\theta d(t,T)-t^2/2
\]
is constant in \(t\). This uses the same subsequence for all \(t\) because the weak convergence and uniform tail hold for each fixed \(t\) separately. The expectations exist by the finite second moment.

For \(t\ge0\) and \(s=|T|\), let \(p(v)=\sqrt{1+v^2/4}-v/2=1/(\sqrt{1+v^2/4}+v/2)\). The decomposition of chordal distance into its horizontal term and its gain gives
\[
 W(t)=-S/2+E(s^2-t^2)_++E R(t,s),\quad
 R(t,s)=\tfrac12\big[|t-s|p(t+s)+(t+s)p(|t-s|)\big].
\]
Indeed the horizontal part is \(|t^2-T^2|/2\); the gain is \(|t-T|p(|t+T|)\), averaged over \(T=\pm s\). With \(a=t+s,\ b=|t-s|\), the inequalities \(vp(v)+p(v)^2=1\) and \(p(v)\le1\) show \(R(t,s)\le1+s\), by writing \(a=b+2\min(t,s)\). It tends to 1 for fixed \(s\). Dominated convergence and \(Es^2<\infty\) give the constant value \(W=1-S/2\). In particular \(E(R(t,s)-1)\le0\) for all \(t\).

Now \(p\) is decreasing and strictly convex, so by pairing its larger value with its larger weight,
\[
 R(t,s)\ge\frac{a+b}{2}\frac{p(a)+p(b)}2
       \ge \frac{a+b}{2}p\big((a+b)/2\big)\ge t p(t).
\]
The last inequality uses \((a+b)/2=\max(t,s)\) and the increasing \(vp(v)=1-p(v)^2\). Therefore \(t^2(R-1)\ge -t^2p(t)^2\ge-1\). For fixed \(s\), expansion \(p(v)=v^{-1}-v^{-3}+O(v^{-5})\) gives \(t^2(R(t,s)-1)\to2s^2-1\). Fatou's lemma with the common lower bound \(-1\) and \(E(R-1)\le0\) now give \(2S-1\le0\).

At the tip \(W(0)=E\sqrt{s^2+s^4/4}\). Strict concavity of \(z\mapsto\sqrt{z+z^2/4}\) for \(z\ge0\) gives \(1-S/2=W(0)\le\sqrt{S+S^2/4}\). Since \(S\le1/2\), this forces \(S=1/2\) and equality in Jensen, hence \(s=1/\sqrt2\) almost surely. The even law then has its two equal masses at \(\pm1/\sqrt2\). For this law \(W(0)=3/4\) but \(W(1/\sqrt2)=1/\sqrt2-1/4\), contradiction. Thus no equality sequence can tend to zero, equivalently a strict gap holds on an entire sufficiently thin interval. This proof deliberately does not give an explicit value of its endpoint.

## Open residual

Exclude a return to positivity between the explicit near-critical interval \(\kappa\ge11/29\) and the nonexplicit sufficiently thin interval. The exact \(5:1\) gap and the support-jump certificates for \(3:1,5:1\) in separate notes provide additional isolated test ratios, not interval coverage. The thin argument could be made quantitative by converting its limiting no-solution proof into a finite dual witness, or uniform Fourier residual verification could cover compact middle ranges. No all-ratios claim is made here.


## 4. Verified refinements: gap down to \(\kappa=1/3\), and explicit \(0<\kappa\le1/250\)

These refinements improve the ranges in the opening scope. The exact classification is now complete for every \(\kappa\ge1/3\), and the gap is certified on the explicit thin interval \(0<\kappa\le1/250\). The residual non-reentry interval is \(1/250<\kappa<1/3\).

**Down to \(1/3\).** The same normalized coefficient operator and pencil of weights apply, with the stronger RHS majorant \(<6200\) (diagnostic 6117.23), so total coefficient norm \(<310000\). Compute \(N=264\) Taylor degrees and check \(G(r,-1)<0\) on \([.45,.47]\) and \([.47,.50]\) separately. On each segment \([L,U]\), the axis-tail bound is \(310000(U/R)^{N+1}\); applying linear interpolation on 300 uniform cells adds \(\Delta^2/8\) times the retained polynomial's coefficientwise upper bound on its second derivative. The companion [ellipse-threshold-middle-certificate.cpp](../replay/163/ellipse-threshold-middle-certificate.cpp) is compiled as in §2 and replay passes. Diagnostic sample maxima were \(-.000658592\) and \(-.00231098\), against allowances \(1.66927\cdot10^{-7}\) and \(4.31213\cdot10^{-4}\). This gives the strict gap throughout and joins the previous near-critical certificate at \(r=.45\).

**Explicit thin interval.** This independent finite dual witness replaces the non-effective cutoff of §3 by \(\kappa\le1/250\). Use the same five trial target parameters \(t=(1/2,1,2,4,16)\) on each ellipse and coefficients
\[
 (c_t)=(-1336,-1333,-4266,50567,-42498)/100000,\qquad \sum_t |c_t|=1.
\]
Use \(s\) for the nonnegative unfolded source magnitude in local coordinate \(T\) of §3 (not for physical horizontal coordinate). Thus \(0\le s\le\sqrt2/\kappa\). At each target \(x_\kappa(t)\), define \(q_\kappa(t,s)\) to be twice the four-source-symmetrized distance difference from target \(x_\kappa(0)\), divided by \(\kappa^2\). Under a probability with constant potential this has expectation zero for every \(t\). The parabolic limit from §3 is
\[
 q(t,s)=R(t,s)-R(0,s)-\min(t,s)^2.
\]
We certify that \(\sum c_t q_\kappa(t,s)>0\) pointwise for all \(s\) and every \(0<\kappa\le1/250\), contradicting those zero expectations, without any compactness or probabilistic estimates.

For \(0\le s\le16\) use the parabolic witness \(f(s)=\sum c_t q(t,s)\) on the four bands \([0,3],[3,4],[4,8],[8,16]\). The exact Python checker [ellipse-thin-dual-certificate.py](../replay/163/ellipse-thin-dual-certificate.py) encloses \(p(x)=(\sqrt{4+x^2}-x)/2\) using scaled integer square roots at all dyadic grid arguments (spacing \(1/16384\)), so computes a lower bound for \(f\) on every grid point. On a band ending at \(U\), the absolute Lipschitz constant of every \(q(t,\cdot)\), and hence of \(f\), is at most \(10+2U\): \(p\le1\), \(|p'|\le1/2\) give \(|\partial_s R|\le1+\max(t,s)/2\le9\), also \((s p(s))'=-(p^2)'\) is at most 1 in absolute value and \(\min(t,s)^2\) is \(2U\)-Lipschitz. Subtract this Lipschitz bound times half-grid spacing.

To transfer each band to the actual ellipse, put \(v_\kappa(s)=s\sqrt{1-\kappa^2s^2/4}\), and note \(0\le s-v_\kappa(s)\le\kappa^2s^3/4\). In the scaled same-tip distance, the horizontal term is exactly \((s^2-t^2)/2\) and the signed vertical terms are \(v_\kappa(t)\pm v_\kappa(s)\). The change from model target and reference same-tip distances is therefore \(\le\kappa^2(t^3+2U^3)/4\) by the triangle inequality. For the first band and \(t=16\) use instead \(\kappa^2[(t^3+U^3)/(2(t-U))+U^3/4]\): the target term follows by difference of squares and denominator at least the twice horizontal separation \(t^2-s^2\); the reference still uses the triangle inequality. For opposite-tip distances the physical horizontal separation is \(D=2-\kappa^2(t^2+s^2)/2\); on these bands \(D>1.9\), its scaled target-reference difference is exactly \(-t^2/2\), and the sum of the two possible vertical-gain corrections is bounded by \(\kappa^2[(t+U)^2+U^2]/3.8\), using \(\sqrt{D^2+b^2}-D\le b^2/(2D)\). The checker verifies exactly that each parabolic band margin exceeds the sum of these weighted errors at \(\kappa=1/250\), hence throughout the thinner range.

For \(s\ge16\), horizontal gains alone give \(q_\kappa(t,s)=-t^2+\) target vertical gains minus reference vertical gains. The scaled same-tip target gain is at most \(s+t\le48\) if \(s\le32\), and at most \((s+t)/(s-t)\le3\) otherwise, by the same square-root inequality. The opposite-tip target gain is at most 2, since \(D\ge1-\kappa^2t^2/2\) and \(\kappa s\le\sqrt2<10/7\). The two reference gains are each at most 1: for the same tip use \(A=s^2/2\), for the opposite tip \(D\ge1\), and in both cases \(v_\kappa(s)\le s\). Thus \(-t^2-2\le q_\kappa(t,s)\le-t^2+50\). Weighting these simple intervals with the displayed coefficients gives witness \(>70\) on the whole thin tail. This proves the explicit strict gap.

**Replay additions:** compile `ellipse-threshold-middle-certificate.cpp` with the same flags as §2; run `python ellipse-thin-dual-certificate.py` for the integer/Fraction-only thin verification. The compactness proof above is independently valid and makes the meaning of the parabolic obstruction transparent.
