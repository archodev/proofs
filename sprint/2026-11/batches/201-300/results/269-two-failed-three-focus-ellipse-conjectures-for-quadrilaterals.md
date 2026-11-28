# Two failed three-focus ellipse conjectures for quadrilaterals

**Source:** [Original problem](https://mathoverflow.net/questions/408288/on-possible-generalizations-of-the-steiner-ellipse-convex-regions-containing-a).

**Result: both proposed 3-ellipse descriptions are false, with full proofs.** This does not identify the optimizing body for an arbitrary quadrilateral. [Nandakumar's MathOverflow 408288](https://mathoverflow.net/questions/408288/on-possible-generalizations-of-the-steiner-ellipse-convex-regions-containing-a) asks (1) for the largest-area convex body C containing a given convex quadrilateral Q, subject to Q being a maximum-area quadrilateral contained in C, and (2) the smallest-area convex body C contained in Q, subject to Q being a minimum-area quadrilateral containing C. The post asks whether the optimizers are 3-ellipses. In accordance with its linked [definition question](https://mathoverflow.net/questions/403370/smallest-3-ellipses-that-contain-triangles) and [Nie–Parrilo–Sturmfels](https://arxiv.org/abs/math/0702005), a filled 3-ellipse is a sublevel set of an unweighted sum of three Euclidean distances to foci. The proofs even allow coincident foci, and do not assume the foci are located in the body. The linked question distinguishes weighted Cartesian ovals; no weighted analogue is asserted.

## 1. Maximum-area outer body: a nonsquare rectangle disproves the guess

[Sas, 1939](https://www.numdam.org/item/CM_1939__6__468_0/), proved that the maximum inscribed quadrilateral area of any planar convex body is at least 2/π times its area, with equality only for ellipses (also stated explicitly in [Fodor–Grundbacher, 2026](https://publicatio.bibl.u-szeged.hu/39648/1/1-s2.0-S0012365X26001111.pdf), §1). For a nonsquare rectangle Q, its usual aligned circumellipse, with semiaxes √2 times the corresponding rectangle half-sides, attains the bound: the inverse axis scaling sends Q to an inscribed square and the ellipse to a disk, whose maximum quadrilaterals are squares. This follows also from the diagonal area formula, both diagonals being at most the diameter. Thus C has optimal area (π/2)|Q| and any optimizer must be an ellipse. A maximum quadrilateral in an ellipse is an affine image of a square, and when its four vertices are given, the ellipse is uniquely the affine image of the square's circumdisk (the ellipse center is the common center of the quadrilateral's diagonals, and the affine map determined by the two conjugate radii fixes its quadratic form). For a nonsquare rectangle it is noncircular. This step is a classical consequence, not a claim to a new extremal-area theorem.

No noncircular ordinary ellipse can be a filled unweighted 3-ellipse. Let q_i(x,y)=(x−a_i)^2+(y−b_i)^2 for the three foci, and let t be the level. The 3-ellipse boundary lies in the zero set of
```
P(x,y) = ∏_{σ∈{−1,1}³} (t − Σ_i σ_i √q_i(x,y)).
```
Independent sign changes in the square roots permute the factors, so the product is polynomial in q_1,q_2,q_3 and hence in x,y. Its top homogeneous part is a nonzero constant times (x²+y²)^4: each √q_i has the same leading radical √(x²+y²), and none of the three-sign sums is zero. One can see this formally by replacing (x,y) by (Rx,Ry), treating real (x,y)≠0 and taking R→∞; the resulting degree-eight leading identity holds polynomially. The irreducible defining quadratic of an ordinary ellipse would divide any polynomial vanishing on its entire real curve, either by Bézout or by the real ellipse's rational parametrization and irreducibility. Its leading quadratic must then divide (x²+y²)^4; as x²+y² is irreducible over R, this forces the ellipse to be a circle. This works even when the foci coincide. It gives, for example, Q=[−2,2]×[−1,1] as a strict ordinary-ellipse but not 3-ellipse counterexample.

## 2. Minimum-area inner body: every sufficiently thin rectangle disproves the guess

Take Q_ε=[−1,1]×[−ε,ε]. A known necessary condition for a proper minimum-area circumscribing quadrilateral is that all four side midpoints lie in C: [Fodor–Grundbacher, Proposition 2.1](https://publicatio.bibl.u-szeged.hu/39648/1/1-s2.0-S0012365X26001111.pdf), citing Fejes Tóth. We prove:

**Thin 3-ellipse lemma.** Suppose ε tends to zero and C_ε is a filled unweighted 3-ellipse lying in Q_ε and containing all four side midpoints. Then its image under (x,y)↦(x,y/ε) has area tending to π. The same conclusion holds along every subsequence for which these bodies exist.

### Proof of the lemma

Let F(p)=Σ_i |p−f_i|, write f_i=R_i u_i where |u_i|=1 and u_i=(a_i,b_i), and denote the common level minus F(0) by D. Dependence on ε is implicit. The four midpoint values agree with the level because the midpoints are on the boundary of the rectangle containing C_ε. In particular
```
F(±1,0)−F(0)=F(0,±ε)−F(0)=D,
and 0≤D≤3ε.
```
The bound uses convexity and the sum-of-three Lipschitz constants. Every summand's horizontal symmetric second difference at ±1 is nonnegative, and equality for a single focus occurs precisely when that focus lies on the x-axis outside the open interval (−1,1), by equality in the triangle inequality. Each such symmetric difference is ≤2D→0; if a bounded subsequence of a focus has a limit, the limit must be of this zero type. Consequently liminf min_i R_i≥1. For small ε, all R_i≥3/4 and all terms are smooth near the origin and the vertical midpoint pair.

Put H=Σ_i 1/R_i. On the vertical segment between the midpoints each summand's vertical second derivative is at most 2/R_i for small ε, by the exact Hessian of a distance; integration of the symmetric second difference gives D≤ε²H. On the horizontal segment |x|≤1/2, the second derivative of the i-th distance term is
```
(R_i b_i)^2 / |(x,0)−f_i|³ ≥ (1/8) b_i²/R_i.
```
The sum's horizontal symmetric second difference at ±1/2 is ≤2D by convexity and the values at ±1. Integrating again yields Σ_i b_i²/R_i=O(ε²H). If g=∇F(0), the support-line inequalities for the two pairs of equal-value points give |g_x|≤D and |g_y|≤D/ε. In particular g=−Σ_i u_i→0. After passing to subsequences each u_i tends to a unit vector, and their sum is zero, so the three limiting directions make pairwise angles 120°.

After passing further to limits of the weights 1/(R_i H), any weight with positive limit must have b_i→0. Exactly one can have b_i→0, since the limiting directions are 120° apart and the only two horizontal directions are identical or opposite. At least one limiting weight is positive, so exactly one weight tends to 1. Label it i=1, and reflect the x coordinate if necessary so u_1→(1,0). Put R=R_1. The bound for Σ_i b_i²/R_i now gives b_1=O(ε), and, since |b_2| and |b_3| are bounded below away from zero, 1/R_j=O(ε²/R) for j=2,3. Along another subsequence 1/R→d∈[0,1], b_1/ε→β, and the bounded normalized affine coefficients R g_x/ε² and R g_y/ε tend to α and γ. Write
```
q = lim Σ_{j=2,3} (R b_j²)/(ε² R_j) ≥0
```
along a subsequence, which exists by the same bounds.

To pass to the limit use the exact identity, where p=(x,ε y):
```
|f_i−p|−R_i+u_i·p
 = (a_i p_y−b_i p_x)^2 / (|f_i−p|+R_i−u_i·p).
```
For i=1 divide the denominator by R, which tends to 2(1−d x), uniformly with its first (x,y)-derivatives on compact sets on which 1−dx>0. In detail p/R converges with first derivatives to (dx,0), u_1→(1,0), and the argument inside the norm stays away from zero on such a compact set. The scaled numerator is (a_1 y−(b_1/ε)x)^2. For i=2,3 divide by R_i; the result tends to 2 with first derivatives because R_i→∞, while the numerator tends to b_i² x² with first-derivative error O(ε) for bounded (x,y). Their residual coefficients R/(ε²R_i) are bounded. Thus the potentials G_ε(x,y)=(R/ε²)(F(x,ε y)−F(0)) have the following limit, uniformly with first derivatives on compact sets with 1−d x>0:
```
G(x,y) = α x + γ y + (y−β x)^2/(2(1−d x)) + (q/2)x².
```
This domain includes all |x|<1, the endpoint x=−1, and x=1 if d<1.

At the top and bottom midpoints (0,±1) in the scaled coordinates, G_ε has equal values, and its horizontal derivative vanishes. The latter follows from containment in Q_ε: a nonzero derivative tangential to the horizontal side would produce a nearby point of that side with F strictly below the level, and by continuity would produce a point above or below the rectangle in the sublevel set. Taking limits gives γ=0, limiting level 1/2, and
```
α−β+d/2=0,     α+β+d/2=0.
```
Thus β=0 and α=−d/2. At (−1,0) the midpoint value then yields q=1−d. If d<1 the midpoint value at (1,0) is also in the valid limit domain and forces d=0 and q=1. Otherwise d=1 and q=0. For d=0, the limiting inequality G≤1/2 is x²+y²≤1. For d=1 it is −x/2+y²/(2(1−x))≤1/2, also equivalent to x²+y²≤1 for |x|<1. Therefore the scaled sublevel indicators converge almost everywhere on [−1,1]² to the disk indicator along this extracted subsequence. They vanish outside the square. Dominated convergence gives area π in the limit. Every initial sequence admits such a subsequence, even if the x reflection depends on the sequence (area and final disk are unchanged), proving the lemma.

### Exact competitor and consequence

In the normalized square, take the hexagon H_0={|x|≤1, |y|≤1, |x−y|≤1}. Its area is 3 (two corner unit right triangles are removed). It is centrally symmetric, so a minimum-area circumscribed quadrangle is a centered parallelogram: see [Fodor–Grundbacher, §1](https://publicatio.bibl.u-szeged.hu/39648/1/1-s2.0-S0012365X26001111.pdf), which gives this classical fact in its discussion of Petty's theorem. One may independently verify the required parallelogram minimum: the polar of H_0 is conv{±(1,0), ±(0,1), ±(1,−1)}, where absolute determinants of any two vertices are ≤1. By bilinearity, absolute determinants of any two points of the polar are also ≤1. Any centered parallelogram containing H_0 is specified as {|u·x|≤1, |v·x|≤1} with u,v in that polar, and has area 4/|det(u,v)|≥4. In particular the given square is minimum. On scaling back by (x,y)↦(x,ε y), the exact feasible competitor has area 3ε, and the slightest intended change between “at most four vertices” and “proper quadrilateral” does not affect the feasibility.

If the 3-ellipse guess were true for arbitrarily small positive ε, choose such optimizers and scale them to the unit square. Their areas are at most 3 by the competitor, while the lemma gives area tending to π>3, a contradiction. Thus for every sufficiently thin positive ε, no 3-ellipse is an optimizer. This is an exact existence range by a limiting argument; no explicit numerical endpoint ε_0 is asserted. Existence of a minimizing convex body in this fixed-Q class follows from Blaschke compactness: all feasible bodies contain the fixed diamond of midpoints, hence remain nondegenerate. If a Hausdorff limit had a smaller-area circumscribed quadrilateral, slightly enlarging that quadrilateral about an interior point would still have area smaller than Q and would contain all nearby bodies, a contradiction. Ordinary area is continuous.

## Priority and precise scope

The original MO408288 currently has no answers. Exact-title and targeted searches located Sas's classical theorem and the prior k-ellipse elimination product; the application to the note's literal guess is explained above. The centrally symmetric inner subclass and its affine regular hexagon attainment are classical (Petty et al.); this does not imply the same optimizer among all not-necessarily-symmetric bodies for a fixed parallelogram host. The thin 3-ellipse midpoint rigidity argument distinguishes the full class of 3-ellipses from arbitrary analytic or asymmetric bodies, which were not excluded generally. No exact prior for this thin-rectangle exclusion was located. It answers both shape guesses negatively without a general characterization of the true optimizers for arbitrary nonparallelogram hosts or the related open global quadrangle ratio.
