# First signed-equilibrium sign change in both spheroid directions

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 4 resolves separate prolate/oblate first sign changes with certified angle and aspect-ratio ranges; later reentry claims only as expressly proved.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [spheroid-check.cpp](../replay/169/spheroid-check.cpp)
- [spheroid-flat-check.py](../replay/169/spheroid-flat-check.py)
- [spheroid-taylor.py](../replay/169/spheroid-taylor.py)

---

# First positivity thresholds of axisymmetric spheroids

**Scope.** This answers the first-change question for both oblate and prolate spheroids \(S_c=\partial\{x^2+y^2+z^2/c^2\le1\}\), with axial semiaxis \(c>0\). Starting at the sphere \(c=1\) and moving either way, the first signed-density zeros are:
* **Oblate:** at the two poles, at a unique \(c_-\) within the stated near-sphere range, with \(\beta_-=(c_-^2-1)/(c_-^2+1)\in(-.12060,-.12059)\), i.e. \(c_-\) about \(0.88587\).
* **Prolate:** along the entire equator, at a unique \(c_+\) within the stated near-sphere range, with \(\beta_+=(c_+^2-1)/(c_+^2+1)\in(.55620,.55640)\), i.e. \(c_+\) about \(1.87281\).

In the entire interval \(c_-<c<c_+\) the signed density is strictly positive everywhere. At \(c=c_\pm\) it is nonnegative, with exactly the described zeros. Therefore \(M^+=M\) for \(c_-\le c\le c_+\). The complete oblate classification is \(M^+<M\) for every \(0<c<c_-\). On the prolate side \(M^+<M\) throughout \(c_+<c\le\sqrt{1.57/.43}\) (i.e. \(\beta\le.57\)), and again for all sufficiently large \(c\). The first threshold on each side is exact, defined by the unique root of a convergent specified series. **The global prolate non-reentry assertion in the residual intermediate range is not claimed.**

