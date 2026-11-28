# Signed distance equilibrium on the hollow square

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 8: signed attainment plus exact absolutely convergent integral series; perimeter existence for simple polygons included, no claim of elementary closed form.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/154/embedded-01.py)

---

# Exact and attained signed equilibrium on the hollow unit square

## Scope and status
Answers both unit-square parts of item 8 in Finch, “When Positivity Matters: Maximal Distance Integrals on Curves and Surfaces,” arXiv:2611.31045v1 §7: the signed mass-one supremum on the boundary of the unit square is attained, and the exact value is the explicit, absolutely convergent integral series below with a geometric truncation bound. No claim that this value reduces to elementary constants. Also proves attainment for every simple polygon boundary, addressing the shared polygonal part of item 9. Uses finite signed Borel measures over the boundary, not the positive-only or filled-square problem. Targeted exact-title and classical distance-integral searches found general width bounds/positivity distinctions but no previous exact boundary-square attainment or series. Primary statement: https://arxiv.org/html/2611.31045v1#S7.

## Reduction using D4
Write the square as [0,1]². Seek a measure with a common atom a at each vertex and density ρ(t)=ρ(1−t) on each open edge, using arclength t. Let u be the restriction of ρ to (0,1/2). Normalization gives a=1/4−2∫u. Define
* f(z)=(1+z²)^(−3/2), g(x)=f(x)+f(1−x);
* K(x,y)=y²/(x²+y²)^(3/2);
* A(x,y)=K(x,y)+K(x,1−y)+K(1−x,y)+K(1−x,1−y)+f(x−y)+f(x−1+y)−2g(x), for 0<x,y<1/2.
Use A for its integral operator on L¹(0,1/2).

Along a side, the same-side contribution to the distributional second derivative of the potential is 2ρ, because d²|x−y|/dx²=2δ_y. Adjacent sides contribute K(x,y), K(1−x,y), the opposite side contributes f(x−y), and the two off-side vertices contribute ag(x); the two endpoints of the evaluation side contribute affine terms only. Reflect the integration coordinate to use u, and eliminate a from normalization. The second-derivative-zero condition is exactly
    (2I+A)u=−g/4.
The resulting potential is continuous on the closed square boundary because the candidate measure is finite. Once the second derivative is zero the potential is affine on each open side, and D4 implies that its two endpoint values coincide. Thus the potential is constant on the whole boundary. For a finite signed difference σ of total mass zero, the energy change from this candidate is then just I(σ)≤0, strictly negative unless σ=0 by Finch Lemma A.2 (strict conditional negative definiteness of Euclidean distance). So the candidate is the unique signed extremizer, among *all* signed measures, not just invariant ones. No assumption of prior attainment enters the construction.

## Exact value with an explicit truncation bound
The norm certificate below proves ||A||_{L¹→L¹}<7/4. Therefore
    u=−(1/8) Σ_{k≥0} (−A/2)^k g
converges absolutely in L¹, gives a finite signed density, and solves the equation. At the corner (0,0) the potential is
    a(2+√2)+2∫₀¹ [t+√(1+t²)]ρ(t)dt.
Put h(x)=1+√2−√(1+x²)−√(1+(1−x)²). Reflect t and insert a to obtain the exact value
    M(∂[0,1]²) = (2+√2)/4 + (1/4) Σ_{k=0}^∞ ∫₀^{1/2} h(x) [ (−A/2)^k g ](x) dx.
Every term is an explicitly specified finite integral of elementary radicals; absolute convergence is from the operator bound. The tail beyond term k=N is at most
    ((1+√2−√5)/(4√2)) · (7/8)^(N+1) / (1−7/8),
using 0≤h≤1+√2−√5 by convexity/symmetry and ∫₀^{1/2} g=1/√2. This is a convergent exact representation rather than an implicit or numerical linear system.

## Rational norm certificate
Split A=C+R with C(x,y)=K(x,y). Its column integrals are (1/2)/√((1/2)²+y²)≤1, so ||C||₁≤1. All three remaining K terms, and both f terms minus 2g, are smooth on the closed half-square. For K(z,v) at radius √(z²+v²)≥1/2, differentiation gives |∂z K|≤12 and |∂v K|≤8. For f and 0≤|z|≤1, |f′|≤3. Hence |∂x R|≤54 and |∂y R|≤30, by applying these bounds termwise. The following exact rational algorithm bounds all midpoint-grid column integrals of |R| by 0.57. Using a 64×64 midpoint grid on [0,1/2]², every coordinate is within 1/(4*64) of its midpoint. The error in each column integral (including interpolation between sampled y columns) is at most (54+30)/(8*64). Thus ||R||₁<0.734063<3/4. The integer square-root denominator enclosure in the program bounds every evaluated radical. Printed floats are informational; assertions depend only on exact rationals.

