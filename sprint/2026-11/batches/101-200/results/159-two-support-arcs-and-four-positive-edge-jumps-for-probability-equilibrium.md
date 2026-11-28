# Two support arcs and four positive edge jumps for probability equilibrium

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 7, probability optimizer on E₃,₁ and E₅,₁, with exact certified support topology and strictly positive density jumps.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [ellipse-edge-certificate.cpp](../replay/159/ellipse-edge-certificate.cpp)
- [ellipse-edge-constants-check.py](../replay/159/ellipse-edge-constants-check.py)
- [ellipse-edge-constants.h](../replay/159/ellipse-edge-constants.h)
- [fb-claim.dat](../replay/159/finch-free-boundary-replay/fb-claim.dat)
- [fb-old.dat](../replay/159/finch-free-boundary-replay/fb-old.dat)
- [fb3.dat](../replay/159/finch-free-boundary-replay/fb3.dat)
- [fb5.dat](../replay/159/finch-free-boundary-replay/fb5.dat)
- [fbcheck.cpp](../replay/159/finch-free-boundary-replay/fbcheck.cpp)
- [fbconstants.dat](../replay/159/finch-free-boundary-replay/fbconstants.dat)
- [fbconstants.py](../replay/159/finch-free-boundary-replay/fbconstants.py)
- [fbgen.cpp](../replay/159/finch-free-boundary-replay/fbgen.cpp)

---

# Finch §7(7): the positive equilibrium has jumps on both ellipses

