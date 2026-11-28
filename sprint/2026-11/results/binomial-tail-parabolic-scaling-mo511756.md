# Choice1979’s normalized binomial-tail lower bound: full disproof

**Primary and priority.** [MathOverflow 511756](https://mathoverflow.net/questions/511756/a-uniform-lower-bound-for-a-normalized-binomial-tail-in-parabolic-scaling), open in the direct source and the official Stack Exchange data at our November 28, 2026 check (zero answers/comments). Exact title, source identifier, numerical constants, and major tracker searches did not find a prior disproof. This note resolves the stated existence of some fixed uniform constant negatively, not just the two suggested numerical values.

## Statement and explicit countersequence

The question fixes integers m,h≥1, 2m≤c≤(62/25)m and m²≤d₀≤(9/5)m², then sets λ=c/m, μ=d₀/m², n=2d₀+2h−c+2−m, and k=d₀+h−c+1. It asks for a constant C such that
$$
R(n,k):=\frac{\sum_{\ell=k+1}^n {n\choose\ell}}{{n\choose k}}
\ ≥\ m I(\lambda,\mu)-C,\qquad I(\lambda,u):=\int_0^\infty e^{((\lambda-1)x-x^2)/u}\,dx.
$$
The suggested constants are C=0.90 globally and C=0.78 when m≥63 in the inclusive stress window 2.16≤λ≤2.40 and 1.28≤μ≤1.44.

Take integers r≥1 and
$$
m=10r,\qquad c=24r,\qquad d_0=128r^2,\qquad h=2r^2.
$$
Then λ=12/5=2.40 and μ=32/25=1.28 are permitted in both boxes, h≥1, all parameters are integers, and m≥63 when r≥7. Put A=k=130r²−24r+1, B=n−k=130r²−10r+1, δ=B−A=14r. Both A and B are positive for every r, so 0≤k<n.

## Beta formula and the correct normalizing scale

For all n,k in range let S(p)=sum over ℓ>k of binomial(n,ℓ) p^ℓ (1−p)^{n−ℓ}. Its derivative telescopes to B binomial(n,k) p^A(1−p)^{B−1}; S(0)=0. Thus evaluating p=1/2 and substituting y=1−2p gives the exact identity
$$
R(n,k)=B\int_0^1(1-y)^A(1+y)^{B-1}\,dy
      =B\int_0^1 (1-y^2)^A(1+y)^{\delta-1}\,dy .
$$
The dependence on h is genuine, since A=d₀+h+1−c and B=d₀+h+1−m. For any sequence with λ→Λ and (d₀+h)/m²→ν>0 (and bounded λ), set y=x/m:
$$
\frac{R(n,k)}m=\frac{B}{m^2}\int_0^m(1-x^2/m^2)^A(1+x/m)^{\delta-1}\,dx
\longrightarrow \nu\int_0^\infty e^{-\nu x^2+(\Lambda-1)x}\,dx=I(\Lambda,\nu).
$$
Indeed A/m² and B/m² tend to ν, δ/m tends to Λ−1, and the integrand extended by zero for x>m is bounded for large m by exp(−ν x²/2+Kx) for a fixed K, using log(1−u)≤−u and log(1+u)≤u. Pointwise convergence and dominated convergence apply. The final substitution is z=νx.

Our countersequence has ν=13/10 rather than μ=32/25. The stated conjecture's leading term therefore uses the wrong scale if h has order m²; as shown next, this alteration decreases rather than increases the limiting tail on these inputs.

## Exact strict inequality between the two limits

Write b=7/5, s=b/√ν, and J(s)=integral from 0 to infinity of exp(−u²+su) du. Then I(12/5,ν)=√ν J(s), and J′=(1+sJ)/2 by integrating the derivative of exp(−u²+su) in u. Consequently
$$
2\sqrt\nu\,\frac{\partial I(12/5,\nu)}{\partial\nu}
=(1-s^2/2)J(s)-s/2 .
$$
For 32/25≤ν≤13/10 one has 98/65≤s²≤49/32, hence s/2>3/5, s≤5/4 and 1−s²/2≤16/65. Completing the square gives
$$
J(s)\le e^{s^2/4}(\sqrt\pi/2+s/2)
 <\tfrac32(\tfrac9{10}+\tfrac58)=\tfrac{183}{80}.
$$
Here √π/2<9/10 follows from π<22/7, and exp(25/64)<exp(2/5)<3/2 follows, for example, by bounding the Taylor series after the linear term by a geometric series with first term (2/5)²/2 and ratio 2/15. The derivative numerator is therefore strictly below (16/65)(183/80)−3/5=−12/325<0. Hence
$$
I(12/5,13/10)<I(12/5,32/25).
$$
The difference is positive and fixed, so m·I(12/5,32/25)−R(n,k) tends to +∞ linearly along our fully admissible integer sequence. No uniform finite C exists even in the stress window. This does not contradict the pointwise h fixed (or h=o(m²)) limit with parameter μ; nor do we claim that an O(1/m) remainder is uniform over h=o(m²) without a quantitative bound on h.

## Certified finite failure of both proposed constants

For r=60, take (m,c,d₀,h)=(600,1440,460800,7200); (n,k)=(933962,466561). The following exact rational checker proves R(n,k)<1426.73, I(12/5,32/25)>2.3795, so mI−R>0.97>0.90>0.78. This one pair disproves both proposed constants even without asymptotics.

The binomial ratios T_j=binomial(n,A+j)/binomial(n,A) satisfy T_0=1 and T_j/T_{j−1}=(B−j+1)/(A+j), a decreasing ratio. Ceiling the successive values at integer precision 2^80 is inductively an upper bound; geometrically bound the remaining tail beyond L=6000 by using its largest ratio, (B−L)/(A+L+1). For I, set v=49/128; completion of the square gives
$$
I(12/5,32/25)
=e^v\left(\frac{\sqrt{8\pi}}5+\frac7{10}\sum_{j\ge0}\frac{(-1)^j v^j}{(2j+1)j!}\right).
$$
Use the positive exponential Taylor truncation through 8 as a lower bound, and the alternating sum through 7 as a lower bound. A lower bound on π follows from Machin’s exact π=16 arctan(1/5)−4 arctan(1/239), with its alternating Taylor sums through 5 (lower) and through 2 (upper), respectively. The expression in parentheses has positive lower bound verified by the rational inequalities, so multiplication preserves both lower bounds.

```python
from fractions import Fraction as F
from math import factorial
m, c, d, h = 600, 1440, 460800, 7200
A, B = d + h + 1 - c, d + h + 1 - m
assert (A+B,A)==(933962,466561)
Q, L = 1<<80, 6000
u, total = Q, 0
for j in range(1,L+1):
    p=A+j
    u=(u*(B-j+1)+p-1)//p
    total+=u
ratio=F(B-L,A+L+1)
assert 0<ratio<1
upper=F(total,Q)+F(u,Q)*ratio/(1-ratio)
def atan_partial(x,j):
    return sum(((-1)**i*x**(2*i+1)/(2*i+1) for i in range(j+1)), F(0))
pi_lower=16*atan_partial(F(1,5),5)-4*atan_partial(F(1,239),2)
v=F(49,128)
s=F(100264,100000)
assert s*s<F(8,25)*pi_lower
expo=sum((v**j/factorial(j) for j in range(9)),F(0))
series=sum(((-1)**j*v**j/((2*j+1)*factorial(j)) for j in range(8)),F(0))
assert s+F(7,10)*series>0
lower=expo*(s+F(7,10)*series)
assert upper<F(142673,100) and lower>F(23795,10000)
assert m*F(23795,10000)-F(142673,100)==F(97,100)
```
Observed fixed-point checksum: total=1724790262355537682794897283, u=42. All decisions use exact rational comparisons; no numerical quadrature or uncertified floating point is needed.
