# Any prescribed separation between unique area and perimeter shadow maximizers

Exact full answer to Nandakumar R's MO511069, https://mathoverflow.net/questions/511069/find-a-convex-solid-whose-max-area-and-max-perimeter-shadows-form-by-orthogona . For every θ∈[0,π/2], there is a smooth strictly convex centrally symmetric body in R³ for which the unique maximum-area and unique maximum-perimeter orthogonal projection planes have acute normal angle θ. The normals are lines, so their unoriented angle is at most π/2; chosen signed normals can give either supplementary angle. This is about orthogonal projections, not the distinct section question MO511000.

## Exact construction

Write e_z=(0,0,1), p=π/2+θ, and define on the unit sphere
```
a = 10^(-3),  ε = δ = 10^(-16)
f(x,y,z) = z² + a (x²−y²)(z²−1/4)
R_p(x,y) = (x cos p + y sin p)² − (−x sin p + y cos p)²
c_* = cos(2(π/2−p))
H(x,y,z) = (R_p(x,y) − c_* (x²+y²))³
h = 1 + ε f + ε² δ H.
```
Take the body with support function h. It exists and is smooth/strictly convex: the spherical matrix ∇²h+hI is positive definite, as checked below. It is centrally symmetric since h is even under antipodal reversal. The normal lines of the respective winning projection planes are
```
u_A = (-sin(π/2), cos(π/2), 0),   u_P = (-sin p, cos p, 0).
```

For angle ψ and tilt s∈[−π/2,π/2], put v=(cosψ,sinψ,0), w=(−sinψ,cosψ,0), and u=cos s·w+sin s·e_z. Its perpendicular plane has orthonormal basis v and e_s=cos s·e_z−sin s·w, hence parametrized unit circle X(t)=cos t·v+sin t·e_s. All normal directions are covered. The support function of an orthogonal projection is exactly h restricted to its unit circle. For a positive smooth planar support k with k+k''>0 its perimeter and area are ∫k and ½∫(k²−k'²), where all integrals are from 0 to 2π and derivatives in t. These follow by parametrizing its boundary as k n+k' n' with unit normal n; its speed is k+k'' and the signed area integral gives ½∫k(k+k'').

Let L_F=∫F and Q_F=½∫(F²−F_t²), for F=f,H evaluated along X. Put B=∫(fH−f_t H_t). Exact expansions:
```
Perimeter = 2π + ε L_f + ε² δ L_H
Area      = π + ε L_f + ε² (Q_f+δ L_H) + ε³ δ B + ε⁴ δ² Q_H.
```
All these functions at fixed ψ are even in s: reflection z↦−z carries the unit-circle parametrization at s to the one at −s after t↦−t, and f,H are z-even.

## Both winners must have s=0

The z² part of L_f equals π cos²s. For g=(x²−y²)(z²−1/4), its integral at s=0 is zero, since there g=−cos 2ψ·(cos 2t+cos 4t)/8. The second s-derivative of its integral has absolute value at most 80π, by the elementary bound below. Thus
```
L_f(ψ,0)−L_f(ψ,s) ≥ π sin²s−40πa s² ≥ (π/5) s².
```
Indeed sin|s|≥2|s|/π and π<4. For each of L_H,Q_f,B,Q_H the absolute second s-derivative is at most 10^9, uniformly. Each is even in s, so its change from s=0 is at most 0.5·10^9 s². In the two exact expansions those corrections, after factoring ε, are altogether bounded by 2·10^9 ε s², strictly smaller than (π/5)s². Thus any s≠0 loses to its same-ψ vertical plane, for either score.

## Different winners on s=0

On the vertical plane define c=cos 2ψ and obtain
```
f = 1/2 + (−1/2−ac/8) cos 2t − (ac/8) cos 4t
H = cos⁶t [cos 2(ψ−p) − c_*]³.
```
Here L_f=π is constant. The integral of cos⁶t is positive and cube is strictly increasing on R, so L_H has its unique maximum at ψ=p modulo π. This proves the claimed perimeter winner.

Orthogonality of cosines gives
```
Q_f = π/4 +(π/2)[−3(1/2+ac/8)²−15(ac/8)²];
dQ_f/dc = −3πa/16−9πa²c/32 ≤ −πa/8.
```
Hence Q_f maximizes uniquely at ψ_A=π/2 modulo π. If d is the distance between ψ and ψ_A modulo π, 0≤d≤π/2, the lower bound on loss is (πa/8)(1+cos 2ψ)=(πa/4)sin²d≥(a/π)d²>(a/4)d² for d>0.

The exact area corrections do not shift this winner. At ψ_A, the bracket defining H is zero pointwise, and its cube and ψ-derivative both vanish; also H_t and its ψ-derivative vanish. Consequently L_H,B,Q_H have zero first ψ-derivative there. Each has second ψ-derivative bounded by 10^9 by the same estimates as before. The competing change in δ L_H+εδ B+ε²δ² Q_H is at most 1.5·10^9 δ d² < (a/4)d². Therefore the full area has exactly the winner ψ_A.

## Uniform bounds and support check

The absolute coefficients of g sum to 5/2 (degree ≤4), of f sum to <2 (degree ≤4), and of H sum to ≤216 (degree ≤6), since R_p has coefficient sum ≤4 and c_*(x²+y²) at most 2. In all the parameterizations used, individual coordinates and the needed mixed partials in (t,s), (t,ψ) at s=0, and all derivatives along unit-speed great circles, are ≤1 in absolute value. A degree-d polynomial with coefficient sum M therefore has each such derivative of total order j bounded by Md^j, by the product rule. This gives 2π·(5/2)·4²=80π for the g integral. For a score ∫F use 2πMd² for its second derivative; for ∫(FG−F_tG_t) use 2π M_F M_G(d_F+d_G)² (1+d_F d_G). Quadratic Q has half this last bound with G=F. The largest relevant number is π·216²·12²·37=248583168π<10^9. For h evaluated along a great circle, h+h'' ≥ 1−34ε−7992 ε²δ>0, using the same bounds. Since the great-circle second derivative agrees with the spherical Hessian on the tangent, the inequality is matrix-positive in every direction. Equivalently the homogeneous extension |x|h(x/|x|) is convex and positively homogeneous: transverse Hessians away from zero are nonnegative, and continuity/evenness gives convexity on lines through zero as well. Thus it is the support function of a compact convex body; its positive lower bound contains an origin-centered ball and the positive spherical Hessian gives smooth strictly convex boundary.

## Exact source and priority

MO511069 lines 29–42 asks this angle and uniqueness for shadows, separately highlighting a right angle, and has no posted answer as checked on November 28, 2026. Exact-title, MO-ID+LeftToSolve and topic searches found no exact result. McKenna–Seidel's optimal-shadow algorithm studies computing maxima for an already-given polytope, not constructing a body with arbitrary mutual angle. The related MO511000 asks about central sections rather than projections and has an older speculative cone/shear answer; neither is used. This priority screen is not a guarantee against all unindexed literature.
