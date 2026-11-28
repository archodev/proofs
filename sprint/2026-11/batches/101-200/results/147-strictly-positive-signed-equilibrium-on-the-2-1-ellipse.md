# Strictly positive signed equilibrium on the 2:1 ellipse

**Primary source:** [Original problem](https://arxiv.org/html/2611.31045v1#S7).

**Verified scope:** Item 3: positive lower bound 3/(200π), unique signed and probability maximizers coincide and have full support.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [ellipse-two-one-signed-density-positive.py](../replay/147/ellipse-two-one-signed-density-positive.py)

---

# Finch §7(3): A rigorous positive signed equilibrium for the 2:1 ellipse
**Full affirmative quantitative certificate.** For the boundary ellipse E={(2cos t,sin t): 0≤t<2π}, the signed mass-one equilibrium exists and has a continuous parameter density ρ(t)>3/(200π) everywhere. In particular its support is the entire ellipse and M(E)=M⁺(E). This is for Euclidean chord distance on the boundary, not the filled-body width bound.

## Source and prior
[Finch arXiv:2611.31045v1, §7 item 3](https://arxiv.org/html/2611.31045v1#S7) requests a rigorous positivity proof; §5.3 only gives numerical minimum ≈0.007329, and Appendix C.3 supplies the Galerkin matrix. [ArXiv history](https://arxiv.org/abs/2611.31045) lists only v1 on 23 November 2026. Finch attributes earlier positive-grid numerical work on this exact ellipse to [Larcher–Schmid–Wolf, Acta Math. Hungar. 87 (2000), 295–316, doi:10.1023/A:1006773702255](https://research.jku.at/en/publications/on-the-approximation-of-certain-mass-distributions-appearing-in-d/), p. 313. [Steinerberger arXiv:2602.19311, §1.3](https://arxiv.org/html/2602.19311#S1.SS3) proves positive equilibrium for sufficiently curvature-close-to-constant convex curves, but its smallness constant is unspecified and it does not address the 2:1 ellipse. Exact arXiv, indexed proof tracker and source-title searches found no prior rigorous 2:1 positivity certificate. No exhaustive priority claim.

## 1. Exact infinite-dimensional inversion in l¹
Parametrize the ellipse by γ(t)=(2cos t,sin t), and write its normalized parameter density as g(t)=2πρ(t). With r=1/3 the chord kernel is
```
|γ(t)−γ(s)| = 3 |sin((t−s)/2)| A(t+s),
A(v)=sqrt((1−r e^{iv})(1−r e^{−iv}))=Σ_{m∈Z}a_m e^{imv}.
```
Let c_m=|binom(1/2,m)| for m≥1, so c_1=1/2, c_2=1/8, c_3=1/16, and c_m=c_{m−1}(2m−3)/(2m) for m≥2. For m≥1 the absolutely convergent binomial expansion gives
```
a_0 = 1 + Σ_{k≥1} c_k² r^{2k},
a_m = a_{−m} = −c_m r^m + Σ_{k≥1} c_k c_{k+m} r^{2k+m}.
```
Here a_0≥1 and −c_mr^m≤a_m<0 for m≥1: the positive sum is bounded by c_mr^m Σ_{k≥1}c_kr^{2k}=c_mr^m(1−sqrt(1−r²)), since c_m decreases. We also use the elementary complex Fourier expansion |sin(v/2)|=(2/π)Σ_{k∈Z} e^{ikv}/(1−4k²), obtained by direct integration.

Seek g(t)=1+Σ_{j≥1} x_j cos(2jt) with x∈l¹. Term-by-term integration against dt/(2π) is justified by absolute convergence. For input e^{ins}, the coefficient of e^{imt} in the potential equals (6/π) a_{(m−n)/2}/(1−4((m+n)/2)²) if m,n have the same parity, and zero otherwise: in the two expansions the indices satisfy m=p+k and n=k−p. Hence no odd harmonic occurs; for i≥1, vanishing of the 2i-th coefficient is exactly
```
2a_i/(1−4i²) + Σ_{j≥1} C_ij x_j = 0,
C_ij = a_{i−j}/(1−4(i+j)²) + a_{i+j}/(1−4(i−j)²).
```
The negative harmonics vanish simultaneously by real reflection symmetry. Set D_i=−C_ii=a_0/(16i²−1)−a_{2i}≥1/(16i²−1). Define b_i=2a_i/((1−4i²)D_i), P_ii=0, and P_ij=C_ij/D_i for i≠j. Then the system is x=b+Px; b_i≥0, P_ij≥0, and b_i≤10 c_i r^i so b∈l¹.

Here is a global column-sum contraction (there is no assumption about the sign of a pointwise kernel derivative). For fixed j≥1, i≠j, the first summand in P_ij is at most
```
(16i²−1)c_{|i−j|} r^{|i−j|}/(4(i+j)²−1).
```
Its rational prefactor is ≤1 for i<j, ≤2 for i=j+1, and ≤4 for i>j generally (directly clearing denominators). Summing the distance-one terms and then the rest bounds the column contribution by 3c_1r+5Σ_{d≥2}c_dr^d≤1/2+5/48, using c_d≤1/8 for d≥2. For the second summand, use 4(i−j)²−1≥3 and c_{i+j}≤1/16 (as i+j≥3). Its column sum is at most (1/3)r^j Σ_{i≥1}i²r^i≤1/6, since Σ i²r^i=3/2. Thus ||P||_{l¹→l¹}≤37/48. There is a unique x*=Σ_{k≥0}P^k b∈l¹, and the resulting g* gives a mass-one continuous signed density whose potential is exactly constant.

## 2. Six-term rational certificate
Take trial x^0=(13742,5741,2080,729,252,83)/10000 with zero higher terms. Bound its l¹ residual R=||b+Px^0−x^0||₁ as follows.

For modes 1≤i≤L=12 use ã_m, the Fourier formula above with the internal index k truncated at H=6. Set ε=r^{2(H+1)}/(1−r²). Since all c_k≤1, for m≥0 the exact coefficient error obeys |a_m−ã_m|≤ε r^m. Let C̃ be C evaluated with ã. Then the ith normalized residual is at most
```
(16i²−1) [
 |2ã_i/(1−4i²) + Σ_{j=1}^6 C̃_ij x^0_j|
 + 2ε r^i/(4i²−1)
 + εΣ_{j=1}^6 |x^0_j| (r^{|i−j|}/|1−4(i+j)²|+r^{i+j}/|1−4(i−j)²|)
].
```
For i>L use b_i≤5r^i and the two summand estimates P_ij≤2r^{i−j}+(8/3)i²r^{i+j} for j≤6 (here i>j, and c_m≤1/2 suffices). The entire remaining residual is at most
```
T0 (5+2Σ_{j=1}^6|x^0_j|r^{−j}) + (8/3)T2 Σ_{j=1}^6|x^0_j|r^j,
T0=r^{L+1}/(1−r),
T2=r^{L+1}[(L+1)²/(1−r)+2(L+1)r/(1−r)²+r(1+r)/(1−r)³].
```
Here T2 is the ordinary geometric tail Σ_{i>L}i²r^i. Adding the twelve rational bounds and this tail gives R<1/250. The inverse contraction estimate consequently yields
```
||x*−x^0||₁ ≤ R/(1−37/48) < 48/2750.
```

For g^0=1+Σ_{j=1}^6 x^0_j cos(2jt), set u=(1+cos(2t))/2∈[0,1], so cos(2jt)=T_j(2u−1) for the Chebyshev polynomial T_j. The degree-six Bernstein coefficients over [0,1] are exactly
```
479/10000, 861/10000, 50293/150000, 5949/50000,
52851/50000, 21503/30000, 32627/10000.
```
They can be computed from T_0=1, T_1=2u−1, T_{j+1}=2(2u−1)T_j−T_{j−1} and the conversion B_j=Σ_{k≤j} p_k binom(j,k)/binom(6,k) for monomial coefficients p_k. The Bernstein basis is nonnegative and sums to one, so g^0≥479/10000. The l¹ error bounds the uniform error, and
```
g*(t) > 479/10000 − 48/2750 > 3/100
```
(the last margin is exactly 49/110000). Thus ρ*=g*/(2π)>3/(200π). The companion [ellipse-two-one-signed-density-positive.py](../replay/147/ellipse-two-one-signed-density-positive.py) uses only Python's standard-library Fraction and integers, checks both rational inequalities and reproduces the entire Bernstein table. A floating-point solve can suggest the trial coefficients but has no role in the verified result.

## 3. Equilibrium conclusion
For any other finite signed mass-one measure ν on E, the difference η=ν−ρ*(t)dt has mass zero. Constant potential makes the cross term vanish in the expansion I(ν)−I(ρ*dt)=I(η). By strict conditional negative definiteness of the Euclidean distance (Finch Lemma A.2), I(η)≤0 with equality only for η=0. Consequently ρ*dt is the unique signed maximizer, is a probability measure, and also maximizes over probabilities. This proves M⁺=M and full support; no claim about the exact location of the minimum, the printed 50 digits of energy, or other aspect ratios is needed.