**Source and priority.** [Finch, arXiv:2611.31045v1 §7 item 4](https://arxiv.org/html/2611.31045v1#S7) asks for the first signed-density sign change in a family such as \((1,1,c)\) and does not specify a side of the sphere. It gives no numerical or exact spheroid threshold; its Appendix C.4 harmonic method treats a different triaxial example. Exact author/title and axisymmetric threshold searches did not surface a prior solution; electrostatic weighted Riesz problems and Newtonian or other potential kernels are not this problem. [ArXiv history](https://arxiv.org/abs/2611.31045) showed v1 only at check time. This is not a novelty guarantee.

## 1. Exact tridiagonal system

Pull the surface back to the unit sphere via \(A=\operatorname{diag}(1,1,c)\); let \(\sigma\) be sphere area normalized to one. Multiplying the kernel by a positive scalar does not change its optimizing measures. Crofton and the direction change \(n=A\omega/|A\omega|\) reduce distance to
\[
 K_\beta(u,v)=2\int_{S^2} (1-\beta p(n_z))^{-2}|n\cdot(u-v)|\,d\sigma(n),
 \qquad \beta=\frac{c^2-1}{c^2+1},\quad p(t)=2t^2-1.
\]
Indeed after the change the weight is proportional to \((n^TA^{-2}n)^{-2}\). This gives exactly the displayed denominator on removing another positive scalar. For \(w(t)=(1-\beta p(t))^{-2}\), the signed equilibrium zonal density is represented relative to \(\sigma\) as
\[
 g(\beta,t)=1+\sum_{j\ge1} x_j(\beta)P_{2j}(t),\qquad t=u_z .
\]
Construct the stationary solution in this even rotationally invariant class. It will then have constant potential globally, because symmetries make every other harmonic coefficient vanish. Strict conditional negative definiteness identifies a signed mass-one measure with constant potential as the unique signed maximizer. The positive maximum is attained by weak compactness; hence it equals the signed one exactly when that density is nonnegative. Multiplying angular densities by the positive Jacobian for physical surface area does not alter signs or zeros.

For all normalizations below, \(P_\ell\) is the standard Legendre polynomial, \(\int_{S^2}P_\ell(n_z)^2d\sigma=1/(2\ell+1)\). Funk–Hecke gives projected density \(\frac12 P_\ell(n_z)P_\ell(s)\) on direction \(n\). Consequently the energy pairing of \(P_\ell d\sigma,P_kd\sigma\) is
\[
 \tfrac12 e_{\ell k}\langle wP_\ell,P_k\rangle_\sigma,\quad
 e_{\ell\ell}=-8/[(2\ell-1)(2\ell+1)(2\ell+3)],\quad
 e_{\ell,\ell+2}=4/[(2\ell+1)(2\ell+3)(2\ell+5)] .
\]
On even degrees, other entries beyond that band are zero. These follow from taking two antiderivatives of \(2P_\ell\) for \(\int_{-1}^1|s-t|P_\ell(t)dt\), with no affine term by its value and derivative at 1 for \(\ell\ge2\); for \(\ell=0\) integrate directly to \(1+s^2\).

Let \(E_j=-e_{2j,2j}/(2(4j+1))=4/[(4j-1)(4j+1)^2(4j+3)]\) be the unweighted positive squared energy norm of \(P_{2j}d\sigma\), \(j\ge1\). Require all pairings of \(g\,d\sigma\) with \(P_{2j}d\sigma\), \(j\ge1\), to vanish. For an exact series specification, expand \(w=\sum_{k\ge0}(k+1)\beta^k p^k\). If \(v_{ij,k}\) is the coefficient of \(P_{2i}\) in \(p^kP_{2j}\), the row-normalized equation is \(x=b+Qx\), with \(b_i=0\) except for \(b_1\), and
\[
 Q_{ii}=-\sum_{k\ge1}(k+1)\beta^k v_{ii,k},\qquad
 Q_{ij}=\frac{e_{2i,2j}}{-e_{2i,2i}}\sum_{k\ge1}(k+1)\beta^k v_{ij,k}
 \quad(|i-j|=1),\qquad
 b_1=\frac{e_{2,0}}{-e_{2,2}}\sum_{k\ge1}(k+1)\beta^k v_{10,k}.
\]
All other \(Q_{ij}=0\). Thus the coefficients \(x_{j,n}\) of \(x_j=\sum_n x_{j,n}\beta^n\) are determined by earlier degrees, are rational, and vanish when \(n<j\). The \(v_{ij,k}\) are given by multiplying successively by \(p\) using \(tP_\ell=a_\ell P_{\ell+1}+b_\ell P_{\ell-1}\), \(a_\ell=(\ell+1)/(2\ell+1)\), \(b_\ell=\ell/(2\ell+1)\). The two exact critical parameters are the unique roots in the listed rational brackets of \(g(\beta,1)\) and \(g(\beta,0)\), respectively, with this series definition.

## 2. Uniform complex Taylor and spatial error bounds

Write \(R=13/20=.65\) and use variable \(s=\beta/R\) for coefficient computations. In \(|\beta|\le R\), the complex weight has modulus \(<9\) and real part \(>1/20\), since for \(|z|\le R\), \(|\arg(1-z)|\le\arcsin R\) and \(\Re(1-z)^{-2}\ge(1-2R^2)/(1+R)^2\). On signed mass-zero measures sphere-energy norm is \(\|\eta\|_0^2=4\iint |F_{\eta,n}(\xi)|^2\,d\sigma(n)d\xi\) by one-dimensional Crofton; the weighted sesquilinear form has real part at least \(\|\eta\|_0^2/20\). The linear forcing from the uniform sphere has norm \(<9\) by the cross-energy identity, since its projected CDF minus \(1/2\) is \(\xi/2\) on \([-1,1]\), of \(L^2\) norm \(1/\sqrt6\). Hence each finite Galerkin inverse in norm \((\sum E_j |x_j|^2)^{1/2}\) has norm at most 20 and the coefficient vector of its normalized solution has norm \(<180\) on the complex disk. The same follows on the infinite Hilbert completion by bounded coercivity, or by consistency as the Galerkin limit; the grade support \(j\le n\) and Cauchy bounds show the exact root-defining series converges uniformly on real compact subintervals of \(|\beta|<R\).

Take finite degree index \(J=32\) and Taylor order \(N=300\). Cauchy gives each coefficient vector in \(s\) weighted norm \(\le180\). Using \(A_j=(4j+3)^2/2\ge E_j^{-1/2}\), \(v=t^2\) and \(Q_j(v)=P_{2j}(\sqrt v)\) with \(\sup|Q_j'|\le2j^2\) by Markov, one obtains explicit finite-Galerkin Taylor tails. For \(r=.57\), \(u=r/R\), the omitted terms in the angular quotient \(g_v/\beta\), density values, and their \(\beta\) derivative, respectively, are bounded by
\[
 180\Big(\sum_{j\le J}2j^2A_j\Big)\frac{u^N}{R(1-u)},\quad
 180\Big(\sum_{j\le J}A_j\Big)\frac{u^{N+1}}{1-u},\quad
 180\Big(\sum_{j\le J}A_j\Big)\frac{u^N}{R}\left(\frac{N+1}{1-u}+\frac{u}{(1-u)^2}\right).
\]
The quotient at \(\beta=0\) is the removable series extension.

**Spatial beyond-\(J\) error.** Use the energy-orthonormal basis with \(P_{2j}/\sqrt{E_j}\), \(j\ge1\). In the operator \(-I_w\) its diagonal entry is \(D_j=\langle wY_{2j},Y_{2j}\rangle\), \(Y_\ell=\sqrt{2\ell+1}P_\ell\); the offdiagonal factor multiplying \(\langle wY_\ell,Y_{\ell+2}\rangle\) has magnitude \(e_{\ell,\ell+2}/\sqrt{(-e_{\ell\ell})(-e_{\ell+2,\ell+2})}=\frac12\sqrt{(2\ell-1)(2\ell+7)/[(2\ell+1)(2\ell+5)]}<1/2\).

At a real center \(|\beta|\le.57\), \(2/5<D_j<6\). Conjugate by these diagonal square roots so the normalized real diagonal is 1. Correlation of orthogonal unit functions weighted by \(w\in[m,M]\) is bounded by \((M-m)/(M+m)\): scale both to weighted norm one and compare their sum and difference, which have equal unweighted squared norms. The ratio \(M/m\) here gives correlation bound \(\rho=2(.57)/(1+.57^2)\). In a complex disk of radius \(\delta=1/256\) around the real center, the relative change of \(w\) is at most \(\epsilon=(1-\delta/(1-.57))^{-2}-1\). Entrywise perturbations after conjugation are at most \(\epsilon\) on the diagonal and \(\epsilon/2\) off. In sequence sup norm with weight \((3/2)^{|j-J-1|}\), the two neighboring ratios sum to at most \(13/6\). Thus the norm of the normalized operator minus identity is at most \((13/12)\rho+(25/12)\epsilon<.98\), verified rationally in the checker.

Extend the finite solution by zeros above \(J\). The residual is supported at \(J+1\) by tridiagonality; in the same rescaled basis its magnitude is at most \(2\sqrt{E_J}|x_J^F|\), by the just bounded offdiagonal and \(D_J<6\). Invert by the convergent Neumann series and undo the two scalings. The raw correction satisfies
\[
 |\Delta x_j|\le 200\sqrt{E_J/E_j}\,|x_J^F|(2/3)^{|j-J-1|}.
\]
The same bound for division by \(\beta\) follows by analyticity, including the removable origin. This gives an actual exponentially convergent signed solution, first on real parameters and holomorphically in each neighborhood, with exact stationarity all the way to infinite degree.

For \(r_c=.574\), the differentiated solver's complex disks lie in \(|\beta|\le r_c\); bound \(L=\sup_{|\beta|\le r_c}|x_J^F/\beta|\) by the retained finite polynomial's coefficientwise absolute sum plus a Taylor tail \(180A_J(r_c/R)^N/[R(1-r_c/R)]\). Since \(\sqrt{E_J}<1/8000\), the added spatial bounds for angular quotient and endpoint value are
\[
 \frac{200}{8000} L\, 2\sum_{k\ge0}(2/3)^k A_{J+1+k}\,2(J+1+k)^2,\qquad
 \frac{200}{8000} r_c L\, 2\sum_{k\ge0}(2/3)^k A_{J+1+k},
\]
respectively; the derivative of the endpoint value is bounded by the second expression divided by \(\delta\), by Cauchy. The sums are polynomial-geometric of degree at most 4, with the needed moments \(3,6,30,222,2190\) obtained from \(q\,d/dq\) on \(1/(1-q)\) at \(q=2/3\). All tail evaluations are outward rounded; combined diagnostic upper bounds for angular quotient, endpoint values and endpoint derivatives are about \(0.004975, 1.136\cdot10^{-6},0.0002910\), respectively.

## 3. Replay inputs: exact dyadic recurrences

The standard-library Python generator [spheroid-taylor.py](../replay/169/spheroid-taylor.py) writes `spheroid-table.txt` deterministically. It computes center dyadics on denominator \(2^{1400}\) for the coefficients of \((Rp)^kP_{2j}\), by multiplying through the tridiagonal Legendre basis recurrence with floor rounding. The exact and approximated multiplication rows have absolute sum \(<4\) (exact elementary bound \(5R<4\); approximate check), and each individual approximation has error \(<2^{-1400}\). The initial vector is exact. At step \(k\) the coefficient vector approximation error in sup norm is at most \(k5^k2^{-1400}\): propagate the previous error by row bound 4, then use at most three new coefficient errors times the exact vector bound \(4^k\), plus one floor rounding. The cut index \(J+N+2\) is beyond the support of all powered polynomials. The exact and approximated \(Q,b\) coefficients then differ by at most \(\varepsilon_Q=20(N+1)^2 5^{N+1}2^{-1400}\), since multiplication by \(k+1\), the row offdiagonal factor \(\le4\), and one additional floor round are covered.

Generate finite \(J\) Taylor coefficients sequentially by the same \(x=b+Qx\) recurrence with dyadic approximations, one floor rounding per coefficient. The approximate coefficients have magnitude below \(10^8\), explicitly asserted. Therefore the retained degrees through \(N\) of the exact-system polynomial residual, viewed on \(|s|\le1\), are bounded by
\[
 \varepsilon_{\rm res}=(N+1)[2^{-1400}+(3N10^8+1)\varepsilon_Q]
\]
per coordinate. The higher-order residual terms do not enter the solution's Taylor coefficients of degree at most \(N\). Applying the exact finite inverse bound 20 to this residual polynomial and applying Cauchy shows the approximation error per low-degree raw coefficient is at most \(20J A_J\varepsilon_{\rm res}<2^{-42}\), checked exactly. The output floors once more to denominator \(2^{42}\); the C++ interval replay uses two ulps on each side to enclose the exact finite Taylor coefficients.

The generator also evaluates \(Q'_j(v)\) exactly on the grid \(v=m/1024\) using rational explicit Legendre polynomial coefficients, and floors to denominator \(2^{42}\). One ulp therefore encloses each derivative value. The data table is regenerated, not an independent external input.

## 4. Continuous sign checks and classification

The C++ replay [spheroid-check.cpp](../replay/169/spheroid-check.cpp) uses only the regenerated table and checks \(\partial_v g/\beta>0\) on \(\beta\in[-.13,.57],\,0\le v\le1\). It independently checks the endpoint derivatives \(\partial_\beta g(\beta,1)>0\) for \(-.13\le\beta\le0\), and \(\partial_\beta g(\beta,0)<0\) for \(0\le\beta\le.57\). The finite grid has 768 cells in each of the oblate and prolate parameter segments and 1024 cells in \(v\). For the retained polynomial, pure second derivative bounds in each variable come from sums of absolute Taylor coefficients, using \(\|Q'_j\|_\infty\le2j^2\) and \(\|Q'''_j\|_\infty\le 8j^2(j^2-1)(j^2-4)/15\) (the higher Markov brothers bound on \([0,1]\)). Linear interpolation error is \(\Delta^2\|f''\|_\infty/8\); bilinear interpolation adds the two such bounds. The derivative of the endpoint function has analogous univariate second derivative error. Then add the analytical tails of §2. Endpoint values use \(Q_j(1)=1\), \(Q_j(0)=(-1)^j{2j\choose j}/4^j\). The four rational endpoint signs bracketing the two roots are verified with the same endpoint-value allowance.

Every C++ interval operation widens the ordinary rounded result \(x\) on each relevant endpoint by \(|x|2^{-62}+2^{-2000}\) in binary round-to-nearest with at least 64 significand bits; this covers the elementary operation and outward-endpoint arithmetic roundoffs. The exact dyadic inputs fit the significand. No fast-math or FMA contraction is used.

The angular sign means the unique minimizing \(v\) is 1 for oblate and 0 for prolate; the corresponding physical loci are the poles and equator, respectively. Endpoint values are 1 at the sphere, strictly monotone on each stated parameter interval, and cross zero exactly once. This proves first change, not merely a near-sphere interval or a sampled strict-gap spheroid. By permitting signed variations, a probability can attain the signed supremum only if its potential is constant; equivalently, here use the uniqueness of the constructed signed solution.

**Replay.** In the same directory run `python spheroid-taylor.py`, then `g++ -O3 -std=c++17 -frounding-math -ffp-contract=off spheroid-check.cpp -o spheroid-check` and `./spheroid-check`. No `-DNDEBUG`, `-ffast-math`, or Python `-O`. Check final run records appended below.


## 5. Complete oblate (all ratios), and the sufficiently long prolate end

**Complete oblate gap below \(c_-\).** First extend the same certified pole value to \(-.57\le\beta\le-.13\) with no need to certify angular monotonicity. The added C++ node scan bounds \(g(\beta,1)\) above by the maximum retained-polynomial sample plus its \(\Delta^2/8\) second-derivative allowance and the endpoint tail of §2. This is strictly negative throughout. It joins the first-threshold range at \(-.13\) and reaches \(c=\sqrt{.43/1.57}<.53\).

For all \(0<c\le .53\) there is a different simple uniform strict-gap certificate. Let \(\omega\) be the uniform probability on the equatorial rim, \(I(\omega)=4/\pi\). For all probabilities \(\mu\), the signed zero-mass energy expansion gives
\[
 I(\mu)\le 2\max U_\omega-I(\omega).
\]
At physical target cylindrical coordinates \((r,z)\), the rim potential is
\[
 U_\omega(r,z)=\frac2\pi\int_0^1
  \frac{\sqrt{1+r^2+z^2-2r(1-s^2)/(1+s^2)}
        +\sqrt{1+r^2+z^2+2r(1-s^2)/(1+s^2)}}{1+s^2}\,ds .
\]
This uses \(\cos\phi=(1-s^2)/(1+s^2)\) on a half-quadrant of the ring average and reflection for the second square root; more precisely \(\phi\in[0,\pi/2]\), then pair with \(\pi-\phi\). The integrand before the factor \(2/\pi\) is 8-Lipschitz in \(s\): each distance has at most 2 derivative by the speed of its circle point, each distance is at most 2, and \(2s/(1+s^2)^2\le1\). The target meridian parameter \(t\in[0,1]\), \((r,z)=(2t/(1+t^2),c(1-t^2)/(1+t^2))\), has speed at most 2, so the potential is 2-Lipschitz in \(t\). For each \(t\), \(U_\omega(r,z)\) grows with \(c\), by monotonicity in \(z^2\). Using \(c_0=53/100\), rational \(t\)-grid spacing \(1/256\), 256 midpoint \(s\) panels, exact integer square-root upper enclosures, midpoint error \(2/256\) inside the integral, and \(2/\pi<100/157\), the small verifier [spheroid-flat-check.py](../replay/169/spheroid-flat-check.py) certifies a common upper bound \(U_*<257/200\) for all those potentials (including the target-grid allowance \(1/256\)).

The signed measure of mass \(4/3\) uniformly on the rim and \(-1/6\) at each pole has exact energy
\[
 J(c)=\frac{16}{9}\frac4\pi-\frac89\sqrt{1+c^2}+\frac c9.
\]
This is concave in \(c\), so its minimum on \([0,c_0]\) is at one endpoint. The same verifier checks a strict lower bound for both endpoint energies greater than \(2U_*-14/11\), using \(4/\pi>14/11\) and upper rational enclosures for the square roots. Thus \(M^+<M\) for every \(0<c\le.53\). It overlaps the pole certificate and proves the **entire oblate classification**: equality iff \(c\ge c_-\) for \(0<c\le1\).

**Sufficiently long prolate spheroids.** Here there is an analytic non-effective end interval. Suppose along \(c\to\infty\) a maximizing probability also maximized over signed measures. It would have constant potential by signed directional variations. Scale major semiaxis to 1 and put \(\kappa=1/c\) so the surface axes are \((\kappa,\kappa,1)\). Symmetrize the probability by axial rotation and equatorial reflection. With \(s=|z|\) for a source point, pole potential is at least 1 by axial distance alone; equator potential is at most \(Es+4\kappa^2+2\kappa P(s<1/2)\) using \(\sqrt{s^2+\kappa^2d^2}\) with \(d\le2\). Thus \(E(1-s)\le8\kappa^2\) for \(\kappa\le1/8\).

Fold to the positive tip and let the transverse rescaled vector \(T\in\mathbb R^2\) have magnitude \(\sqrt{2(1-s)}/\kappa\) and same azimuth as the source. Its second moment is uniformly bounded by 16, and a subsequence tends weakly to a radial probability \(\theta\) with \(S=E|T|^2<\infty\). A fixed target parameter \(t\in\mathbb R^2\) corresponds to physical coordinates \((\kappa^2 t\sqrt{1-\kappa^2|t|^2/4},\,1-\kappa^2|t|^2/2)\). Subtract potential at the tip and divide by \(\kappa^2\). Same-tip distances converge after scaling to the paraboloid chord
\[
 D(t,T)=\sqrt{|t-T|^2+(|t|^2-|T|^2)^2/4}.
\]
Opposite-tip distance differences converge to \(-|t|^2/2\). These are uniform on bounded source parameters; the scaled distance differences are globally bounded by the scaled target displacement (triangle inequality), so the moment bound controls the weak-convergence tails. The limiting implication is that \(W(t)=E D(t,T)-|t|^2/2\) is constant on the whole transverse plane.

Write \(r=|t|\), \(s=|T|\), \(A=|r^2-s^2|/2\), and \(B=r^2+s^2-2rs\cos\phi\), with uniformly averaged azimuth. If \(R(r,s)\) is the azimuthal mean of \(\sqrt{A^2+B}-A\), then
\[
 W(r)=-S/2+E(s^2-r^2)_++ER(r,s).
\]
The bound \(R\le 3+3s\) follows by using \(B/(2A)\le(r+s)/(r-s)\le3\) for \(r\ge2s>0\), and \(\sqrt B\le r+s\le3s\) otherwise (the zero cases are immediate). For fixed \(s\), \(R\to1\) as \(r\to\infty\); hence dominated convergence gives the constant value \(1-S/2\).

Concavity of \(\sqrt{A^2+r^2+s^2-2rs x}\) in \(x\in[-1,1]\), and \(E\cos\phi=0\), show \(R\) is at least the mean gains at \(\cos\phi=\pm1\). These endpoint gains yield
\[
 R(r,s)\ge\frac12\big[b\,p(a)+a\,p(b)\big]\ge r\,p(r),
 \quad a=r+s,\ b=|r-s|,\quad p(v)=\sqrt{1+v^2/4}-v/2.
\]
The second inequality pairs the larger weight \(a\) with the larger value \(p(b)\), uses convexity of \(p\), then \((a+b)/2=\max(r,s)\) and the increase of \(v p(v)=1-p(v)^2\). Thus \(r^2(R-1)\ge-1\) uniformly. For fixed \(s\), expansion \(\sqrt{A^2+B}-A=B/(2A)-B^2/(8A^3)+O(r^{-4})\) as \(r\to\infty\) and azimuthal mean show \(r^2(R-1)\to2s^2-1\). Constancy implies \(E(R-1)\le0\), and Fatou with the common lower bound gives \(S\le1/2\). At the tip, by strict concavity,
\[
 1-S/2=W(0)=E\sqrt{s^2+s^4/4}\le\sqrt{S+S^2/4}.
\]
This forces \(S=1/2\) and equality in Jensen, hence \(s=1/\sqrt2\) almost surely. Radial symmetry means uniform on that transverse circle. But then \(W(0)=3/4\) and \(W(r)=4/(\pi\sqrt2)-1/4<3/4\) at \(r=1/\sqrt2\), a contradiction. Consequently \(M^+<M\) uniformly for all sufficiently large \(c\).

Thus the only remaining *global* classification gap is prolate ratios beyond the explicit bound \(\beta=.57\) and before the non-effective sufficiently-large end. This does not affect the exact first thresholds on both sides.


**Existence for every finite \(c>0\).** The same real tridiagonal argument also gives a continuous signed equilibrium for every fixed \(|\beta|<1\), even outside the certified sign ranges. Indeed its weight ratio is finite and the correlation constant \(\rho(\beta)=2|\beta|/(1+\beta^2)<1\). Choose \(b>1\) so close to 1 that \((b+b^{-1})\rho(\beta)/2<1\). After conjugating by the real positive diagonal, invert in the sup norm weighted by \(b^j\); the forcing is only in the first degree \(j=1\). This gives exponential decay, continuous signed density and constant potential. Thus each established strict gap also implies an actual signed-density sign change, not just absence of probability attaining a signed supremum.

**Recorded replay (2026-11-28).** The deterministic integer Taylor/profile generator, expanded continuum C++ checker and flat oblate verifier all passed, exit zero. The C++ diagnostics for oblate/prolate angular quotient minimum before allowances were respectively \(7.41602, .260637\), with allowances \(.00499327,.0197081\). The signed endpoint derivative diagnostics aiming for a negative sign (negating the oblate derivative) were \(-7.15002,-.0987077\), with allowances \(.000291271,.00036204\). Endpoint bracket sample values were \((-3.92768,+3.37204)\cdot10^{-5}\) oblate and \((+1.10964,-1.42849)\cdot10^{-5}\) prolate, against tail \(1.1355\cdot10^{-6}\). Middle-oblate pole sample maximum \(-.0679523\) had allowance \(3.45074\cdot10^{-5}\). These are rounded diagnostics only; the actual interval assertions are strict. The fourth replay command, in the same directory, is `python spheroid-flat-check.py`.
