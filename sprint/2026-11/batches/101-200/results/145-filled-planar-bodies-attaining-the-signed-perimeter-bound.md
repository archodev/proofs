# Filled planar bodies attaining the signed perimeter bound

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 8: M(K)=P/4 iff K is an ellipse, plus a strict quantitative square bound. Credit the known ellipse direction; not the hollow-square value.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Finch §7(8): Perimeter equality for signed distance energy
**Full negative answer to universal equality, with classification:** A compact convex planar body K with nonempty interior satisfies M(K)=P(K)/4 if and only if K is a filled ellipse (including a disk, and arbitrary translation). For the filled unit square S,
```
M(S) ≤ 1 − 3(π−8/π)/(64√2) ≈ 0.98027 < 1 = P(S)/4.
```
The exact hollow-square value or its attainment, also asked in the same numbered item, is not claimed. The distinct boundary-ellipse positivity problem is not addressed here.

## Source and priority
[Finch, When Positivity Matters, arXiv:2611.31045v1, §7 item 8](https://arxiv.org/html/2611.31045v1#S7) asks whether all convex planar bodies have maximal signed energy equal to one fourth of perimeter. [Submission history](https://arxiv.org/abs/2611.31045) lists only v1, 23 November 2026. Its Proposition 3.4 / Appendix A.8 gives the upper bound and credits disk equality (and higher-dimensional ball equality) to [Hinrichs–Nickolas–Wolf, Math. Z. 268 (2011), 887–896](https://doi.org/10.1007/s00209-010-0700-y); the disk supremum need not be attained.

The all-ellipse equality direction likewise has exact prior: [Carando–Galicer–Pinasco, Energy Integrals and Metric Embedding Theory, Theorem 2.1 and Lemma 2.3](https://arxiv.org/abs/1312.0678), [published text](https://ri.conicet.gov.ar/bitstream/11336/18874/1/CONICET_Digital_Nro.22776.pdf), DOI 10.1093/imrn/rnu169, computes the precise signed energies of solid ellipsoids for p∈(0,2) and proves the supremal projection formula. At p=1 their constant is 1, and in the plane the integral formula reduces to P/4. Their Proposition 2.9 bounds energy by mean width for centrally symmetric bodies, but does not state or prove that nonellipsoids are strict. Exact searches for Finch's question, signed maximal energy width equality, and for later citations found no prior rigidity or filled square strict answer; that is not an exhaustive novelty claim. Finch's published A.8 bound for the hollow square is weak upper ≤1, not a computed value.

## Proof without an attainment assumption
Let I(μ)=∬|x−y| dμ(x)dμ(y) for a finite signed Borel measure μ of total mass 1 on K, and M(K)=sup I(μ). For θ∈[0,π], let uθ=(cosθ,sinθ) and let [aθ,bθ] be the projection interval of K on this direction. Write Fθ(t)=μ{x:uθ·x≤t} for the signed cumulative distribution of the projection. No inequality 0≤Fθ≤1 is presumed.

For any one-dimensional finite signed mass-one measure ν on [a,b], integrate |s−t|=∫(1_{s≤r}−1_{t≤r})²dr and use signed Fubini to get
```
I(ν) = 2∫_a^b F(t)(1−F(t)) dt
     = (b−a)/2 − 2∫_a^b (F(t)−1/2)² dt.
```
The Crofton identity |z|=(1/2)∫_0^π |uθ·z|dθ together with the Cauchy perimeter formula P(K)=∫_0^π(bθ−aθ)dθ therefore gives the exact nonnegative deficit
```
δ(μ) := P(K)/4−I(μ)
      = ∫_0^π Dθ(μ)dθ,
Dθ(μ) := ∫_{aθ}^{bθ} (Fθ(t)−1/2)²dt.                      (1)
```
In particular, no weak compactness or total variation bound is needed.

For f continuously differentiable on a common bounded interval containing all projection intervals, integration by parts (or Fubini applied to f(b)−f(s)=∫_s^b f′) gives
```
∫ f(uθ·x)dμ(x) − (f(aθ)+f(bθ))/2
  = −∫_{aθ}^{bθ} f′(t)(Fθ(t)−1/2)dt.                    (2)
```
An endpoint atom causes no issue because the outer integral is Lebesgue. Cauchy–Schwarz bounds the squared left side by |bθ−aθ|·||f′||∞²·Dθ(μ).

Suppose now M(K)=P(K)/4, and choose a sequence with δ(μ_j)→0. Taking f(t)=t and t² in (2) proves that the endpoint-average first and second moment functions are L²(0,π) limits of the corresponding directional moment functions of μ_j. Those two moment functions of μ_j are restrictions of a linear form and a quadratic form, respectively, since μ_j is a finite signed measure. These finite-dimensional subspaces of L² are closed. Consequently (a+b)/2 equals c·u on the semicircle for a fixed vector c, and (a²+b²)/2 equals uᵀQu for a fixed symmetric matrix Q. These equalities hold pointwise by continuity and on the full circle by odd/even parity of the first/second endpoint moments. It follows that the support function of K−c is
```
h_{K−c}(u) = (b−a)/2 = sqrt(uᵀ(Q−ccᵀ)u).
```
The matrix Q−ccᵀ is positive definite because all widths are positive for a body with interior. This is precisely the support function of its positive square root applied to the unit disk. A compact convex set is determined by its support function, so K is a filled ellipse.

For completeness, ellipse equality can also be proved from disk equality without explicitly invoking the ellipsoid theorem. Take any signed maximizing sequence on the unit disk, and average each of its measures over all rotations (separately, by signed Fubini). The projection cumulative functions average accordingly. Jensen's inequality for (1) gives a sequence with no larger deficit. By rotation invariance its directional deficit Dθ equals a common d_j tending to zero (total δ=πd_j). Push these measures forward under x↦Lx+c for invertible L. Projection in direction u scales the disk projection in direction Lᵀu/|Lᵀu| by the positive factor |Lᵀu| and translates it; the directional deficit consequently equals |Lᵀu|d_j. Integration proves δ→0 on the filled ellipse. This proof does not assert the extremum is attained.

## Exact filled-square numerical gap
For the centered square S=[−1/2,1/2]², the projection interval is symmetric of half-width h=(|cosθ|+|sinθ|)/2≤1/√2. Let qθ=∫(uθ·x)²dμ(x). Using exact ∫_{−h}^h(2t)²dt=8h³/3 in (2) gives Dθ≥(3/(2√2))(qθ−h²)². The quadratic form q is in span{1,cos2θ,sin2θ}. In contrast, h²=(1+|sin2θ|)/4 is π/2-periodic, so its projection onto that span is the constant average (1+2/π)/4. Its squared residual norm on [0,π] is (π−8/π)/32, since ∫|sin2θ|=2 and ∫sin²2θ=π/2. Thus every μ, and hence the supremum, has gap at least 3(π−8/π)/(64√2). For a one-harmonic alternative, ∫h²cos4θ=−1/6 gives gap at least 1/(12√2π) by orthogonality and Cauchy–Schwarz.

The same necessity mechanism also works in every fixed Euclidean dimension with the normalized sphere integral and mean-width normalization of Finch Proposition 3.4; its two directional moment spaces remain finite-dimensional. That observation is the same argument, not separate credit.