```python
from fractions import Fraction as F
from math import isqrt
m = 64
B = 4*m
Q = 10**9
def enclose(z,v):
    r = z*z+v*v
    s = isqrt(r*Q*Q)
    P = B*v*v*Q
    return F(P,r*(s+1)), F(P,r*s)
max_midpoint = F(0)
for j in range(m):
    y=2*j+1
    tot=F(0)
    for i in range(m):
        x=2*i+1
        pos=[enclose(z,v) for z,v in [
            (x,B-y),(B-x,y),(B-x,B-y),(x-y,B),(x-B+y,B)]]
        neg=[enclose(x,B),enclose(B-x,B)]
        lo=sum(q[0] for q in pos)-2*sum(q[1] for q in neg)
        hi=sum(q[1] for q in pos)-2*sum(q[0] for q in neg)
        tot+=max(abs(lo),abs(hi))/(2*m)
    max_midpoint=max(max_midpoint,tot)
assert max_midpoint < F(57,100)
# Radius in either coordinate is 1/(4m). Integral domain has width 1/2.
norm_R=F(57,100)+F(54+30,8*m)
assert norm_R < F(3,4)
print("upper midpoint ",float(max_midpoint))
print("uniform bound on remainder l1 norm ",float(norm_R))
print("uniform bound on full operator l1 norm ",float(1+norm_R))
```

## Attainment for general simple polygons (independent proof)
Let a simple polygon have sides I_i of strictly positive length and distinct vertices p_j, with near-vertex non-overlapping side interiors. Straight-through angle π is permitted, but the angle between its two emanating rays must not be zero (ordinary simple polygons already have this). Unknowns are an L¹ density ρ_i per open side and one signed mass a_j per vertex. Write the equations consisting of zero distributional second derivative of the potential on each side, n−1 equal vertex-potential conditions, and total mass one. Once they hold, the potential is continuous, affine on each side, and equal at every vertex, so is globally constant.

The second derivative of the same-side interaction is 2ρ_i, with no contribution from its own endpoints. For sides meeting at angle θ∈(0,π], let x,y≥0 measure distance along the two rays from their common vertex. The cross-second-derivative kernel is
    K_θ(x,y)= y² sin²θ / (x²+y²−2xy cosθ)^(3/2).
For 0<θ<π, its integral in x from 0 to ∞ is 1+cosθ<2, by integrating the derivative of (x−y cosθ)/√(x²+y²−2xy cosθ). At θ=π it is identically zero. Cut off this kernel in a small rectangle of x,y adjacent to each corner, using side lengths short enough that the two endpoint neighborhoods of a side do not intersect. All remaining side-side kernels are bounded smooth away from shared vertices; even using sharp cutoffs they are compact on the finite direct sum of side L¹ spaces (continuous kernels on the remaining rectangles, or use smooth cutoffs and uniform kernel approximation). For the singular part C, every input y belongs to at most one corner neighborhood and maps to only the one other adjacent side there. Its column-sum norm in the direct-sum L¹ norm is therefore at most max_j(1+cosθ_j)<2. Nonadjacent interactions are smooth and compact. Contributions from remote vertex masses, augmented corner equations, and mass normalization are finite rank.

This augmented linear operator on (⊕ L¹(I_i))⊕R^n is a compact perturbation of diag(2I+C,I_n), which is invertible by the stated L¹ norm bound. The augmented operator consequently has Fredholm index zero. Its kernel gives a signed finite measure of mass zero and constant potential, so its energy is zero and the measure is zero by strict conditional negative definiteness. Densities and atoms on these disjoint components are unique representations, so the augmented kernel is trivial. The Fredholm alternative makes the augmented operator invertible; in particular the normalized right-hand side has a solution. It yields a unique signed extremizer for every simple polygon perimeter. No claim is made here about disconnected unions with a vertex where three or more sides meet: the single-column bound then needs a separate argument.

The elementary finite formulas for the square are stronger than a generic Fredholm existence proof and require no external special-function data.

## Fully analytic norm bound (no grid needed)
The following replaces the rational grid if a slightly weaker contraction rate is fine, proving ||A||₁<9/5. Let F(t)=t/√(1+t²), whose derivative is f. In the decomposition A=C+R, for fixed y∈(0,1/2) set v=1−y. Split the remainder R into:
1. K(x,v)−K(x,1)+K(1−x,v)−K(1−x,1);
2. K(1−x,y);
3. f(x−y)−f(x)+f(1−x−y)−f(1−x).
The first half-interval L¹ norm is at most ∫₀¹ |K(z,v)−K(z,1)| dz by reflecting. For each s∈[1/2,1], substitution t=z/s gives
    ∫₀¹ |∂_s K(z,s)| dz
      = (1/s) ∫₀^{1/s} |2t²−1|/(1+t²)^(5/2) dt
      = 4/(3√3 s)−s/(1+s²)^(3/2).
