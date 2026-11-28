# Strict positivity gap on the Larcher–Schmid–Wolf ellipsoid

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S6).

**Verified scope:** For the specified surface 10x²+15y²+12z²=15, M−M⁺>1/500000; no attainment or arbitrary ellipsoid claim.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [ellipsoid-lsw-positivity-gap.py](../replay/165/ellipsoid-lsw-positivity-gap.py)

---

# A rigorous positive-energy gap for the Larcher–Schmid–Wolf ellipsoid

**Result (2026-11-28).** On the ellipsoid **surface** \(\mathcal L=\{10x^2+15y^2+12z^2=15\}\), let \(M\) and \(M^+\) be the suprema of Euclidean distance energy over signed mass-one measures and probability measures, respectively. Then
\[
                         M(\mathcal L)-M^+(\mathcal L)>\frac{1}{500000}.
\]
The proof uses a signed polynomial trial, a nonnegative polynomial test, and exact rational sphere moments. It applies to all probabilities, not just absolutely continuous or discretized trials, and does not assume that the signed maximum is attained. It does not certify the actual support or its edge behavior, nor the reported decimal gap.

**Source and priority.** [Finch, arXiv:2611.31045v1 §6, Appendix C.4–5](https://arxiv.org/html/2611.31045v1#S6) reports a numerical \(M-M^+\) near \(9.66\cdot10^{-6}\) and explicitly calls the separation nonrigorous. His harmonic Galerkin formulation is the starting point, with our exact directional-weight polynomial and dual residual supplying the proof. [Larcher–Schmid–Wolf, Acta Math. Hungar. 87 (2000), 295–316](https://doi.org/10.1023/A:1006773702255), Example 3, studied the same ellipsoid and approximated its positive maximum on a mesh. That estimate is not an upper bound on the continuum positive problem, let alone a comparison with the signed maximum. The [arXiv history](https://arxiv.org/abs/2611.31045) shows v1 only at check time; exact searches by title, author, ellipsoid coefficients and result found no prior rigorous strict-gap proof. This is not a novelty guarantee.

## 1. Exact anisotropic energy and a residual bound

Represent a point of the surface as \(Au\), \(u\in S^2\), with \(A=\operatorname{diag}(\sqrt{3/2},1,\sqrt5/2)\). Write \(\sigma\) for sphere area normalized to mass one. For a directional weight \(w\) define
\[
 K_w(u,v)=2\int_{S^2}w(n)|n\cdot(u-v)|\,d\sigma(n).
\]
Let \(I_w(\xi,\eta)\) be the bilinear energy of that kernel, and \(I_w(\xi)=I_w(\xi,\xi)\). Unweighted \(K_1\) is ordinary sphere chord distance. Crofton and the change of direction \(n=A\omega/|A\omega|\) give
\[
 (\det A)|A(u-v)|=K_W(u,v),\qquad
 W(n)=|A^{-1}n|^{-4}=(1-q(n))^{-2},\quad q(n)=n_x^2/3+n_z^2/5.
\]
In fact the spherical Jacobian of the direction map is \(\det A/|A\omega|^3\) (compare infinitesimal volume cones), and the integrand originally contributes another factor \(|A\omega|\). Here \(0\le q\le1/3\). Take \(W_K=\sum_{k=0}^{K}(k+1)q^k\) with \(K=14\); then
\[
 0\le W-W_K\le\tau=3^{-(K+1)}\left(\tfrac32(K+2)+\tfrac34\right).
\]

For a signed measure \(\eta\) of mass zero define \(\|\eta\|_0=\sqrt{-I_1(\eta)}\). If \(F_{\xi,n}\) is the distribution function of the projection \(n\cdot u\) of measure \(\xi\), integration of indicator differences gives
\[
 -I_w(\eta)=4\iint_{S^2\times[-1,1]} w(n)F_{\eta,n}(t)^2\,d\sigma(n)\,dt,
\quad
 I_w(\nu,\eta)=-4\iint w(n)(F_{\nu,n}(t)-\tfrac12)F_{\eta,n}(t)\,d\sigma(n)\,dt
\]
when \(\nu\) has mass one. Thus \(-I_W(\eta)\ge\|\eta\|_0^2\). Also \(|F_{\nu,n}-1/2|\le\|\nu\|_{\rm TV}/2\), so when \(\|\nu\|_{\rm TV}<2\) the tail error obeys
\[
 |I_{W-W_K}(\nu,\eta)|\le4\tau\|\eta\|_0 .
\]
Cauchy–Schwarz for \(-I_1\) on mass-zero measures follows directly from its projection formula (or positivity of the bilinear form).

## 2. Finite dual norm and exact moments

For orthogonal real spherical harmonics \(H_j\) of degree \(\ell_j\), put \(N_j=\int H_j^2\,d\sigma\). For any polynomial \(f=\sum f_jH_j\) restricted to the sphere, its functional on mass-zero measures has bound
\[
 |\int f\,d\eta|\le \|f\|_*\|\eta\|_0,\qquad
 \|f\|_*^2=\sum_{\ell_j>0}\frac{f_j^2N_j}{-\lambda_{\ell_j}},
\quad
 \lambda_\ell=-4/[(2\ell-1)(2\ell+1)(2\ell+3)]\quad(\ell>0).
\]
To see this, the sphere distance operator sends \(H_j\,d\sigma\) to potential \(\lambda_{\ell_j}H_j\). Use the signed mass-zero density \(\sum_{\ell_j>0}(f_j/\lambda_{\ell_j})H_j\) as a preimage of \(f\) up to its constant, then apply energy Cauchy–Schwarz. This is valid for any signed Borel measure in the other slot.

For clarity, the rational Galerkin calculation is as follows. The projection of \(H_j\,d\sigma\) onto direction \(n\) has density \(\tfrac12 H_j(n)P_{\ell_j}(t)\) on \([-1,1]\), by azimuthal averaging or Funk–Hecke, where \(P_\ell\) is the Legendre polynomial. Thus the energy matrix of \(K_w\) is
\[
 I_w(H_i\sigma,H_j\sigma)=\tfrac12 e_{\ell_i,\ell_j}\int w H_iH_j\,d\sigma,\quad
 e_{\ell,k}=\iint_{[-1,1]^2}|s-t|P_\ell(s)P_k(t)\,ds\,dt .
\]
For even degrees,
\[
 e_{\ell,\ell}=\frac{-8}{(2\ell-1)(2\ell+1)(2\ell+3)},\quad
 e_{\ell,\ell+2}=\frac4{(2\ell+1)(2\ell+3)(2\ell+5)}
\]
and other entries outside this diagonal band vanish. Indeed \(F_\ell(s)=\int_{-1}^1|s-t|P_\ell(t)dt\) is \(1+s^2\) for \(\ell=0\). For \(\ell\ge2\), \(F_\ell''=2P_\ell\), and integrating \(P_\ell\) twice by the Legendre antiderivative identity gives a linear combination of \(P_{\ell-2},P_\ell,P_{\ell+2}\) with coefficients \( \frac2{2\ell+1}((2\ell-1)^{-1}, -(2\ell-1)^{-1}-(2\ell+3)^{-1}, (2\ell+3)^{-1})\) respectively; the endpoint conditions \(F_\ell(1)=F'_\ell(1)=0\) fix integration constants. The unweighted eigenvalues above also follow from the matrix at \(w=1\) by orthogonality (and the odd degrees may be obtained by the same recurrence for \(\ell\ge2\), with \(\lambda_1=-4/15\) by direct integration, although only even degrees are used).

The trial density, the directional weights and the test are even in every coordinate. Use rational harmonics based on the \(y\)-axis,
\[
 H_{\ell m}(x,y,z)=\frac{1}{d_{\ell m}}P_\ell^{(m)}(y)\operatorname{Re}(x+iz)^m,\qquad
 0\le m\le\ell,\quad \ell,m\text{ even}.
\]
Here \(P_\ell^{(m)}\) is the ordinary \(m\)-th derivative and \(d_{\ell m}\) is the smallest power of 2 at least 1 whose square is at least the unscaled squared norm. The latter is \((\ell+m)!/((2\ell+1)(\ell-m)!)\), divided by 2 when \(m>0\), by the standard associated-Legendre normalization and the cosine azimuthal average. These give the entire reflection-even subspace in their harmonic degrees: in the polar representation only even \(m\) cosine terms survive the \(x,z\) reflections, and \(y\)-reflection then implies even degree. Exact integration in their monomial expansion uses
\[
 \int x^{2i}y^{2j}z^{2k}\,d\sigma=
 \frac{(2i-1)!!(2j-1)!!(2k-1)!!}{(2(i+j+k)+1)!!},
\]
obtained also by comparing products of Gaussian moments and the radial Gaussian moment.

## 3. Certificate and quantitative comparison

The 28 trial coefficients in [ellipsoid-lsw-positivity-gap.py](../replay/165/ellipsoid-lsw-positivity-gap.py) explicitly specify a polynomial density \(v\) of degree 12; \(\nu=v\,d\sigma\) has mass one (constant coefficient 1). The other coefficients need not be positive; all are rational with denominator \(10^{12}\). The verifier confirms \(\int v^2d\sigma<4\), so \(\|\nu\|_{\rm TV}<2\).

The potential \(f=U_{W_K,\nu}\) is a polynomial on the sphere of degree at most 14. Indeed the projected density is a finite Legendre sum, and its potentials \(F_\ell\) above are polynomials of degree at most \(\ell+2\); composition with \(n\cdot u\) and integration over \(n\) retain this bound. It is reflection-even. Accordingly its exact nonconstant coefficients are \(I_{W_K}(\nu,H_j\sigma)/N_j\) in the displayed basis through degree 14, giving
\[
 \|f\|_*^2=\sum_{0<\ell_j\le14}
  \frac{I_{W_K}(\nu,H_j\sigma)^2}{(-\lambda_{\ell_j})N_j}
 < (1/5000000)^2.
\]
All terms are computed by rational moments and the polynomial \(W_K\); there is no high-harmonic remainder except the already bounded directional-weight tail. Thus
\[
 |I_W(\nu,\eta)|\le C\|\eta\|_0,\qquad C=1/5000000+4\tau.
\]
For the nonnegative test \(h=y^{32}\), the exact normalized moments check
\[
 \|h\|_*<11/4,\qquad
 -\int h\,d\nu>(11/4)d,\qquad d=169/100000.
\]
To compute its norm, only zonal harmonics \(P_\ell(y)\), \(\ell\le32\), occur; the coefficient is \((2\ell+1)\int hP_\ell(y)d\sigma\) and the squared harmonic norm is \(1/(2\ell+1)\).

For any probability \(\mu\) on the sphere set \(\eta=\mu-\nu\). Since \(h\ge0\), these checks give \(\|\eta\|_0>d\). Bilinear energy expansion and \(W\ge1\) give
\[
 I_W(\mu)\le I_W(\nu)+2C\|\eta\|_0-\|\eta\|_0^2
               \le I_W(\nu)-d(d-2C),
\]
where the last step uses \(d>C\). The verifier checks \(d(d-2C)>(7/5)/500000\). Since \(\det A=\sqrt{15/8}<7/5\), this uniform inequality proves the claimed original Euclidean gap by taking the probability supremum and using the signed trial as a lower bound on \(M\).

**Replay.** `python ellipsoid-lsw-positivity-gap.py uses only the Python standard library and exact integers and fractions, and passed. Do not use `-O` because assertions are the checks. No numerical solver, external data, mesh quadrature, or approximate square roots enter the proof. The coefficients were initially suggested by a floating solve, but the fixed rational vector is independently verified. Diagnostic approximate values (not used in proof) are \(\int v^2d\sigma\approx1.56424\), \(\|f\|_*^2\approx1.29633\cdot10^{-14}\), \(\tau\approx1.72487\cdot10^{-6}\), \(\|h\|_*^2\approx7.49460\), and \(-\int h\,d\nu\approx.00465983\).
