# Certified free-boundary spectral method for symmetric analytic ovals

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 6: high-precision certified method under reflection symmetry and the stated two-positive-jump-arc/strict-gap hypotheses, including both example ellipses. Not arbitrary topology.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [fb-claim.dat](../replay/178/finch-free-boundary-replay/fb-claim.dat)
- [fb-old.dat](../replay/178/finch-free-boundary-replay/fb-old.dat)
- [fb3.dat](../replay/178/finch-free-boundary-replay/fb3.dat)
- [fb5.dat](../replay/178/finch-free-boundary-replay/fb5.dat)
- [fbcheck.cpp](../replay/178/finch-free-boundary-replay/fbcheck.cpp)
- [fbconstants.dat](../replay/178/finch-free-boundary-replay/fbconstants.dat)
- [fbconstants.py](../replay/178/finch-free-boundary-replay/fbconstants.py)
- [fbgen.cpp](../replay/178/finch-free-boundary-replay/fbgen.cpp)

---

# Finch §7(6): a certified free-boundary spectral method on two-arc analytic curves

**Result and scope.** A bordered second-kind Fredholm equation, followed by a scalar zero, locates the unknown arc endpoints and computes the extremal probability measure with geometric spectral convergence. A posteriori bounds certify arbitrarily many digits of its distance energy. The theorem applies to real-analytic embedded strictly convex plane ovals with two perpendicular reflection symmetries and effectively specified analytic coordinates, in the class where the optimizer's contact set consists of two nondegenerate opposite tip arcs, its density is strictly positive up to their interior edge traces, and those traces jump to zero. Neither the arc endpoints nor their position on a grid are inputs. No claim here covers arbitrary support topology or surfaces. Finch's [§7 item 6](https://arxiv.org/html/2611.31045v1#S7) asks for a high-precision free-boundary spectral method when positivity matters; this answers it in the stated curve regime, including both of his gap ellipses, whose hypotheses were previously certified in [separate item 7 work](159-two-support-arcs-and-four-positive-edge-jumps-for-probability-equilibrium.md). The new work is the free-boundary solve/convergence/precision certificate, not another proof of that support shape.

[Source v1](https://arxiv.org/abs/2611.31045) is the only version found on 2026-11-28. Its §5.4–5.5/C.1–C.2 use large grids for the positive problem and C.3 uses Fourier Galerkin for the **signed** problem. [Larcher–Schmid–Wolf](https://doi.org/10.1023/A:1006773702255) used finite point sets, not the unknown-edge Fredholm system below. Exact title, author, and kernel/free-boundary method searches did not identify a prior equivalent method or high-precision certified values for these two cases; no novelty guarantee.

## 1. Reduce the free boundary to a scalar atom coefficient

Write K(x,y)=|x-y|, U_ν(x)=∫K(x,y)dν(y), I(ν)=∫U_νdν. The energy is strictly conditionally negative definite: if η is a nonzero finite signed measure of mass zero, I(η)<0. This is Finch Lemma A.2 (or integrate the one-dimensional identity I(η_projection)=−2∫F_η² by Crofton). Thus the positive optimizer μ exists, is unique, is symmetric, and satisfies U_μ≤M⁺ and equality on its support. Conversely these conditions suffice, by
I(ν)=I(μ)+2∫U_μd(ν−μ)+I(ν−μ).

Choose a real-analytic coordinate w on the first-quadrant arc, with w=0 at the major tip and w=1 at the minor tip, positive arclength speed v(w), and let R_w be the probability averaging all four reflected copies of the point at w. (At w=0 two copies coincide; this causes no problem.) Each candidate cap ends at some b∈(0,1); allow both a signed normalized-coordinate density p on x∈[0,1] and a total endpoint atom α across the four endpoints:
ν_{b,p,α}=∫₀¹R_{by}p(y)dy+α R_b.
We want constant potential on the two associated arcs. The possibility α≠0 on a *prescribed* support is crucial; an unknown endpoint is not a plain truncation of the signed equilibrium on the entire oval.

Let s denote arclength around the curve. Off the diagonal put L(s,r)=∂²_s|X(s)−X(r)|, with its continuous diagonal extension 0. Distributionally
U_ν''=2ν+F_ν(s)ds,  F_ν(s)=∫ L(s,r)dν(r).
Indeed an analytic unit-speed curve gives the local chord form |s−r|g(s,r) with analytic g=1+O((s−r)²). The factor makes L continuous across the diagonal and gives an upward first-derivative jump 2 at an atom. With \bar L(w,z) the source-reflection average, define the compact integral operator and endpoint column
(T_b p)(x)=2b v(bx)∫₀¹ \bar L(bx,by)p(y)dy,   f_b(x)=2b v(bx)\bar L(bx,b).
The system is
p+T_b p+α f_b=0,    ∫₀¹p+α=1.                                    (1)
The factor 2b v appears because in the first quadrant the full measure has arclength density p(x)/(4b v(bx)). A solution has U''=0 on the open arc (across the tip as well, since there is no tip atom); reflection forces derivative zero at the tip. Thus (1) is precisely constant potential on the prescribed arcs, with equal constants by symmetry. Endpoints follow by continuity; potential need not be constant outside.

On C([0,1])×R the bordered operator is identity plus a compact operator (including all scalar rows/columns). Its homogeneous solution would be a mass-zero stationary signed measure supported on the arcs. Its energy would be zero, so it vanishes and p=α=0. By the Fredholm alternative it is invertible at every 0<b<1. Write its solution as (p_b,α_b). At the true unknown endpoint b*, ν_{b*,p_{b*},0}=μ by the stationary equation, so α_{b*}=0.

**The root is simple without a numerical condition number.** The kernels in (1) split at y=x into analytic signed branches with fixed split geometry; the factors |bx−by| and those from reflected copies can be given their appropriate fixed signs before complexifying b. Hence b↦(p_b,α_b) is analytic locally in C×R by inversion. The density is also analytic in x, as shown next. Differentiate ν_b at b=b* as a functional on continuous tests. Differentiating the density at fixed w gives a continuous density on the arc and an endpoint term (p_{b*}(1)/b*)R_{b*}; the existing endpoint atom contributes α′(b*)R_{b*} because α(b*)=0 and R_b varies weakly continuously. The derivative is a finite mass-zero signed measure, has constant potential on every fixed point strictly inside the true arcs by differentiating their stationary identities, and therefore on their closure. Its energy is zero, forcing it to vanish. Its endpoint atom gives the exact transversality
α′(b*)=−p_{b*}(1)/b*<0.                                            (2)
This converts the endpoint jump into the condition needed for convergent free-boundary location. It also avoids having to estimate a tiny positive-vs-signed energy difference when selecting the endpoint.

## 2. Spectral convergence and a stopping certificate

In a fixed small complex neighborhood of each closed real branch the chord factors and \bar L are analytic after choosing the sign at the diagonal (and the signs of nonzero chords consistently). Equivalently split real T_b into a fixed-limit integral with one branch kernel plus a Volterra integral from 0 to x of the difference of the branch kernels. The first term applied to continuous p is analytic in x; so is the f_b term (always the y≥x branch). The resulting analytic Volterra equation extends its solution to a small convex complex neighborhood of [0,1]: extend the integration along line segments and use the usual Neumann series there; iterated integrals of bounded kernels are bounded by (C|x|)^j/j!, and uniqueness on the real interval identifies the extension. Bounds are uniform on compact b-neighborhoods of b*.

Let P_N be Chebyshev interpolation of degree N−1 in the normalized coordinate x. The spectral Fredholm equation replaces the first row of (1) with p+P_N(T_b p+α f_b)=0; keep the exact scalar integral row. On continuous inputs T_b has a uniform Lipschitz output bound, by the continuous branch matching and bounded branch partial derivatives. Chebyshev interpolation converges in operator norm on such a family: the Lebesgue constant is O(log N), and degree N−1 Bernstein polynomial approximation gives uniform error O(N^−1/2) for a unit Lipschitz ball. For example with first-kind roots x_j=(1+cos θ_j)/2, θ_j=(j+1/2)π/N, cardinal functions satisfy
|L_j((1+cos θ)/2)|≤min(2,π/(N|θ−θ_j|)).
This follows by writing L_j using T_N, using |sin Nφ|≤N|sin φ|, and using sin((θ+θ_j)/2)≥sin θ_j/2; summing by angular distance proves the logarithmic bound. Invertibility therefore persists uniformly for large N with bounded inverse. Subtracting the exact solution from the collocation solution and using (1) shows that its error is bounded by a constant times ||(I−P_N)p_b||_∞. The latter is geometrically small by analyticity (Chebyshev coefficients are bounded by 2Cρ^−j in a Bernstein ellipse of radius ρ>1). Hence p_{b,N} and α_{b,N} converge geometrically uniformly near b*. Equation (2) and continuity give zeros b_N with |b_N−b*| geometrically small: at distance a suitable constant times the uniform α-error on either side, signs differ. The corresponding densities have geometric error too. Chebyshev–Lobatto collocation works as well by its analogous cardinal estimate; the companion generator uses it.

For each target collocation node the quadrature is split at x, rescaling each part to [0,1], before Gauss integration. A fixed Bernstein ellipse of radius ρ>1 is available for kernel branches after that rescaling. A polynomial of degree N−1 with real sup norm 1 has complex growth at most 2Nρ^N; the affine rescaling of either integration piece maps the Bernstein ellipse into itself by convexity, since its other endpoint is real. The Gauss tail bound is thus O(Nρ^{N−2G}) with G nodes; G≥N+constant retains geometric operator accuracy. This justifies spectral implementation with quadrature, not merely an exact-integration idealization. Arbitrary interval precision can then make rounding error subordinate.

**A posteriori energy bracket.** At a numerical root drop any residual α and normalize its interior polynomial p exactly. Verify p≥0; this eventually succeeds since the true density has a positive minimum in the stated class. For the resulting probability ν let U₀=U_ν at candidate edge b, d≥sup_{0≤w≤b}|U_ν(w)−U₀|. On a short interval [b,c] outside the candidate cap verify F_ν<0, and let e bound initial positive arclength slope times its length; then U_ν−U₀≤e there by concavity. On [c,1] verify U_ν<U₀. These latter strict inequalities eventually hold: the true forcing is negative near the edge by its positive jump, and the actual contact set ends at b*, giving a uniform strict gap on [c,1] for any fixed c>b*; continuity transfers them to close trials. Piecewise analytic quadrature/interpolation gives certified d,e of arbitrarily small size. Energy expansion and I(μ−ν)≤0 give
U₀−d ≤ I(ν) ≤ M⁺ ≤ 2 sup U_ν−I(ν) ≤ U₀+2max(d,e)+d.             (3)
If no initial endpoint estimate is supplied, scan for sign changes of α_N in increasingly fine rational meshes, and test these strict inequalities and (3). The true simple root is eventually bracketed and accepted to every prescribed accuracy; spurious roots cannot give false bounds by (3). This is a convergent certification algorithm for this precise class, not a sampling lower bound from a mesh of admissible point masses.

## 3. The ellipse certificate and 24-digit computation

Curve x(t)=(a cos t,sin t), a=3,5; w=tan(t/2) in the first quadrant. The coordinate maps are elementary rational functions. For target z and source w set D=(1+z²)(1+w²), V(z)=1+4(a²−1)z²/(1+z²)² and
B=(|z−w|, z+w, 1+zw, 1−zw),
A=(a²(z+w)²+(1−zw)², a²(z−w)²+(1+zw)²,
   a²(1−zw)²+(z+w)², a²(1+zw)²+(z−w)²).
The reflected average distance is Σ B_j√A_j/(2D). The reflected forcing kernel rescaled by V(z)²/a² is the average
H(z,w)=¼ Σ [B_j/√A_j][V(z)D/(2A_j)−1].
These identities follow from half-angle difference factors and the arclength distance second derivative, derived explicitly in the companion item 7 note. With v(z)=2√V(z)/(1+z²), insert F=(a²/V²)H in (1). At each x_i the numerical generator integrates using that equation, appends the separate column 2b v(bx_i)(a²/V(bx_i)²) H(bx_i,b) and the exact mass row with a unit entry for α. It solves the bordered linear system at degree 105 and zeros α by secant iterations. The resulting rational-decimal trials have b≈.629343539604003392348514 and .327274332325116520376771, respectively. These displayed endpoints describe the trial, not a certified endpoint rounding claim. Floating generation is heuristic only; the independent proof uses the explicit rational decimals, their exact normalization, and inequalities (3).

### Rigorous finite checker

The current trial is p(x)=Σ_{j=0}^{105}c_j T_j(2x−1), with exact rational coefficients and b; normalization B=Σ_{even j}c_j/(1−j²). The checker verifies .99<B<1.01, Σ|c_j|<6, Σj²|c_j|<18, Σ2^j|c_j|<65. The tests p(k/8192)>.005 imply p>0 everywhere since |p′|≤36. In the rational input comparison it also verifies ∑|c_j−c_j^old|<10^−11 (pad the old degree-49 series with zeros), |b−b_old|<10^−12, and B_old>.99. The old trials are those of the already verified item 7 certificate, reproduced verbatim in fb-old.dat. Both there are positive. Thus the L¹ change of normalized weights in x is <2.03·10^−11, and a coupled source point moves by at most 2a|b−b_old|≤10^−11.

For the earlier trials, that rigorous replay proves rescaled H_νold<−.002 for 0≤z≤c and U_νold(z)−U_νold(b_old)<−1.5·10^−5 on [c,1], with c=.69,.37 respectively. In these cap ranges |h_t|≤7 and its source-angular Lipschitz constant is ≤51 (see item 7 proof; V≤12). The source angle change is at most 2·10^−12. Consequently the new H changes by <3·10^−10 and is strictly negative through c. For potential, the norm change and coupled source displacement give a uniform difference <2.2·10^−10. Comparing reference potentials also moving their target gives slack loss <4.5·10^−10, far smaller than the exterior gap. Hence the only new high-accuracy checks are the potential deviation over the trial cap, and its derivative at b. Since 1≤ds/dz≤2a for z∈[0,1], and 2a(c−b)<1, the bound e=|∂_zU_ν(b)| suffices in (3).

**Analytic bounds.** For real z∈[0,1], w∈[0,b]⊂[0,.64], let each vary in a complex disk of radius 1/32. Each radicand factor A_j=(f+ig)(f−ig) has factors of modulus ≥1 on the real base; the variation of zw is <.053 and of z±w is ≤1/16. Factor variation is <.37, with complex factor modulus <11. Thus the square root branches continue with .6<|√A_j|<11. Also .89<|D|<3.1 and |B_j|<1.73. The distance branch has modulus <43, and at fixed real target b its target derivative at complex source modulus <600, by its explicit derivative: at real z, |A'_j|/2<43, |B'_j|≤1 and |2z/(1+z²)|≤1, so even the unreduced term 2B_j√A_j/D has derivative bounded by 2(.89)^−1(11+1.73·43/.6+1.73·11)<600. If x is within .096 of [0,1], the scaled argument 2x−1 lies in the radius-2 Chebyshev ellipse (its semiaxes 1.25,.75; bound coordinates by 1.192,.192); |p(x)/B|<66. For the analytically continued cap potential in a target disk, split using w=zu and w=z+(b−z)u, real u∈[0,1]; then |Δw|≤|Δz| and |Δx|≤(1/32)/b<.096. The total absolute length of both normalized pieces is <1.2; hence continued U_ν is bounded by 4000. In a quadrature subpanel the complex branches are bounded by 4000 for distance and 40000 for the target derivative, including trial density. At the derivative target b, use the z≥w formula and differentiate at fixed w; no atom prevents a first-derivative jump.

**Certified quadrature.** In each of 8 equal panels of the rescaled source variable use 56-point Gauss–Legendre (exact through degree 111). The radius-2 Bernstein ellipse of a panel is contained in its 3/64 neighborhood, hence the source perturbation is <.64·3/64<1/32 and normalized source perturbation ≤3/64. (For an ellipse around an interval, the maximum distance to the interval is its imaginary semiaxis.) If the analytic function's ellipse bound is C, truncate the Chebyshev expansion through 111: its uniform error is ≤4C·2^−112. Quadrature is positive and exact up to that degree, so total error is ≤8C·2^−112, averaged by panel lengths and real split proportions. For C≤40000, this is <10^−28. Roots and weights are enclosed by exact Fraction checking of polynomial sign changes and the usual Gaussian weight formula; all 56 pairwise disjoint brackets exhaust the roots.

**Certified cap interpolation.** On 64 equal target cells, each of length l=b/64<1/96, evaluate the 32 mapped exact first-kind Chebyshev roots (bracketed by exact polynomial signs). With normalized monic product 2^{1−64}T_{32}(2x−1), the real interpolation remainder has absolute value bounded by 4000(32l)^32·2^{1−64}<10^−29. The cardinal inequality |L_j|≤2 proved above gives a total factor ≤64. Thus if each sample of U_ν−U₀ has certified absolute bound d₀, then d=64d₀+10^−29 covers the actual entire continuous cap. The verifier computes this bound, the derivative bound, and the outward energy bracket (3), exclusively with certified intervals. It does not use dense mesh optimization or assume tiny collocation residual is itself a bound.

**Interval implementation.** The finite checker uses GNU IEEE-754 binary128 round-to-nearest with 113-bit significand and no reassociation or contraction. Every interval arithmetic endpoint is enlarged by |x|·2^−110+2^−1000, safely above one rounding error; decimal data are built by interval integer Horner and interval division. The square-root seed is adjusted until the enclosing squared inequalities are certified, so the library root need not itself promise a directed result. The stable point Chebyshev evaluation is the only exception to operation-by-operation interval arithmetic. At clipped |y|≤1, the local forcing error in T_j=2yT_{j−1}−T_{j−2}, with unit roundoff 2^−113, is <8·2^−113; the recurrence propagator U_k satisfies |U_k(y)|≤k+1. Thus |T̃_j−T_j|≤4·2^−113 j², bootstrapping values close to 1 in the bound. Multiplied by Σj²|c_j|<18 its contribution is <7·10^−33. Sum of coefficient-midpoint enclosures checked <6·10^−31; 106 additions of magnitude ≤6.1 add <7·10^−32 and product roundoff below 10^−32. The roundoff allowance 10^−30 is conservative, with an additional 36 times the distance from the evaluated coordinate to the input enclosure (and 10^−32 coordinate conversion cushion). All exact rational claimed bounds are compared as rational-containing intervals.

### Reproducibility

In the adjacent replay directory finch-free-boundary-replay/ are [fbcheck.cpp](../replay/178/finch-free-boundary-replay/fbcheck.cpp), [fbconstants.py](../replay/178/finch-free-boundary-replay/fbconstants.py), [fbconstants.dat](../replay/178/finch-free-boundary-replay/fbconstants.dat), [fb-old.dat](../replay/178/finch-free-boundary-replay/fb-old.dat), [fb3.dat](../replay/178/finch-free-boundary-replay/fb3.dat), [fb5.dat](../replay/178/finch-free-boundary-replay/fb5.dat), [fb-claim.dat](../replay/178/finch-free-boundary-replay/fb-claim.dat), and optional fbgen.cpp. Copy as named to one working directory. The earlier item 7 certificate independently verifies the strict outer/forcing inputs (ellipse-edge-constants.h, ellipse-edge-constants-check.py, and ellipse-edge-certificate.cpp; see its note for build/replay). Then run:

    python fbconstants.py < fbconstants.dat
    g++ -O3 -std=gnu++17 -frounding-math -ffp-contract=off fbcheck.cpp -o fbcheck -lquadmath
    ./fbcheck 3
    ./fbcheck 5

Do not use -DNDEBUG or -ffast-math. The optional generator is built with the same command replacing fbcheck.cpp/fbcheck by fbgen.cpp/fbgen, then ./fbgen 3 106 and ./fbgen 5 106 generate candidate files. It is *not* needed for verification. The exact constants file can optionally be generated by python fbconstants.py generate; only the rational replay is relied on. The energy brackets being tested are
- E_{3,1}: (3.0677272134067106795894020, 3.0677272134067106795894022);
- E_{5,1}: (5.0394159580587909200550796, 5.0394159580587909200550798).
Each has 24 common fractional decimal digits. Final replay outputs are recorded below.

## 4. Successful final replay

The exact Fraction root/weight verifier printed “exact quadrature and interpolation constants pass” and exited 0. Both complete binary128 scans printed “PASS” and exited 0 against the exact rational claim endpoints above. Thus the displayed energy brackets are proved, not provisional. Rounded diagnostic cap-deviation bounds were 1.436005·10^−26 for E₃,₁ and 1.550683·10^−26 for E₅,₁; both endpoint derivative absolute enclosures were below 1.02·10^−28. Rounded diagnostic energy enclosure endpoints were:

    a=3 lower 3.067727213406710679589402077894513939690
    a=3 upper 3.067727213406710679589402135547935181956
    a=5 lower 5.039415958058790920055079679954776241618
    a=5 upper 5.039415958058790920055079742204168525249

Only the coarser exact rational endpoints in [fb-claim.dat](../replay/178/finch-free-boundary-replay/fb-claim.dat) are asserted as exact values of the bounds; diagnostics are rounded for display. The support trial endpoints are not certified to their displayed digits. This is a new rigorous numerical method and theorem for the stated two-arc class, separate from item 7's edge-jump proof.
