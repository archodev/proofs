# Exact global aspect-ratio threshold for signed ellipse equality

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Numbered C7.1: equality M⁺=M iff b/a≥κ*≈0.384598, with no reentry below threshold.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [ellipse-nonreentry-check.cpp](../replay/174/ellipse-nonreentry-check.cpp)
- [nonreentry-data.txt](../replay/174/nonreentry-data.txt)

---

# Full Finch Conjecture 7.1: no reentry below the ellipse threshold

**Result (2026-11-28).** In the exact conventions of [Finch arXiv:2611.31045v1, Conjecture 7.1](https://arxiv.org/html/2611.31045v1#S7), for the boundary ellipse \(E_{a,b}\) with aspect \(\kappa=b/a\in(0,1]\), there is a unique threshold \(\kappa_*\in(55553/144447,27777/72223)\), approximately .384598, with
\[
 M^+(E_{a,b})=M(E_{a,b})\quad\Longleftrightarrow\quad \kappa\ge\kappa_*.
\]
The round-side/first-zero proof and its exact series specification are in the independently audited companion [ellipse-aspect-ratio-threshold.md](../results/163-first-zero-of-signed-ellipse-equilibrium-as-the-ellipse-flattens.md)`: it proves equality for all \(\kappa\ge\kappa_*\), and strict inequality for \(1/3\le\kappa<\kappa_*\). **This note closes the entire missing interval by proving strict inequality for every \(0<\kappa\le1/3\)** via finite signed dual witnesses verified uniformly in both aspect and source point. No appeal to sampled sign changes or asymptotic extrapolation. This is the full original C7.1; it is not a repeat of the already answered first-zero location question.

**Source/priority.** Finch §7 separately asks the first-zero location and conjectures global no reentry below the first threshold. §§5.3–5.6 have selected numerical ellipses only. Exact title/conjecture, asymptotic signature and author searches found no independent full proof; the [arXiv history](https://arxiv.org/abs/2611.31045) showed only v1. Existing near-roundness results, exact isolated aspect cases and the companion thin-ellipse asymptotic are not used as substitutes for continuum coverage. This is not a novelty guarantee.

## 1. Dual witness criterion

Normalize \(a=1\) as scaling only multiplies energies. For \(0\le t\le\sqrt2/\kappa\) write
\[
 X_\kappa(t)=\left(1-\frac{\kappa^2 t^2}{2},\
       \kappa^2 V_t\right),\qquad
 V_t=t\sqrt{1-\frac{\kappa^2t^2}{4}}.
\]
This parametrizes exactly the first quadrant of \(E_{1,\kappa}\). Let \(\sigma_t\) be the mean of the four reflections of that point in the two axes (with duplicates averaged in the obvious way). In particular \(\sigma_0\) is the two-major-tip probability. For a point in the same quadrant, define the normalized distance difference
\[
 q_\kappa(t,s)=\frac{2}{\kappa^2}
            \int |X_\kappa(s)-x|\,d(\sigma_t-\sigma_0)(x).
\]
After reflection the same values characterize the whole ellipse. A witnessing coefficient vector \(c_i\in\mathbb Q\) at parameter-dependent targets \(t_i\) is one for which
\[
 f_\kappa(s)=\sum_i c_i q_\kappa(t_i,s)>0
                   \qquad (0\le s\le\sqrt2/\kappa).
\]
Indeed \(\eta_\kappa=\sum_i c_i(\sigma_{t_i}-\sigma_0)\) is a finite signed mass-zero measure; for every probability \(\mu\) its cross energy \(I(\mu,\eta_\kappa)>0\). The positive maximum is attained by a probability \(\mu_+\) on the compact ellipse. For sufficiently small \(\epsilon>0\), the signed mass-one measure \(\mu_++\epsilon\eta_\kappa\) has strictly larger energy by the bilinear expansion \(2\epsilon I(\mu_+,\eta_\kappa)+\epsilon^2 I(\eta_\kappa)\). Thus the criterion proves \(M^+<M\) directly, even without separately proving a signed optimizer exists.

## 2. Stable algebraic witness evaluations

Use the abbreviations \(p_t=\kappa t,\ p_s=\kappa s,\ w=\kappa^2\),
\[
 B=2-(p_t^2+p_s^2)/2,\qquad B_0=2-p_s^2/2,\qquad
 G(B,x)=\frac{w x^2}{\sqrt{B^2+w^2x^2}+B}.
\]
In every witness domain below \(B>0\) and \(B_0\ge1\). Define the scaled same-tip chord distances
\[
 \begin{aligned}
 D_1&=|t-s|\sqrt{\frac{(t+s)^2}{4}
                  +\left(\frac{(t+s)B}{2(V_t+V_s)}\right)^2},\\
 D_2&=(t+s)\sqrt{\frac{(t-s)^2}{4}
                  +\left(\frac{V_t+V_s}{t+s}\right)^2},\\
 D_0&=s\sqrt{\frac{s^2}{4}+1-\frac{p_s^2}{4}} .
 \end{aligned}
\]
Here \(D_1\) is the same-sign vertical distance over \(\kappa^2\): factor \(|t-s|\) and use
\(
(V_t-V_s)/(t-s)=(t+s)B/[2(V_t+V_s)]
\)
by the difference of their squares, continuously extended at \(t=s\). The second distance uses opposite vertical signs on the same horizontal side. The opposite-tip distances over \(\kappa^2\) have horizontal term \(B/\kappa^2\) plus gains \(G(B,V_t\pm V_s)\), obtained by rationalizing the difference from horizontal distance. Subtracting the opposite-tip reference contribution cancels the large horizontal terms, leaving exactly
\[
 q_\kappa(t,s)
   =\tfrac12(D_1+D_2-t^2)-D_0
       +\tfrac12\left[G(B,V_t+V_s)+G(B,V_t-V_s)\right]-G(B_0,V_s).
\]
This has a nonsingular continuation to \(\kappa=0\) on bounded \(t,s\), and its only potentially nonsmooth term in the verified domain is the explicit \(|t-s|\). The formulas are exact, not approximations.

## 3. Rational witnesses covering the complete rectangle family

The fixed data [nonreentry-data.txt](../replay/174/nonreentry-data.txt) contains 53 adjoining aspect slabs. The first is \([0,3/40]\), then intervals of width \(1/200\) starting at \(3/40\), except for the last which ends exactly at \(1/3\). The header gives the number of slabs. For each slab the next line is four integers: lower/upper aspect labels (integer over 100000, except final label 33334 means exactly \(1/3\)), a thin flag (1 only for the first), and the number of terms. Then each term is two signed integers \((a_i,b_i)\): its coefficient is \(b_i/10^{10}\); if \(a_i>0\) its target parameter is \(t_i=a_i/1000\), otherwise \(t_i=(-a_i)/(1000\kappa)\). In the first slab all targets are fixed and at most 16. Else the fixed targets are at most 4 and varying targets obey \(p_t\le1.4<\sqrt2\), so all actual targets exist and every exact \(B>0\).

For the thinner slab, the verification rectangle is \([0,.075]\times[0,16]\) in aspect \(\kappa\) and scaled source \(s\). For all other slabs use source coordinate \(z\in[0,1]\) and \(s=\sqrt2 z/\kappa\), so the full source range is certified. In code \(p_s=\sqrt2 z\) is evaluated directly rather than calculating \(\kappa s\) with spurious interval dependency.

**Analytic tail for the first slab.** If \(16\le s\le\sqrt2/\kappa\) and \(t\le16\), then \(s\ge t\), so the total horizontal gain compared to reference in the two-tip chord calculation is \(-t^2\). The change after that consists of the two nonnegative averaged vertical gains for target distances minus the two reference gains. The same-tip target gain is at most \(s+t\le48\) if \(s\le32\), and otherwise at most \((s+t)^2/(s^2-t^2)\le3\). These follow using \(\sqrt{A^2+x^2}-A\le\min(|x|,x^2/(2A))\) where \(A>0\), and the first bound also holds at \(A=0\). The opposite-tip target gain is less than 15, since \(\kappa s\le\sqrt2<10/7\), \(\kappa t\le1.2\) and \(B\ge1-(1.2)^2/2>.27\). Each reference gain is at most 1: for the same tip use horizontal \(s^2/2\), for the opposite tip \(B_0\ge1\) and \(\kappa^2s^2\le2\); in both cases \(V_s\le s\). Therefore throughout the omitted source tail
\[
                  -t^2-2\ \le\ q_\kappa(t,s)\ \le\ -t^2+63 .
\]
The checker combines the respective lower/upper endpoints according to the signs of exact \(c_i\) and verifies a strictly positive lower bound for the sum. This is uniform down to arbitrarily small positive aspect ratios.

## 4. The finite proof of all advertised inequalities

The companion [ellipse-nonreentry-check.cpp](../replay/174/ellipse-nonreentry-check.cpp) verifies the adjoining aspect cover, data bounds and thin analytic tail, and certifies the sign of the sum on every two-variable rectangle. Its interval arithmetic evaluates the displayed algebraic formulas. It also propagates intervals for first derivatives in \(\kappa\) and source coordinate (“interval automatic differentiation”, using the ordinary product, division and square-root rules). If \(|t-s|\) has uncertain sign in a rectangle, its derivative is bounded by the hull of the two signed derivative intervals. All expressions are continuous and locally Lipschitz, with only this explicitly displayed cusp; hence each coordinate restriction is absolutely continuous, and the a.e. derivative interval is valid for the integrated mean-value bound including cusp crossings.

For a box with machine-representable midpoint \((k_0,z_0)\), get an interval enclosure of \(f(k_0,z_0)\) and intervals containing \(\partial_k f,\partial_z f\) throughout the box. Use
\[
 f(k,z)\ge\inf f(k_0,z_0)
      -\sup|k-k_0|\sup|\partial_k f|
      -\sup|z-z_0|\sup|\partial_z f|.
\]
The first suprema are computed as outward bounds for the actual midpoint radii, not assumed to be exactly half-widths. The code may also accept a box directly if plain interval evaluation gives the required lower bound. Otherwise it splits the box in the coordinate with the larger current error contribution. Subboxes cover the entire parent by construction. All recursive leaves must pass the certified sign test; an unresolved box cannot be silently accepted. Thus success proves strict positivity everywhere in the continuum, not just at a mesh. Rigor of the proof uses nothing about how the dyadic subdivision was chosen.

For each elementary arithmetic operation the verifier widens the computed endpoint \(x\) by \(|x|2^{-62}+2^{-2000}\) to enclose the exact result. Under binary IEEE round-to-nearest with at least 64 significand bits, this dominates both the basic roundoff and the additional rounding of the outward arithmetic; the absolute term covers cancellation zero/tiny values. The code asserts a sufficiently wide exponent range and checks the rounding mode. Square-root endpoints use an approximate seed only, then are widened until the square of the lower endpoint is certified no greater than the input lower endpoint, and conversely for the upper endpoint; therefore no assumption on library square-root accuracy is required beyond a finite positive seed on the positive values encountered. The square function explicitly respects the zero crossing. Compile with FMA contraction and fast-math disabled. All table coefficients and the adjoining aspect endpoints are exact rationals enclosed by the same arithmetic.

Before the final strict positive continuum check, ordinary floating-point LPs suggested the rational table; their outputs are treated solely as candidate integers. Neither those LPs, numerical point-sampling, their termination status, nor any signed density approximation enters the verification.

**Replay.** Save [nonreentry-data.txt](../replay/174/nonreentry-data.txt) from the companion unchanged in the executable's directory under the filename `nonreentry-data.txt`. Run
`g++ -O3 -std=c++17 -frounding-math -ffp-contract=off ellipse-nonreentry-check.cpp -o ellipse-nonreentry-check && ./ellipse-nonreentry-check`.
Do not use `-DNDEBUG` or fast-math. The optional pair of positional arguments is a half-open interval of zero-based slab indices for parallel audit only; no arguments checks the full cover. All 53 slabs passed the first independent group replays, with 93,043 visited boxes and 46,548 certified leaves in total, and the smallest diagnostic lower endpoint was \(3.72851\cdot10^{-8}\). Diagnostics are rounded for display; the proof uses the exact strict interval inequalities. Corresponding near-critical certificates `ellipse-aspect-ratio-threshold-certificate.cpp` and `ellipse-threshold-middle-certificate.cpp` were already checked in the companion note. Thus these proofs together cover every positive aspect ratio.


## 5. Verified uniform margin and quantitative gap

The final saved checker asks for the stronger exact lower margin \(f_\kappa(s)>1/10000\), both on the rectangles and on the analytic thin tail, rather than merely strict positivity. All seven groups of final replays exited zero, covering all 53 slabs once; they visited 102,243 boxes with 51,148 certified leaves. The smallest rounded diagnostic lower endpoint was .000100002. The final checks use an outward enclosure of \(1/10000\), not the rounded diagnostic. The table has 1455 lines and 21613 bytes with the final newline.

Every verified coefficient vector satisfies \(\sum_i |c_i|<2\), and every \(t_i<19\): at most 16 on the first slab, at most 4 for fixed targets on the others, and at most \(1.4/.075<19\) for variable targets. Couple a reflected \(X_\kappa(t_i)\) to its corresponding reflected major tip in each \(\sigma_{t_i}-\sigma_0\). Its displacement is at most \(\kappa^2(t_i^2/2+t_i)<200\kappa^2\). By applying the Lipschitz bound for distance in the first variable to the two terms in the second variable, the absolute mixed energy of two such difference measures is at most \(400\kappa^2\). Thus \(|I(\eta_\kappa)|\le1600\kappa^2\). On the other hand \(2I(\mu,\eta_\kappa)=\kappa^2\int f_\kappa\,d\mu>\kappa^2/10000\) for every probability. Taking \(\epsilon=(1/10000)/3200\) in the energy expansion gives the explicit, conservative strengthening
\[
 M(E_{a,b})-M^+(E_{a,b})>
       \frac{a\kappa^2}{640000000000},
       \qquad 0<\kappa\le 1/3 .
\]
The common scale \(a\) is restored by homogeneity. This additional lower bound is not needed for the complete threshold proof.
