# Mao–Wang: the Delannoy matrix-square rows have simple strictly negative roots

Primary open problem: Jianxi Mao and Lijie Wang, *The Narayana transformation*, arXiv:2607.01572v1 PDF p.10, Conjecture 4.1, https://arxiv.org/pdf/2607.01572v1#page=11. It separately asserts real nonpositive zeros for the row-polynomial families of A² (Eulerian) and D² (Delannoy). This note proves the entire D² clause, strengthening to simplicity and negativity. It makes no assertion about A².

Priority: TruReTuring's exact theorem coordinate https://www.trureturing.org/knowledge/node/997fdc48d2891d3ced211297127c92c4f4958f9587e15a6e8680092806ff4c2b/ and exact problem page https://the-omega-institute.github.io/trureturing-mdbook/Problems/mao-wang-2026-delannoy-square-negative-roots.html give the correct divided difference and prior, rigorously verified complex-arc interval. Their problem page explicitly leaves the real-interval sample signs/gap and full conclusion open. The short amplitude argument in §3 here supplies that missing half. For clarity the whole proof is included with attribution; the arc is not independently claimed novel. Current exact searches for 2607.01572 and Delannoy square plus negative roots, conjecture, author names, Left To Solve, SymCat, Hexagon and recent related arXiv found no exact completed resolution. Chen–Mao arXiv:2611.27395 studies stable refinements of the ordinary unsquared Delannoy row, not this matrix-square clause. August/September TP results do not imply row-rootedness. Priority caveat: targeted search, not comprehensive.

## 1. Exact divided difference

Let D(n,j) count E/N/NE paths to (n−j,j), T_n(x)=Σ_jD(n,j)x^j, G_n(x)=Σ_k(D²)(n,k)x^k, and P_n(y)=(-1)^n G_n(-y). The last-step recurrence gives
`Σ_n T_n(x)z^n=1/[1−(1+x)z−xz²]`.
Write g(z)=1/(1−z) and f(z)=z(1+z)/(1−z); this rational function has [x^j] equal to g(z)f(z)^j, so for the actual matrix-square entries, summing the product gives
`Σ_n G_n(x)z^n = g(z)Σ_j f(z)^j T_j(x) = g(z)/[1−(1+x)f(z)−x f(z)^2]`.
For nonzero u,v,y with uv=1/y, u+v+uv=1 and u≠v, substitute x=−y and z↦−z. The denominator factors as `y(f(-z)+u)(f(-z)+v)`. Partial fractions and
`g(-z)/(f(-z)+u)=1/[u(1+z)−z(1−z)]=Σ_n T_n(-u)z^n/u^(n+1)`
give, with C_n(u)=T_n(-u)/u^(n+1),
`y(v−u)P_n(y)=C_n(u)−C_n(v).`
The ordinary rows satisfy `T_n(-u)=u^(n/2) U_n((1−u)/(2√u))` for real u>0, by Chebyshev-U recurrence. Their zeros in u are positive, simple, and correspond to θ(u)=jπ/(n+1), j=1,…,n, where θ(u)=arccos((1−u)/(2√u)); the arccos argument strictly decreases from +∞ to −∞ as u runs over (0,∞).

Let a=√2−1, the positive fixed point of v=(1−u)/(1+u), and k be the number of zeros of ordinary T_n(−u) below a. There is no root exactly at a: if T_n(1−√2)=0, the Galois conjugation of Q(√2) would force T_n(1+√2)=0, impossible by positive coefficients.

## 2. Middle interval (prior arc method, proof included)

For u=−1+√2 exp(iφ), 0<φ<π, v=conj(u), and y=1/|u|² ranges strictly monotonically over (a²,a^−2). The divided difference gives `P_n(y)=−Im C_n(u)/(y Im u)`. Write the ordinary zeros as u_1,…,u_n. On the upper half-plane there is a continuous phase
`Φ(φ)=Σ_j arg(u−u_j)−(n+1)arg(u)`
for C_n(u), up to the constant sign (−1)^n. The endpoint limits of Φ are (n−k)π and −π: at the first u=a, roots below a contribute phase zero, roots above a contribute π, and u phase zero; at the other end all factors and u contribute π. Put M=n−k. By continuity we can choose increasing times attaining consecutive half-integer phase levels (M−1/2)π,(M−3/2)π,…,−π/2 in order, choosing the first subsequent hit of each strictly lower level. At these times P_n(y) has alternating strict signs, because all factors are nonzero and sinΦ alternates. Therefore P_n has M distinct sign-changing roots there, one in every intervening y interval. If M=0 this count is vacuous; when n=0 the assertion is separately trivial.

