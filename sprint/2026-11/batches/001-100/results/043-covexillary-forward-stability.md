# The finite limiting forward-stability defect of covexillary permutations

**Primary source:** [original statement](https://arxiv.org/html/2604.02964v2#S7).

**Scope:** Conj. 7.9(e): existence of the additive defect constant for Av(3412), with exact bracket [463/75,113/15], rather than an exact decimal value.

**Replay:** [043-proof-block-1.py](../replay/043-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Full proof** of the original expectation statement for two independent uniform 3412-avoiding permutations. The limiting constant is rigorously in [463/75, 113/15] ⊂ [6,9]. The range does not come from simulation. Source statement: [Hardt–Hodges–Yin, arXiv:2604.02964v2, §7](https://arxiv.org/html/2604.02964v2#S7). This is distinct from their 7.9(a)–(c) and from the Boolean and coGrassmannian cases.

## 1. Exact marked generating tree for all record positions

Complement a uniform 3412-avoider to a uniform 2143-avoider; left-to-right maxima become left-to-right minima. The 3412 class is closed under reflection across the anti-diagonal (inverse followed by reverse-complement, since 3412 is its own inverse and reverse-complement). An original record point (i,v) is mapped to a record point with position n+1−v (the open northwest quadrant stays northwest). Consequently its entire vector of record-position indicators has the same distribution as the indicators indexed by **values** of left-to-right minima of a uniform 2143-avoider. In a 2143-avoider constructed by successively inserting the new maximum, the value j is a left-to-right minimum iff j was inserted in the first gap: its relative order with every smaller value is finalized at its insertion. Thus the whole record vector is the vector of first-gap insertions, with a compulsory first record.

For completeness here is the ordinary [West two-label tree](https://doi.org/10.37236/1691) with the correct marked child. For a 2143-avoider, let x be its initial increasing run length plus one, and y its number of active gaps for insertion of the maximum. The first x gaps are active: before them no inversion can occur before the new 4. Inserting in the i-th gap of these, counting i=1,…,x, gives x'=i+1 and y'=y+1. For y': if two successive new maxima form a new 2143 using both, they must be 4 and 3 in that order and must come after an old inversion. The first maximum was inserted before such an inversion, so old gap activity is unchanged and the chosen active gap splits into two. For any late active gap the insertion leaves x unchanged. All late gaps strictly to its left and the gap just before this insertion become inactive, since a new 4 there, the previous maximum as 3, and the existing earlier inversion form 2143. Gaps to its right retain their activity, and the gap just after the insertion is active (no new 2143 using both maxima there). This gives successors (x,x+1),…,(x,y). Thus from root (2,2) the successors are
```
(2,y+1), …, (x+1,y+1),   (x,x+1), …, (x,y),
```
and exactly (2,y+1), the first gap, is marked. There is one child of each listed label for each parent; empty ranges are allowed. Deleting the maximum recovers the unique parent, so a uniformly random avoiding permutation corresponds exactly to a uniformly chosen path of length n−1 from the root.

## 2. Walk in a cone, including exact start/end weights

Let a=x−2 and b=y−x. An early move E_d sends (a,b)→(a+1−d,b+d), for d=0,…,a+1. A late move L_d sends (a,b)→(a,b−d) for d=0,…,b−1. An early move is marked iff its destination a is zero. At b=0 only early moves apply, and staying at b=0 means the deterministic E_0 move. Once b≥1 it cannot return to 0. After entering b≥1, put c=b−1; the process is now an ordinary step system killed when either coordinate becomes negative. Tilt each increment by 3^Δa (3/2)^Δc /9. Before killing the resulting probabilities are
```
E_d: (1−d,d) with probability 2^(−d)/3         (d≥0),
L_d: (0,−d)  with probability (2/3)^d/9        (d≥0).
```
They sum to 1, the drift is zero, covariance entries are 4/3, −4/3, 16/3, and covariance is nonsingular; it has all exponential moments in a neighborhood of zero, and hence all polynomial moments. The correlation is −1/2, so whitening gives a wedge of angle arccos(1/2)=π/3, with Brownian homogeneity exponent p=3. In original coordinates its positive harmonic cubic can be normalized to u(a,c)=ac(2a+c); it vanishes on both axes and the covariance-weighted Laplacian vanishes. Translate the integer nonnegative quadrant by (1,1) before whitening to fit an open cone. The walk is lattice-aperiodic (L_0 is a hold), and is irreducible in the cone in both directions: E_0 gives a positive unit a move; E_1 and L_1 give both unit c moves; a negative unit a move is E_2 then two L_1's, valid from any a≥1. The reverse does the same with reversed paths. Every point can reach arbitrarily deep interior in either direction.

If the initial b=0 run lasts r moves before entrance, and entrance uses E_d, then its destination is z=(a,c)=(r+1−d,d−1); thus r=a+c and d=c+1. Define t(z)=a+c+1, the total number of moves up to entrance. The raw walk weight for this entrance is
```
g(a,c) = 3^(−a−c−1) 2^(−c−1).
```
The root already accounts for a compulsory record; the r preceding E_0 moves are unmarked, and the entrance is marked iff a=0. At the other end the weight is
```
w(a,c) = 3^(−a) (2/3)^(c+1).
```
Indeed for every valid whole path the product of raw walk step weights (using the unshifted b for the initial part) telescopes to 9^(−(n−1))3^(a_end)(3/2)^(b_end). Multiplying by the endpoint inverse tilt gives the same weight 9^(−(n−1)) for each path. The single path which never enters has adjusted weight 9^(−(n−1)). Let K^m(z,y) denote the m-step killed cone transition, and set its normalizing mass
```
Z_n = 9^(−(n−1)) + Σ_{z:t(z)≤n−1} g(z) Σ_y K^(n−1−t(z))(z,y) w(y).
```

## 3. Positive harmonic functions and rigorous convergence of the marked ends

The forward and reverse killed harmonic functions, with the stated Brownian leading cubic, are
```
H(a,c) = (a+2)(2ac+6a+c²+13c+24),
J(a,c) = (a+1)(2ac+4a+c²+3c+8).
```
Explicit polynomial verification: before killing, average over E_d and L_d with the displayed geometric weights. For any polynomial P denote this unrestricted averaging by P_0 P, or P_0^* P for reversed increments. Direct geometric moments give P_0 H=H and P_0^*J=J. The excluded contributions for H come from E_d with d=a+2+e and L_d with d=c+1+e (e≥0), so it suffices to verify
```
Σ 2^(−e) H(−1−e,a+c+2+e) = 0,
Σ (2/3)^e H(a,−1−e) = 0.
```
For J the lost contributions come from reversed E_d with d=c+1+e or from a=0,d=0, so the identities are
```
Σ 2^(−e) J(a+c+e,−1−e) = 0,  J(−1,c) = 0.
```
All follow by substituting the displayed polynomials and applying Σ e^k q^e = (q d/dq)^k (1−q)^−1 for k≤3. The same arithmetic is replayable in the verification code below.

For clarity the probability input is the classical fixed-endpoint cone local limit [Denisov–Wachtel, Random Walks in Cones, Theorem 6](https://arxiv.org/abs/1110.1254), and the uniform survival estimate [Denisov–Wachtel, Random Walks in Cones Revisited, Theorem 3(a)/Lemma 23](https://arxiv.org/abs/2112.10244). The whitened cone is a convex planar wedge with smooth boundary away from its apex; its spherical section has smooth boundary, and the explicit harmonic cubic is smooth on a neighborhood as required by the older theorem (the convex-cone alternative also applies). The step law is centered, strongly aperiodic on its lattice, irreducible in both directions as above, with all the required moments. The survival bound gives P_z(τ>m)≤C H(z)(m+1)^−3/2 and its reverse with J: its numerator is the Brownian harmonic function evaluated a fixed distance into the cone, comparable on the nonnegative lattice to ac(2a+c) with all variables positively shifted, hence comparable to H and to J. To identify their harmonic functions exactly, use their prescription V(z)=lim E_z[u(S_m);τ>m] in whitened positively shifted coordinates. The difference from H (or from J for reversal) is O(1+|S_m|²), whose killed expectation tends to zero for fixed z: the unconditional eighth moment is O((m+1)^4), and Hölder with fixed-start survival O((m+1)^−3/2) gives O((m+1)^−1/8). Positive harmonicity gives E[H(S_m);τ>m]=H(z) exactly. The arbitrary original normalization of u merely changes a common constant.

It follows that for each fixed z,y
```
K^m(z,y) ~ κ H(z)J(y)m^−4,     κ>0.
```
There is also a **uniform** (z,y,m) upper bound C H(z)J(y)/(m+1)^4. Split into three consecutive subintervals of lengths differing by at most one. Bound the middle unrestricted lattice transition uniformly by C/(m+1) (ordinary local limit), sum the first killed transitions to obtain forward survival, and sum the last by reversing to obtain reverse survival. The just-cited survival estimates give the claimed product bound. Increase C to cover the finitely many small m.

These facts imply
```
Z_n ~ κ n^−4 (Σ_z g(z)H(z))(Σ_y w(y)J(y)).
```
For t(z)≤(n−1)/2 use the uniform product bound and dominated convergence, since g and w have exponential tails and H,J are polynomials. For t(z)>(n−1)/2, the aggregate raw mass is exponentially small even using K≤1. By the same fixed-endpoint limit applied to the middle after prescribing any finite initial and terminal cone path segments, the two limiting cone ends are independent:
* the forward Doob H-walk with entrance state distributed as μ(z)∝g(z)H(z), prefixed by the compulsory record, r=a+c zeros, and the entrance mark 1_{a=0};
* the reversed Doob J-walk with terminal state distributed as ν(y)∝w(y)J(y), with an edge marked iff its reversed-forward edge is E_d ending at a=0.
This follows also by dividing the fixed-path weight by Z_n: its limit factors into the two Doob chain telescoping probabilities. Fixed-path convergence extends to finite windows because these are countable laws and the described limiting probabilities sum to one. The no-entrance path contributes o(1).

Here is the domination that upgrades finite-window convergence to expectation. In a cone bridge of length L=n−1−t(z), take its first floor(L/2) edges. For any nonnegative statistic Φ of this prefix, the weighting to complete the path from end-of-prefix state x is bounded using K^(ceil(L/2))(x,y)≤C H(x)J(y)/(L+1)^4. After normalizing by Z_n and restricting t(z)≤(n−1)/2, its expectation is at most a fixed constant times Σ_z g(z)H(z) E_z^H[Φ]; this uses L≥(n−1)/2 and sums w(y)J(y). The analogous bound for the last half is a constant times Σ_y w(y)J(y) E_y^J[Ψ] for a reverse-prefix statistic Ψ, using g(z)H(z). If the specific half length varies with z in the reverse bound, use any nonnegative infinite-horizon reverse statistic dominating all the finite ones. The remaining t(z)>(n−1)/2 contribution is O(n⁵ exp(−c_0 n)) even for a statistic bounded by n.

Section 4 proves that expected total marks in either Doob walk are bounded uniformly over starting states. Hence the expected initial-Doob mark count after time l, averaged under μ, tends to zero as l→∞ by monotone convergence of the partial sums and finiteness; similarly in reverse under ν. Combining the above domination bounds, the limsup over n of the expected number of marks at positions strictly between first and last J_0 positions tends to zero as J_0→∞. For the forward half this uses the simple split t(z)≤J_0/2 (the central times are after ≥J_0/2−2 interior steps) versus t(z)>J_0/2 (exponential entrance tail times bounded full expectation). For the reverse half it is enough to count reverse marks after time J_0−1. The single entrance mark and unmarked boundary run do not disrupt this conclusion. In particular R_n, the total number of records, is uniformly integrable: outside fixed end windows its expected contribution vanishes, and the two windows together contribute at most 2J_0 deterministically. It converges in expectation to the sum of the two limiting end record counts, including the compulsory and entrance marks.

## 4. Exact bounds on both limiting mark totals

Write s=a+c. For the cone H-walk, the one-step marking reward times H is
```
f(a,c) = 2^(−a−1) H(0,s+1)/3.
```
For the reverse J-walk, only when a=0 can a reversed early move be marked; it then has d=1,…,c. The corresponding reward times J is
```
j(a,c) = 1_{a=0} Σ_{d=1}^c 2^(−d) J(d−1,c−d)/3
       = 1_{a=0} (2c²+2c)/3.
```
The last identity uses the zero lost-tail identity for J to extend the sum d≥1, then geometric moments.

Define the quadratic functions
```
F_r(a,c) = 2(c²+4ac+12a−15) + r(c+3),
G_r(a,c) = 2(c²+4ac+8a+2) + r(c+2).
```
The needed positive upper/lower certificates are F_32,F_34 and G_6,G_10. Their unrestricted-step averages equal themselves in the corresponding time direction. The lost-tail expressions from the same substitution as in §3 give the exact residuals (K here means the one-step killed kernel):
```
(I−K)F_r = 2^(−a−2) * (2/3) [2s²+(r−4)s+6r−120].
            f = 2^(−a−2) * (4/3) [s²+15s+38].
(I−K*)G_r = 1_{a=0} [2c²+(r−8)c+2r−12]/3.
```
Therefore (I−K)F_32≤f≤(I−K)F_34 and (I−K*)G_6≤j≤(I−K*)G_10 on every state. Divide by H or J and telescope expected residuals under the corresponding Doob transform. The residual quadratic potential expectation after m steps tends to zero at fixed start, since the Doob expectation of F_r/H or G_r/J equals the raw killed expectation of a quadratic divided by H(start) or J(start); the preceding Hölder bound applies. Thus the full expected marks are bounded respectively by F_32/H and F_34/H, and by G_6/J and G_10/J. These ratios are uniformly bounded (e.g., compare coefficients of positive polynomials).

Exact geometric averages under μ and ν give
```
μ(a=0)=56/125,
Σ μ F_32/H=134/125,  Σ μ F_34/H=144/125,
Σ ν G_6/J=4/3,       Σ ν G_10/J=5/3.
```
To replay, remove constant prefactors from g,w and use weighted geometric sums in a,c with ratios (1/3,1/6) for μ and (1/3,2/3) for ν. Their H/J normalizing sums without the constant prefactors are 144 and 216. The limiting mean record total r_∞ therefore satisfies
```
289/75 = 1+56/125+134/125+4/3 ≤ r_∞
       ≤ 1+56/125+144/125+5/3 = 64/15.
```
The limiting **forward** end has at most 56/125+144/125=8/5 expected marks after its compulsory first mark.

Every step after the compulsory first record of the limiting forward end has marginal marking probability at most 1/3. For an interior state, its Doob transition mark probability is f/H; H(0,c+1)≤2H(0,c) for all c≥0 by the explicit formula, and H is increasing in a, so 2^(−a−1)H(0,a+c+1)≤H(a,c). For a state (a,0) in the pre-entrance unshifted b=0 run, the Doob normalizer for its remaining path is
```
T(a) = Σ_{r≥0}Σ_{d=1}^{a+r+1} 3^(−r−1)2^(−d) H(a+r+1−d,d−1).
```
This is immediate either by conditioning μ after survival in the initial run or summing over all future entrances; the next marked move has numerator 3^(−1)2^(−a−1)H(0,a). For a=0, T(0)=144/6=24 and the numerator is 8, giving 1/3. For a=1 the d=1 and d=2,r=0 terms alone give T(1) ≥ 90/6+76/12 > 3·76/12. For a≥2, T(a)≥H(a,0)/6 and 3·2^(−a)H(0,a)≤3H(0,2)/4=81≤H(2,0)≤H(a,0), so the conditional probability is again at most 1/3. This proves the claimed uniform marginal bound in the prefix process.

## 5. Forward stability and the constant

For one pair of independent uniforms let R_n^u,R_n^v be their total record counts and I^u_j,I^v_j their record indicators. The exact [forward-stability formula, Eq. (1.2)](https://arxiv.org/html/2604.02964v2) extended in its index up to n+1 gives
```
FS_tilde = 2n − R_n^u − R_n^v + M_n,
M_n = max_{0≤k≤n} Σ_{j≤k}(I^u_j + I^v_j − 1).
```
This equals max(n,FS), because all newly added indices beyond the true maximum support have Y_i=i−1. If ΣR≤n then FS_tilde≥n (in fact ≥n+1 from the compulsory first positive increment), so it already equals FS. Always 0≤FS_tilde−FS≤ n·1_{ΣR>n}. The expectation of this correction tends to zero by uniform integrability of ΣR proved above. This handles trailing fixed points without any unsupported assumption that they are rare.

For each fixed J_0 the maximum over k≤J_0 converges in law and mean to the corresponding maximum for independent copies of the limiting forward end. Any further increase of the maximum at indices J_0<k≤n−J_0 is bounded by the sum of middle marks in the two permutations, whose limsup expected value vanishes as J_0→∞. In the last J_0 steps the partial sums cannot be positive unless ΣR>n−J_0, since the sum at k is at most ΣR−k; this event has probability O(1/(n−J_0)) from bounded record expectations. Even on that event the last J_0 steps increase the maximum by at most J_0. Taking n→∞ then J_0→∞ proves E[M_n]→β=E[M_∞], the limit for the two independent forward processes.

Both processes have the first mark, giving M_∞≥1. Any subsequent positive step needs simultaneous marks. If p_j is the probability of a forward end mark at j, independence of the two walks (not independence across times) gives
```
1 ≤ β ≤ 1+Σ_{j≥2}p_j² ≤ 1+(1/3)·(8/5) = 23/15 .
```
Consequently E[FS]=2n−c_cov+o(1) with c_cov=2r_∞−β, and
```
463/75 = 2(289/75)−23/15 ≤ c_cov ≤ 2(64/15)−1 = 113/15.
```
This proves the source conjecture in full, with a narrower interval. None of the proof uses empirical estimates.

## Replay for the exact polynomial certificates and averages

```python
import sympy as S
a,c,d,t=S.symbols('a c d t')
def geom(poly,q):
    P=S.Poly(S.expand(poly),d)
    f=1/(1-t)
    z=0
    for i in range(P.degree()+1):
        z+=P.nth(i)*f.subs(t,q)
        f=t*S.diff(f,t)
    return S.factor(z)
def subst(P,x,y):return P.xreplace({a:x,c:y})
h=(a+2)*(2*a*c+6*a+c*c+13*c+24)
j=(a+1)*(2*a*c+4*a+c*c+3*c+8)
F=lambda r:2*(c*c+4*a*c+12*a-15)+r*(c+3)
G=lambda r:2*(c*c+4*a*c+8*a+2)+r*(c+2)
half=S.Rational(1,2);two3=S.Rational(2,3)
for P,sign in ((h,1),(j,-1),(F(32),1),(F(34),1),(G(6),-1),(G(10),-1)):
    lhs=geom(subst(P,a+sign*(1-d),c+sign*d),half)/3+geom(subst(P,a,c-sign*d),two3)/9
    assert S.expand(lhs-P)==0
assert geom(subst(h,-1-d,a+c+2+d),half)==geom(subst(h,a,-1-d),two3)==0
assert geom(subst(j,a+c+d,-1-d),half)==subst(j,-1,c)==0
for r in (32,34):
    assert geom(subst(F(r),a,-1-d),two3)==0
    assert S.expand(geom(subst(F(r),-1-d,a+c+2+d),half)/3
        -S.Rational(2,3)*(2*(a+c)**2+(r-4)*(a+c)+6*r-120))==0
for r in (6,10):
    assert geom(subst(G(r),a+c+d,-1-d),half)==0
    assert S.expand(subst(G(r),-1,c)/3-(2*c*c+(r-8)*c+2*r-12)/3)==0
assert S.expand(geom(subst(j,d,c-d-1),half)/6-(2*c*c+2*c)/3)==0
def integ(P,q):
    return geom(geom(P.subs(a,d),S.Rational(1,3)).subs(c,d),q)
one6=S.Rational(1,6)
assert integ(h,one6)==144 and integ(j,two3)==216
assert geom(h.subs({a:0,c:d}),one6)/144==S.Rational(56,125)
assert [integ(F(k),one6)/144 for k in (32,34)]==[S.Rational(134,125),S.Rational(144,125)]
assert [integ(G(k),two3)/216 for k in (6,10)]==[S.Rational(4,3),S.Rational(5,3)]
print('exact harmonic, residual, and geometric-average identities verified')
```

Prior exact query for this numbered asymptotic did not produce a direct earlier solution; no novelty guarantee.