**Statement.** For each \(a=3,5\), the probability measure maximizing mean Euclidean distance on the boundary \(E_{a,1}\) is supported on two nondegenerate closed arcs centered at the two ends of the major axis. Its arclength density is strictly positive and continuous up to the four endpoints from inside, and is identically zero outside. At every endpoint the inside limit is strictly positive; there are no atoms, so this is a genuine density jump, not a point mass. The exact endpoints and jump heights are not claimed. This is the ellipse part of Steven Finch's [§7 item 7](https://arxiv.org/html/2611.31045v1#S7); the ending ellipsoid question is separate and not solved here. Finch's §§5.4–5.5 and Figure 2 report this observation numerically. Exact title/author, edge-jump and Riesz/distance-kernel searches surfaced no prior rigorous proof; [arXiv version history](https://arxiv.org/abs/2611.31045) shows v1 only at check time. This is not a novelty guarantee.

## 1. Why two strict inequalities settle support and jump

Let \(K(x,y)=|x-y|\), \(U_\xi(x)=\int K(x,y)\,d\xi(y)\), and \(I(\xi)=\iint K\,d\xi\,d\xi\). On this compact curve a probability maximizer \(\mu\) exists by weak compactness, and is unique by strict conditional negative definiteness of Euclidean distance (Finch Lemma A.2; also follows via Crofton from the 1D mass-zero identity); it inherits both ellipse reflections. The directional variation towards a point mass gives \(U_\mu\le I(\mu)\), with equality on its support by continuity and \(\int U_\mu\,d\mu=I(\mu)\). Let \(C=\{U_\mu=I(\mu)\}\) be the contact set.

For a smooth strictly convex plane curve parametrized by arclength \(s\), in distributions,
\[
 U_\xi''=2\xi+F_\xi(s)\,ds,\qquad
 F_\xi(s)=\int L(s,r)\,d\xi(r).
\]
The off-diagonal second derivative \(L=\partial_s^2 |x(s)-x(r)|\) extends continuously across the diagonal with value 0: the local unit-speed Taylor expansion is \(|s-r|(1+O((s-r)^2))\) with smooth factor, and the derivative jumps from \(-1\) to \(1\). In particular \(U_\mu\) is semiconvex (adding a local quadratic makes it convex), has one-sided derivatives, and the derivative jump is \(2\mu\{s\}\). At any atom the potential would attain its maximum and have left derivative nonnegative and right derivative nonpositive, contradicting the positive jump. Thus no atoms. If \(F_\mu<0\) throughout an arc, the contact set within that arc is an interval: a gap between two contacts would have \(\mu=0\) there and strictly concave \(U_\mu\) with both endpoint values \(I(\mu)\), violating \(U_\mu\le I(\mu)\).

In the first quadrant write \(x(t)=(a\cos t,\sin t)\), \(z=\tan(t/2)\in[0,1]\), \(V(t)=a^2\sin^2t+\cos^2t\) (the squared angular speed), and use the same symbol \(V(z)=1+4(a^2-1)z^2/(1+z^2)^2\) in rational coordinates. Let \(H_\xi(t)=V(t)^2F_\xi(t)/a^2\). Below we prove \(H_\mu<0\) for \(0\le z\le z_c\) and \(U_\mu(z)<U_\mu(z_0)\) for \(z_c\le z\le1\), where \(z_c=69/100\) for \(a=3\), \(37/100\) for \(a=5\); \(z_0<z_c\) is a rational reference point. By reflections all contacts lie in two disjoint open arcs about the major tips, and in each the above concavity argument makes the contacts an interval. Symmetry and total mass force each to contain mass \(1/2\), hence each interval is nondegenerate (no atoms). On its interior, distributionally \(d\mu=-F_\mu ds/2\), a strictly positive continuous density. The closed contact intervals are therefore exactly the support, and by continuity of \(F_\mu\) the density tends to a strictly positive interior limit at each endpoint and is zero outside. The same holds for angular density, after multiplying by positive speed.

## 2. Transfer from a verified trial probability

The signed mass-zero energy norm is \(\|\eta\|_E=(-I(\eta))^{1/2}\), with inner product \(-I(\eta,\omega)\). For any trial probability \(\nu\) and \(\delta=\max U_\nu-I(\nu)\), energy expansion and optimality of \(\mu\) give \(\|\mu-\nu\|_E^2\le2\delta\). For any two points,
\[
 |(U_\mu-U_\nu)(x)-(U_\mu-U_\nu)(y)|
 \le\sqrt{2|x-y|}\,\|\mu-\nu\|_E.
\]
This is Cauchy–Schwarz against \(\delta_x-\delta_y\).

There is another convenient energy comparison. Let \(\eta\) be written in its angular parameter on the circle. Under \(L=\operatorname{diag}(a,1)\) in the Crofton identity, change unit directions \(u\mapsto L^Tu/|L^Tu|\); the angular derivative is \(a/|L^Tu|^2\). The new weighting is \(|L^Tu|^3/a\ge1/a\). As every projected mass-zero energy is nonpositive, \(\|\eta\|_E^2\ge\|\eta\|_{\rm circle}^2/a\). The circle Fourier coefficients of distance are \(4/[\pi(1-4n^2)]\), so
\[
 \|\eta\|_E^2\ge\frac{1}{a\pi}\sum_{n\ne0}\frac{|\widehat\eta(n)|^2}{n^2},
 \qquad
 |\int h\,d\eta|\le\sqrt{a\pi}\,\|h'\|_{L^2(dt/(2\pi))}\|\eta\|_E
\]
for any Lipschitz angular test function \(h\). The second inequality is Fourier Cauchy–Schwarz, first for smoothed functions and then by uniform convergence and the derivative norm bound.

For target \(t\) and source \(r\), put \(q^2=a^2\sin^2((t+r)/2)+\cos^2((t+r)/2)\). The geometrical second derivative is \(L=(1-(\tau\cdot e)^2)/|x-y|+\kappa N\cdot e\), where \(e=(x-y)/|x-y|\), \(\tau\) is unit tangent and \(N\) inward unit normal. Directly \(-N\cdot e=a|\sin((t-r)/2)|/(\sqrt V q)\), and \(\kappa=a/V^{3/2}\); this gives the rescaled forcing kernel
\[
 h_t(r)=\frac{|\sin((t-r)/2)|}{q}\left(\frac{V(t)}{2q^2}-1\right),\qquad
 H_\xi(t)=\int h_t(r)\,d\xi(r).
\]
Here \(q\ge1\), \(|\partial_r q|\le a/2\), and \(V(t)\le12\) up to the cuts \(z_c\) (direct rational check). Thus \(|h'_t(r)|\le (1+V/2)/2+(a/2)(1+3V/2)\le51\) almost everywhere; the cusp is Lipschitz. Since \(\sqrt{a\pi}<4\), if \(\delta<2\cdot10^{-12}\) then
\[
 |H_\mu-H_\nu|<4\cdot51\cdot 2\cdot10^{-6}=0.000408
\]
throughout the relevant arcs.

The finite verifier below checks these inequalities for \(\nu\):
1. \(|U_\nu(z)-U_\nu(z_0)|<10^{-12}\) for \(0\le z\le z_0\).
2. \(|\partial_z U_\nu(z_0)|<10^{-12}\), and \(H_\nu(z)<-0.002\) for \(0\le z\le z_c\).
3. \(U_\nu(z)-U_\nu(z_0)<-1.5\cdot10^{-5}\) for \(z_c\le z\le1\).

The trial is supported where \(0\le z\le z_0\) up to symmetry, so \(I(\nu)>U_\nu(z_0)-10^{-12}\). On \((z_0,z_c)\), \(\nu=0\) and its potential is arclength-concave by 2; the arclength speed with respect to \(z\) is \(2\sqrt V/(1+z^2)\ge1\); the arclength from \(z_0\) to \(z_c\) is at most \(2a(z_c-z_0)<1\). Its potential is therefore \(<U_\nu(z_0)+10^{-12}\) there, and 1 and 3 give the same upper bound elsewhere. Thus \(\delta<2\cdot10^{-12}\). This proves \(H_\mu<0\) by 2 and the forcing comparison. By \(|x-y|\le10\), the potential comparison and 3 give \(U_\mu(z)-U_\mu(z_0)<-1.5\cdot10^{-5}+\sqrt{20}\cdot2\cdot10^{-6}<0\) throughout the outer region. This completes the reduction to the three finite inequalities.

## 3. Finite certificate: data, functions, interval arithmetic

Files: [ellipse-edge-constants.h](../replay/159/ellipse-edge-constants.h), [ellipse-edge-constants-check.py](../replay/159/ellipse-edge-constants-check.py), and [ellipse-edge-certificate.cpp](../replay/159/ellipse-edge-certificate.cpp)`. The header lists \(z_0=0.6293435396036996,0.3272743323250452\) (respectively), 50 rational Chebyshev coefficients each with denominator \(10^{15}\), and the quadrature/interpolation nodes. In the companion code they are passed as exact rational intervals. The trial probability is the average of all four reflections of the first-quadrant law \(w=z_0 x\), \(0\le x\le1\), density \(p(x)/B\) with \(p=\sum c_jT_j(2x-1)\) and \(B=\int_0^1p\); \(B\) is integrated exactly by \(0\) for odd \(j\) and \(1/(1-j^2)\) for even \(j\). The code checks \(.99<B<1.01\), \(\sum|c_j|<6\), \(\sum j^2|c_j|<18\), and \(\sum2^j|c_j|<65\). It checks \(p(k/8192)>.005\) on the full grid; \(|p'|<36\) by \(\|T'_j\|_\infty=j^2\), so \(p>0\) globally.

For a target \(z\) and source \(w\), put \(D=(1+z^2)(1+w^2)\). The four distances have the form \(2B_i\sqrt{A_i}/D\), with \(B_i=(|z-w|,z+w,1+zw,1-zw)\) and \(A_i=(a^2(z+w)^2+(1-zw)^2,a^2(z-w)^2+(1+zw)^2,a^2(1-zw)^2+(z+w)^2,a^2(1+zw)^2+(z-w)^2)\). The four rescaled forcing kernels are \(B_i/\sqrt{A_i}\,[V(z)D/(2A_i)-1]\); this follows by half-angle substitution in the formula for \(h_t(r)\). Their average against the trial defines \(H_\nu\); the average distance gives \(U_\nu\). When \(z\le z_0\), split the integration exactly at \(x=z/z_0\) and rescale each piece to \([0,1]\); first use \(B_1=z-w\), then \(B_1=w-z\). When \(z\ge z_0\) only the first sign occurs. The reference derivative is obtained by differentiating the distance formula at fixed \(w\) on that same sign branch; it equals the derivative from either side because the law has no atom and the first derivatives are bounded. The derivative numerator used in code is \(B_i'\sqrt{A_i}+B_iA_i'/(2\sqrt{A_i})-2zB_i\sqrt{A_i}/(1+z^2)\).

The C++ checker uses outward rounding of each operation with adjacent IEEE interval endpoints, using a binary long double with at least 64 significand bits, round-to-nearest, and no fast-math or FMA contraction. The square-root enclosures are checked and enlarged via interval comparisons of the endpoint squares, not assumed from floating accuracy of the square root. The Chebyshev point recurrence alone is evaluated as scalars, with a proved \(10^{-16}\) allowance plus \(36\) times the input enclosure error. To see this, put unit roundoff \(\epsilon=2^{-64}\) (or smaller). At clipped real argument \(|y|\le1\), \(T_j(y)\) has magnitude at most 1, and the forcing recurrence for roundoff has local errors \(<8\epsilon\), with propagator \(U_k(y)\) bounded by \(k+1\). Hence the propagated \(T_j\) error is at most \(4\epsilon j^2\) (which also bootstraps \(|\widetilde T_j|<1+10^{-14}\)). Weighted by \(\sum j^2|c_j|<18\) this is \(<4\cdot10^{-18}\). Coefficient midpoint/individual products add \(<2\cdot10^{-18}\), and 50 additions of partial sums of absolute value \(<6.1\) add \(<2\cdot10^{-17}\). The total margin \(10^{-16}\) is ample. The represented input argument is bracketed by using \((y+1)/2\) with an additional \(10^{-18}\) for rounding in the coordinate conversion. No floating point root-finding or trial-generation software is part of the proof.

## 4. Why the continuous bounds follow from finitely many samples

**Uniform analyticity estimates.** For real \(z\in[0,1], w\in[0,z_0]\subset[0,.64]\) and each perturbed by at most \(1/32\) in the complex plane, factor every \(A_i\) into two complex linear-in-the-squared-expressions factors \(f\pm i g\) (e.g. \((1-zw)\pm ia(z+w)\) for the first). At the real point their moduli are at least 1: for \(A_1\) expand \(a^2(z+w)^2+(1-zw)^2\ge1\), \(A_2\ge1\), \(A_3\ge a^2(1-.64)^2>1\), and \(A_4\ge a^2\). The change in \(zw\) is below \(.053\) and the change in \(z\pm w\) is at most \(1/16\), so the change in each factor is less than \(.37\). The factor is bounded above by 11 throughout. Thus analytic square root branches extend the positive real branches and \(0.6<|\sqrt{A_i}|<11\). Also \(.89<|D|<3.1\), \(|B_i|<1.73\), and \(|V(z)|<125\) by direct triangle inequalities. In particular \(|2B_i\sqrt{A_i}/D|<43\), each rescaled forcing kernel is bounded by 1600, and each \(z\)-derivative of the distance formula, evaluated for integration at fixed real \(z_0\), by 600. For the trial polynomial, when the normalized \(x\) is within \(.096\) of \([0,1]\), \(2x-1\) lies in the Chebyshev ellipse with semiaxes \(1.25,.75\) (bound its coordinates by \(1.192,.192\)); there \(|T_j(2x-1)|\le2^j\). Hence \(|p/B|<66\). When varying \(z\) within \(1/32\) around a real point in the inner arc, splitting uses \(w=zu\) and \(w=z+(z_0-z)u\), with real \(0\le u\le1\). Then \(|\Delta w|\le|\Delta z|\), and the corresponding perturbation \(|\Delta x|\le (1/32)/z_0<.096\). The sum of lengths of the analytically continued normalized pieces in absolute value is \(<1.2\). Thus the continued evaluated \(U_\nu\) has bound 4000 and \(H_\nu\) has bound \(10^6\) in all \(z\)-disks of radius \(1/32\) on each scan piece, using the indicated continuation of its split/unsplit definition. These constants also bound the corresponding integrands after rescaling the integration variable; the reference derivative integrand is bounded by \(40000\). For the integrands, a complex perturbation in the rescaled \(x\) (or \(u\)) of radius \(1/32\) moves \(w\) by at most \(.64/32\), well within the preceding product neighborhoods.

**Quadrature.** On each 128th of each rescaled integration interval use 12-point Gauss–Legendre, which is exact on degree \(\le23\); positive weights sum to the interval length. Analytic Cauchy bounds on the Taylor series at each subinterval midpoint bound the remainder on that subinterval by \(M(1/8)^{24}/(1-1/8)\), because its half-length \(1/256\) is \(1/8\) of the analytic radius \(1/32\). Integrating and evaluating the quadrature gives at most twice this error, multiplied by the total interval length. The normalized weights of the split pieces sum to 1. Thus the error allowances \(10^{-16}\) for \(U\), \(10^{-13}\) for \(H\), and \(10^{-15}\) for the reference derivative are conservative. The exact Python helper verifies that the listed brackets contain the real degree-12 Legendre roots, and checks the weights \((1-\xi^2)/(12^2P_{11}(\xi)^2)\) for the transformed interval \([0,1]\), by exact rational bisection and interval arithmetic from opposite polynomial signs. Distinct brackets exhaust all roots by degree.

**Interpolation.** In each scan cell of length \(l<1/128\), sample at the 16 indicated rational normalized points, within \(10^{-18}\) of the 16 exact transformed Chebyshev roots (again verified by exact polynomial signs). Their normalized monic product has sup at most \(2^{1-32}+16\cdot10^{-18}<2^{-30}\): use the exact shifted Chebyshev monic product and telescope the factor perturbations (individual factors at most 1). The order-16 Lagrange remainder is bounded by \(M(32l)^{16}2^{-30}\le M2^{-62}\), via the real interpolation remainder formula and Cauchy's derivative bound. This yields the stated interpolation paddings \(10^{-14}\) for potentials and \(10^{-11}\) for forcing. The C++ checker verifies \(\sum |L_j(x)|<4\) for the normalized rational interpolation nodes by direct interval products on 8192 closed dyadic cells. Thus if sample enclosures range from \(\ell\) to \(u\), the interpolating polynomial lies between \((\ell+u)/2\pm 4(u-\ell)/2\), since the Lagrange weights sum to 1. Adding the remainder paddings covers all points. Applying these checks to the three scan pieces gives exactly the inequalities of §2.

**Replay:** in a directory with the three companion files, run `python ellipse-edge-constants-check.py`, then `g++ -std=c++17 -O3 -frounding-math -ffp-contract=off ellipse-edge-certificate.cpp -o ellipse-edge-check`, then `./ellipse-edge-check` (or pass `3` and `5` separately). Do not use `-DNDEBUG` or `-ffast-math`. All certified bounds have strict margins; decimals printed by the checker are diagnostics only.


## 5. Ellipsoid partial: a smooth-edge, finite positive density jump is impossible

This separate local statement applies on any embedded \(C^4\) surface, including Finch's triaxial ellipsoid, but presumes the specified free-edge regularity rather than proving it. Suppose near a point \(p\), the maximizing measure's support has a \(C^2\) edge and occupies exactly one side of it. Suppose also the measure is locally absolutely continuous with bounded surface density, and that this density tends to an interior limit \(\rho_0>0\) at \(p\). These assumptions are incompatible with maximum distance energy.

Choose orthonormal axes in the tangent plane centered at \(p\), with \(u\) pointing into the support normal to the edge. Write the surface as \(X(u,v)=(u,v,G(u,v))\), \(G(0,0)=0,\ \nabla G(0,0)=0\), the edge as \(u=\psi(v)\) with \(\psi(0)=\psi'(0)=0\), and the support side as \(u\ge\psi(v)\). The coordinate density has the same limit \(\rho_0\), since the surface Jacobian tends to 1. Set \(u\)-transverse restricted potential \(W(h)=U_\mu(X(h,0))\). Then \(W\) is \(C^2\) near 0: its second local distance derivative is bounded by \(O(1/|X(h,0)-X(u,v)|)\) plus a bounded term. Its integral against a bounded two-dimensional density is uniformly integrable near the diagonal, permitting the continuous second derivative by weak differentiation; the remote part is smooth. In detail, for each fixed source off the target path one may use the ordinary pointwise second derivative, integrate in distributions by the stated uniform integrability, and then conclude classical differentiability by continuity; sources on the path have zero measure by local absolute continuity.

Let \(r=\sqrt{u^2+v^2}\). Compare \(W''(h)\) with \(W''(0)\) as \(h\downarrow0\) from inside. The disk \(r<2h\) contributes \(O(h)\) by integrating the \(1/\text{distance}\) bound separately for both targets. For \(2h<r<R\) at small fixed \(R\), Taylor expansion in \(h\) of the second distance derivative has remainder \(O(h^2/r^3)\), whose integral is again \(O(h)\). (The fourth distance derivative is \(O(r^{-3})\) throughout \(0\le s\le h\) since the source is at distance \(\gtrsim r\); all target derivatives through fourth order are bounded.) The leading third derivative at \(h=0\) is
\[
 \left.\partial_h^3|X(h,0)-X(u,v)|\right|_{h=0}
   =\frac{3uv^2}{r^5}+O(1/r).
\]
Indeed \(|X(0,0)-X(u,v)|=r(1+O(r^2))\), its inner product with \(\partial_hX(0,0)\) is \(-u\), higher target derivatives are normal, and the flat third derivative is \(3uv^2/r^5\); substituting these estimates into the norm derivative gives the displayed error. Its \(O(1/r)\) remainder is locally integrable. The portion of a radius-\(r\) circle on the support side differs from the inward half-circle by angles of total length \(O(r)\) due to \(\psi(v)=O(v^2)\), contributing only \(O(h)\) error to this derivative integral. Replacing the density by \(\rho_0+o(1)\) contributes \(o(h\log(1/h))\). The principal half-circle integral is
\[
 h\rho_0\int_{2h}^R\frac{dr}{r}
   \int_{-\pi/2}^{\pi/2}3\cos\theta\,\sin^2\theta\,d\theta
   =2\rho_0 h\log(1/h)+O(h).
\]
The distant contribution is \(O(h)\). Thus \(W''(h)-W''(0)=2\rho_0h\log(1/h)+o(h\log(1/h))\), but \(W\) is constant for \(h\ge0\) sufficiently small by the contact condition, a contradiction. This rules out the smooth bounded positive jump familiar from plane ellipses; it does not identify the actual ellipsoid rate, prove the shape of its gaps, or exclude an unbounded edge density.


**Recorded full ellipse replay (2026-11-28).** Exact constants verifier passed; both complete C++ runs exited zero. For \(a=3\) the reported diagnostics were cap potential deviation \(2.00116\cdot10^{-14}\), cap forcing upper bound \(-.00649894\), transition forcing upper bound \(-.00268732\), and outer potential difference upper bound \(-2.11716\cdot10^{-5}\). For \(a=5\) they were \(2.26268\cdot10^{-14},-.00814759,-.00317167,-3.31025\cdot10^{-5}\), respectively. The derivative intervals were strictly within \(10^{-14}\) of zero. The assertions use the coarser strict bounds in §2, with wide margins. Numerical diagnostics are rounded for display and are not additional claimed exact bounds. The proof gives, for example, the exact common lower bound \(1/25000\) on the positive arclength density at each of the four one-sided interior endpoint limits, since \(H_\mu<-.001592\), \(V\le12\), and \(a^2\ge9\).

**Additional local ellipsoid restriction.** Under the same geometric assumption of a \(C^2\) smooth edge with an entire local one-sided support, no measure can ride along that edge, even without assuming absolute continuity inside. First a point atom of mass \(m>0\) at a support point creates an upward directional derivative jump \(2m|x'(0)|\) on any smooth immersed path in the surface through that point. All other sources contribute no jump, by dominated convergence of the one-sided difference quotients. This contradicts the potential's maximum at the atom. Now for an edge point \(p\), choose a short inward transverse path \(x(h)\), \(h>0\) in the contact region, with \(x(0)=p\) and unit inward transverse velocity at 0. In the distance second derivative in \(h\), the term
\[
 A(h,y)=\frac{|x'(h)|^2-(e\cdot x'(h))^2}{|x(h)-y|}
\]
is nonnegative; the remaining smooth-off-diagonal term is bounded below by \(-\|x''\|_\infty\), and possible kernels on the target path itself have only additional positive delta terms. Tonelli applied distributionally gives \(\int A(h,y)\,d\mu(y)\le\|x''\|_\infty\) for almost every sufficiently small \(h>0\), since \(U_\mu(x(h))\) is constant. Fatou along such \(h\downarrow0\) gives the same bound for \(A(0,y)\) after restricting \(y\) to the local edge, ignoring \(y=p\) because there are no atoms. Chord directions from \(p\) to nearby edge points tend to the edge tangent, perpendicular to \(x'(0)\); hence \(A(0,y)\ge c/|p-y|\) on a small edge subarc, uniformly for \(p\) on a smaller compact subarc by smoothness. A nonzero positive measure on this finite-length subarc has infinite \(1\)-Riesz energy: partition it into \(O(1/r)\) parameter intervals of length \(r\), apply Cauchy–Schwarz to their masses to bound the mass of close pairs below by a positive multiple of \(r\), and integrate with layer-cake weight \(dr/r^2\). This contradicts the uniform \(A(0,y)\) bound. Thus the support edge itself has no mass if it is smooth. Combined with the preceding logarithmic obstruction this excludes a bounded positive trace as well as an edge-supported line mass, conditional on smooth edge geometry. It does not determine whether the ellipsoid's actual two-dimensional density vanishes, diverges integrably, or has more complicated behavior near its actual edge.