## 3. High interval (missing sign lemma)

Take a²<u<a, then a<v=(1−u)/(1+u)<1 and y=1/(uv)>a^−2. The derivative of uv=u(1−u)/(1+u) is (1−2u−u²)/(1+u)^2>0 here, so y is strictly decreasing. Moreover 0<θ(u)<θ(v)<π/2, since (1−x)/(2√x) decreases in x, with value 1 at x=a² and 0 at x=1. Thus for j=1,…,k the samples θ(u_j*)=(j−1/2)π/(n+1) lie strictly between 0 and θ(a). At these points
`C_n(u_j*)=(-1)^(j−1) (u_j*)^(−n/2−1)/sin θ(u_j*)`.
But
`|C_n(v)| ≤ v^(−n/2−1)/sin θ(v) < (u_j*)^(−n/2−1)/sin θ(u_j*)`.
This strict amplitude dominance uses both v>u and sinθ(v)>sinθ(u). Therefore C_n(u_j*)−C_n(v) alternates sign, and since y(v−u)>0 and y is injective, P_n has k−1 distinct sign-changing roots in (a^−2,∞) whenever k≥1.

## 4. Exhaustion and simplicity

If k=0 the arc already produces n distinct strictly positive roots of P_n. If k≥1, the two disjoint intervals give n−1 distinct strictly positive, sign-changing roots. Because P_n is monic of degree n (D(n,n)=1), factoring out these n−1 roots leaves a real linear polynomial. The remaining root is real. It cannot coincide with a sign-changing root, which would then have multiplicity at least two and need odd multiplicity, giving degree at least n+1. Thus all roots are simple. A nonpositive root of P_n would be a nonnegative root of G_n, impossible since all its coefficients are nonnegative and the constant positive (e.g. G_n(0) includes D(n,0)D(0,0)=1). This proves all degree-n roots of the actual G_n are real, simple, and strictly negative.


## Optional extension: weighted northeast steps

Let D_λ count paths with each NE step given any fixed real weight λ≥0. The square of this matrix has only simple strictly negative roots in every nonconstant row for all λ≥1/3. This is not an additional publicly posed problem in the source, so it is a strengthening of the same proof, not a separate count.

Replace f(z) by z(1+λz)/(1−z) and use T_{λ,n} with ordinary bivariate generating function 1/[1−(1+x)z−λxz²]. Then
`λ y(v−u)P_n(y)=C_n(u)−C_n(v)`,
where λyuv=1 and u+v+uv=1/λ. Put a=√(1+1/λ)−1 and v=(1/λ−u)/(1+u). The conjugate arc u=−1+(a+1)e^{iφ} gives y=1/(λ|u|²) in (1/[λ(a+2)²],1/[λa²]). The same argument count works unchanged when a is not an ordinary root. On the real branch with 0<u<a, v>u, uv<a², and y is strictly decreasing to 1/(λa²) (differentiate u(1/λ−u)/(1+u)). The ordinary angle now satisfies cos θ(x)=(1−x)/(2√(λx)), and Chebyshev's envelope is λ^(n/2)x^(−n/2−1)/sin θ(x). Because a≤1, uv<1 and
`sin² θ(v)−sin² θ(u)=(v−u)(1/(uv)−1)/(4λ)>0.`
Consequently any real antinode sample in the oscillation interval below a has strictly dominant u envelope, even if v>1. The number of alternating sample intervals is at least k−1 as before.

For arbitrary real λ the threshold can itself be an ordinary root, so do not use algebraic conjugation in the extension. Let k count ordinary roots strictly below a. If T_{λ,n}(−a)=0, the upper-circle phase tends to (n−k−1/2)π at the left endpoint; the threshold root contributes π/2 because u−a approaches vertically. Start with any sufficiently nearby internal point having that nonzero sine sign, then cross successive lower half-levels through −π/2, giving n−k−1 sign-changing roots. The threshold ordinary zero corresponds to phase θ(a)=(k+1)π/(n+1), so now there are k+1 real antinode samples strictly below it, giving k sign-changing roots. In either case there are ≥n−1 sign-changing positive roots, and the same real-linear remainder/positivity argument gives all simple negative zeros of G_n.

Some λ>0 genuinely fail: at λ=1/10 the n=3 square row is `(25x³+160x²+328x+210)/25`; the integer cubic's discriminant is −72300, so it has a nonreal conjugate pair. This leaves the exact threshold for λ<1/3 unclaimed.
