# Exact prefixes of residual continued fractions

**Primary source:** [original statement](https://arxiv.org/html/2607.04077v1#S4.SS2).

**Scope:** Conj. 4.1: exact initial residual-CF coefficients, including the exceptional small index, and eventual quasipolynomiality at each fixed depth; not unrestricted closed formulas for the full expansion. Same note gives explicit floors for linked Open Problem 1.

**Replay:** [011-proof-block-1.py](../replay/011-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

Source: David Victor Feldman, [arXiv:2607.04077v1 §4.2](https://arxiv.org/html/2607.04077v1#S4.SS2) and [§6.3 Open Problem 1](https://arxiv.org/html/2607.04077v1#S6.SS3). The paper calls (11) a *formal* continued fraction but also asks in Open Problem 1 to establish actual floors, especially the first two at the smallest positive Pell index. Focused searches found the [MathDB problem entry](https://mathdb.com/p/375794/quasi-polynomial-continued-fraction-conjecture-for-g-n-sqrt) with no posted solution. Separately, [Qian Hu’s 2026 dissertation, Certain Hidden Stabilities of Continued Fraction Arithmetic](https://scholars.unh.edu/dissertation/2988/) establishes the general rational-Laurent-series machinery for eventual quasi-polynomiality and the matching of numerical digits; Feldman is listed as first advisor and his v1 §4 and references do not cite the thesis. The thesis PDF was inaccessible (HTTP 403 from its linked download), and searches did not determine whether it includes this exact ζ(3) residual example, the exact displayed coefficients, or the sharp small-N threshold. Attribute the general mechanism to this prior work; the exact finite prefix proof in §§1–2 is independently derived and an exact prior for it was not located. This is not a priority determination.

## Result and scope

For integer N≥0 let `R_N=Σ_{j=N+1}^∞ j^(−3)`, `g(N)=sqrt(R_N/2)` and `Q=2N+1`. The ordinary simple continued fraction is:

* For all N≥2: `[0; Q, 2Q, floor(6Q/19), ...]`, exactly as displayed in (11).
* N=1: `[0; 3, 6, 1, ...]`. The displayed formula gives a third quotient 0 here, which cannot be a noninitial simple continued-fraction quotient. Thus the literal assertion for **all positive integers** would be false. An exact minimally corrected formula is `a3=max(1,floor((12N+6)/19))` for every positive integer N; the first two formulas need no correction there.
* If N=0 is allowed by the empty-sum convention, the prefix is `[0; 1, 3, 2, ...]`; it is not part of a 1/N formal asymptotic or the positive Pell-index assertion. All positive Pell indices `N_k≥3` satisfy both (12) and the displayed third term, in particular the previously unproved smallest k=1. No Lean code was modified or claimed verified.
* The eventual quasi-polynomial periods of the displayed positive-index terms are exactly 1, 1, 19. In addition, for **each fixed depth j**, the actual j-th partial quotient is an eventual quasi-polynomial in N. This proves the natural asymptotic meaning of the omitted-tail wording. The source quotes no specific subsequent periods or formulas; we assert neither a uniform threshold at all depths, nor a single common period.

## 1. Centered exact integral bounds

By integrating each elementary gamma integral and summing nonnegative terms,
`g(N)^2 = (1/4)∫_0^∞ t² exp(−(N+1)t)/(1−exp(−t)) dt = ∫_0^∞ u exp(−Qu) (u/sinh u) du`.
Define
`L(Q)=Q^(−2)−Q^(−4)+(7/3)Q^(−6)−(31/3)Q^(−8)`
and `U(Q)=L(Q)+(381/5)Q^(−10)`.
Then `L(Q)<g(N)^2<U(Q)` for Q>0. To prove it without an asymptotic remainder assumption, put z=u² and write `A(z)=sinh(u)/u=Σ_{j≥0} z^j/(2j+1)!`. Let
`P3(z)=1−z/6+7z²/360−31z³/15120`,
`P4(z)=P3(z)+127z⁴/604800`.
The coefficients of `A P3` and `A P4` through their indicated Taylor degrees equal those of 1 by multiplication. For j≥4, in the coefficient of `A P3` pair the first positive term with the next negative one, and the third positive with the fourth negative. The ratios of negative magnitude to positive are respectively `(2j+1)(2j)/6` and `31(2j−3)(2j−4)/294`, both greater than 1. Thus every higher coefficient is negative. For j≥5 in `A P4` the term with factor 7/360 dominates the negative term with factor −1/6, at ratio `7(2j−1)(2j−2)/60>1`; the term with factor 127/604800 dominates that with −31/15120, at ratio `127(2j−5)(2j−6)/1240>1`; the first term is positive. All these higher coefficients are positive. Hence `P3(z)<1/A(z)<P4(z)` for z>0. Integrating termwise the two finite polynomials against `u exp(−Qu)` yields L and U with strict inequalities.

## 2. Exact rational cylinders and the small cases

For positive integers A,B and w>0 define
`C(A,B;w)=(Bw+1)/((AB+1)w+A)`.
This is positive and strictly decreasing in w (its derivative has numerator −1). A real in the open interval `(C(A,B;k+1),C(A,B;k))` with integer k≥1 has first four simple quotients `[0;A,B,k]`, because it is `[0;A,B,w]` with `k<w<k+1`, w>1. Put `C_Q(w)=C(Q,2Q;w)`.

For Q≥20 the nested bounds
`C_Q((6Q+1)/19)^2 < L(Q) < g(N)^2 < U(Q) < C_Q(6Q/19)^2`
follow by squaring and clearing positive denominators. For explicit algebra, the numerator of `C_Q(6Q/19)^2-U(Q)` is
`A(Q)=10695Q⁶−93467Q⁴−588925Q²−714375`
over `15Q^10(12Q²+25)^2`.
The numerator of `L(Q)-C_Q((6Q+1)/19)^2` is
`B(Q)=114Q⁷−2120Q⁶−770Q⁵−14324Q⁴−3494Q³−19492Q²−1550Q−31`
over `3Q^8(12Q³+2Q²+25Q+1)^2`.
The functions `A(Q)/Q⁶` and `B(Q)/Q⁶` are increasing for Q>0, from their displayed coefficients. Positivity in the needed range follows already from `A(5)=93255000>0` and `B(20)=5448380169>0`. This places the exact third complete quotient w in `(6Q/19,(6Q+1)/19)`; because Q is an integer this open interval crosses no integer. Its floor is the advertised one.

For odd Q=5,7,…,19 the same L,U are strong enough when compared directly to the floor cylinder, rather than to a width of 1/19. For N=1,0 transfer the Q=5 bound by the exact shifts `g(1)^2=g(2)^2+1/16`, `g(0)^2=g(2)^2+9/16`. The following entirely rational checker reproduces the remaining inequalities.

```python
from fractions import Fraction as F
def L(q):
    return F(1,q**2)-F(1,q**4)+F(7,3*q**6)-F(31,3*q**8)
def U(q):
    return L(q)+F(381,5*q**10)
def C(a,b,w):
    return (b*F(w)+1)/((a*b+1)*F(w)+a)
for q in range(5,20,2):
    k=6*q//19
    assert C(q,2*q,k+1)**2 < L(q) < U(q) < C(q,2*q,k)**2
for a,b,k,h in [(3,6,1,F(1,16)),(1,3,2,F(9,16))]:
    assert C(a,b,k+1)**2 < h+L(5) < h+U(5) < C(a,b,k)**2
print("All 10 exact cylinders verified")
```

A period of 19 is immediate from `a3(N)=floor((12N+6)/19)`, whose restriction to each residue class is affine with slope 12/19. If p is any positive integer eventual quasi-period, then each constituent polynomial must likewise be affine with that slope (the difference from (12/19)N stays bounded on its unbounded progression). The difference across an increment p must be the integer 12p/19, and therefore 19 divides p. The first and second terms are polynomials, of period one.

## 3. What the formal ellipsis can assert (compare Hu’s prior general theorem)

The centered integral has a full all-orders expansion in Q^(−1), with rational coefficients: truncating the even Taylor series of `u/sinh u` near zero gives a Taylor error of controlled order there, and the rest of the Laplace integral is exponentially small for each fixed positive cutoff. Thus the formal coefficient of Q^(−2k−2) is `(2k+1)! [u^(2k)] (u/sinh u)`. This formal series for g² cannot converge at any nonzero Q^(−1): the Taylor series of u/sinh u has radius exactly π (its closest poles are ±iπ), so along some even-index subsequence its coefficient roots are bounded away from zero and multiplication by (2k+1)! gives unbounded roots. Therefore the formal Laurent series for g itself is not in Q(Q)=Q(N), since otherwise its square would be a rational function and its Laurent series at infinity would converge in some punctured neighborhood. Taking the positive square root in the actual asymptotic gives a full rational Laurent series for g, by the ordinary expansion of sqrt about 1 after factoring Q^(−2).

Now induct on fixed depth. On each current congruence class, the actual complete quotient has a full rational asymptotic Laurent expansion, and its formal series is nonrational. Take its polynomial part P(N), with rational coefficients. Refine into residues modulo a common multiple of the existing modulus and the denominators of the coefficients of P; then P(N) has a fixed fractional part θ in each refined residue class, because P(N+p)−P(N) is integer there. Its negative-degree tail has a first nonzero term (nonrationality), which fixes its sign for sufficiently large N on that class. If θ≠0, the exact floor is eventually P−θ. If θ=0, the exact floor is eventually P or P−1 as the tail is positive or negative. Thus the digit is an eventual polynomial on every refined class. Subtract it and invert to obtain the next complete quotient; the formal Laurent series exists because the subtracted series never vanishes identically, and is still nonrational because subtraction of a rational polynomial and inversion are reversible transformations over Q(N). These two operations also preserve the actual full asymptotic expansion on the progression. There are only finitely many classes at each stage, so taking the maximum of their thresholds proves the claimed depth-by-depth quasi-polynomiality.

This is a self-contained specialization of the general mechanism for rational-coefficient, nonrational-as-a-function Laurent expansions with true all-orders remainders, already established generally by Hu. It does not automatically prescribe a uniform threshold as the depth tends to infinity; the exact displayed prefix above does have a sharp threshold.