Indeed the signed integrand is minus the derivative of t/(1+t²)^(3/2), with a single sign switch at t=1/√2. Integrating this nonnegative expression over s∈[v,1] and bounding by [1/2,1] gives 4 ln 2/(3√3)−(2/√5−1/√2). The second term has norm 1/√(1+y²)−(1/2)/√(1/4+y²), monotonically increasing on 0≤y≤1/2 (differentiate), and hence at most 2/√5−1/√2. The third term's norm is at most ∫₀¹ |f(z−y)−f(z)| dz=F(1−y)−F(1)+4F(y/2)−F(y), because the difference changes sign at y/2. Its derivative is 2f(y/2)−f(y)−f(1−y)≥0, so it is bounded by 4/√17−1/√2. Adding the three bounds yields
    ||R||₁ ≤ 4 ln 2/(3√3)+4/√17−1/√2 < 4/5 .
For example use ln 2<347/500, √3>433/250, √17>103/25, and 1/√2>707/1000. The elementary log bound follows from the first three terms of 2 Σ_{j≥0} 3^(−2j−1)/(2j+1), bounding the remainder by the geometric series with fixed denominator 7. This yields ||A||₁<9/5 and the exact series with 9/10 instead of 7/8 in its tail bound.

## Certified numerical value
The companion note hollow-square-signed-equilibrium-certificate.md stores a replayable rational witness and verifier giving 0.868482737809 ≤ M ≤ 0.868483361266. Signed D4 atomic grid candidates have exactly certified node potential deviations; between nodes, curvature controls deviation. Pairing the candidate potential against the true signed equilibrium uses its total variation ≤1+8√2<13, proved directly from the 7/4 contraction, for the upper bound. The lower bound is the candidate's own energy. An independent non-certified high-accuracy graded Gauss computation agrees at approximately 0.8684827399434364, with ≈0.3604106271 atom at each corner; only the interval above is certified.

## Effective evaluation for a general simple polygon
The general Fredholm proof also supplies a terminating algorithm that computes M to any prescribed precision when vertex coordinates are computable and the stated genuine polygon hypotheses hold. View the augmented system as T=L+R with L=(2I+C)⊕I and R compact. Use simple smooth endpoint cutoffs with rational transition distances chosen smaller than half of every side length. L⁻¹ is a geometric Neumann series with an effectively known ratio below one; its corner kernels are computable bounded operators on L¹. To see computability concretely, approximate an L¹ input by rational step functions supported away from all endpoints (a dense family), use the proven L¹ norm bound on shifted input error, and approximate each resulting smooth kernel integral by ordinary controlled quadrature. The finite rank atom-columns and potential equations are bounded computable functionals.

Approximate R in operator norm by explicitly finite-rank U_m V_m with certifiably vanishing errors ε_m, e.g. uniform interpolation of each smooth compact remainder kernel on its rectangles. For increasing m, approximate E_m=I+V_m L⁻¹ U_m (an ordinary finite matrix) through Neumann and quadrature enclosures, and use interval elimination when possible to certify an inverse norm bound. Whenever E_m is invertible, the Woodbury formula gives (L+U_mV_m)⁻¹=L⁻¹−L⁻¹U_m E_m⁻¹ V_mL⁻¹. Bound this inverse norm by ||L⁻¹||·||I−L⁻¹U_m E_m⁻¹ V_m||. The latter factor is at most 1 plus the norm of its finite-rank correction, which admits arbitrarily close norm enclosures: the columns L⁻¹U_m are computable L¹ functions and the V_m can be chosen as integrals over disjoint y-cells plus the finite atom coordinates, absorbing fixed continuous moment functionals into the same uniform interpolation. The norm of the resulting step-input finite-rank operator on the direct-sum L¹ and finite ℓ¹ spaces is the largest norm of a column, with column normalization for averages. Its true norm stays bounded because I+L⁻¹U_mV_m converges in norm to an invertible operator, so its inverse and that correction stay bounded. The perturbation check ε_m||(L+U_mV_m)⁻¹||<1 eventually succeeds because T is invertible and the approximants converge in norm. This then certifies the solution through residual estimates, and integrating its potential at any vertex gives M. This construction gives a general constructive interpretation of “compute M” in item 9; the exact geometric series for the square is simpler.
