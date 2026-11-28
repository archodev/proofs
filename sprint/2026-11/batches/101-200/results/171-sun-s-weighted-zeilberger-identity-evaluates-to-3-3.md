# Sun's weighted Zeilberger identity evaluates to 3ζ(3)

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S3).

**Verified scope:** Conjecture 3.8 equation (3.12), exact first-harmonic weight with audited normalization and boundary integral.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/171/embedded-01.py)

---

# Sun 2603.29973v3 Conjecture 3.8: complete elementary WZ proof

Status: proved, with a rational certificate and elementary evaluation of the opposite boundary. Source: [Various conjectural series identities, v3, §3, Eq. (3.12)](https://arxiv.org/html/2603.29973v3#S3); the exact statement also appeared as item (1) in [Sun’s January 30 MathOverflow post](https://mathoverflow.net/questions/507600/three-new-conjectural-series-involving-harmonic-numbers).

With H_0=0, the claimed identity is
\[
\sum_{j=1}^\infty\frac{(21j-8)(2H_{3j-1}-H_{j-1})-\frac{4(27j-11)}{3(3j-1)}}{j^3\binom{2j}{j}^3}
=3\zeta(3).
\]

## Proof

For n,k≥0 put X=n+k+1, U=2n+k+2 and P=3n+2k+2. Define
\[
F(n,k)=\frac{(n!)^4}{(2n)!}\left(\frac{(n+k)!}{(2n+k+1)!}\right)^2,\qquad
L=2H_{P-1}+\frac1P+H_n-2H_{X-1},
\]
\[
q=1+\frac{X^2(2k+5n+5)}{(4n+2)U^2},
\]
\[
Q=-\frac{X(2k+5n+5)(2k^2+9kn+7k+9n^2+14n+5)}
 {2(2n+1)U^2P(P+1)}.
\]
Write \(\mathcal F=FL\), \(\mathcal G=F(qL+Q)\). Then
\[
\mathcal F(n+1,k)-\mathcal F(n,k)=\mathcal G(n,k+1)-\mathcal G(n,k).
\]
Indeed, abbreviate \(r=F(n,k+1)/F(n,k)=X^2/U^2\), \(s=F(n+1,k)/F(n,k)=(n+1)^3X^2/[2(2n+1)U^2(U+1)^2]\). The harmonic differences are
\[
d_k=1/P+2/(P+1)+1/(P+2)-2/X,\qquad
d_n=d_k+1/(P+2)+1/(P+3)+1/(n+1).
\]
The needed rational identities, obtained by clearing denominators, are
\[
s-1=rq(n,k+1)-q(n,k),\quad
s d_n-rq(n,k+1)d_k=rQ(n,k+1)-Q(n,k).
\]
They are valid also at n=k=0. The exact symbolic replay below provides a compact way to verify the polynomial arithmetic.

For each fixed n, \(F(n,k)=O_n(k^{-2n-2})\), \(q=O_n(k)\), \(Q=O_n(1)\), and \(L=O_n(\log(k+2))\), so \(\mathcal G(n,k)\to0\) as \(k\to\infty\). Also
\[
F(n,k)=\binom{2n}{n}^{-1}B(n+k+1,n+1)^2
\le \binom{2n}{n}^{-1}(n+k+1)^{-2}.
\]
Since \(|L|=O(\log(n+k+2))\) uniformly and \(\sum_{m\ge1}\log(m+1)/m^2<\infty\), one has \(\sum_{k\ge0}|\mathcal F(n,k)|=O(\binom{2n}{n}^{-1})\to0\). Each boundary series is absolutely convergent (the n-boundary additionally has q(n,0) and Q(n,0) uniformly bounded). Summing the displayed WZ identity on a finite rectangle, taking its k-length to infinity first and then its n-height, gives \(\sum_{n\ge0}\mathcal G(n,0)=\sum_{k\ge0}\mathcal F(0,k)\).

On the n-sum boundary use
\[
F(n,0)=\frac{(2n+1)(n!)^6}{((2n+1)!)^3},\quad q(n,0)=\frac{21n+13}{8(2n+1)},\quad
Q(n,0)=-\frac{5(9n+5)}{24(2n+1)(3n+2)}.
\]
There \(L=2H_{3n+2}-H_n-1/(3n+2)\); substituting these three formulas and setting \(j=n+1\) gives exactly the conjectured summand.

On the other boundary put \(m=k+1\). The summand is
\[
\mathcal F(0,k)=\frac{2(H_{2m}-H_m)+3/(2m)}{m^2}.
\]
For an elementary evaluation let \(D=\sum_{m,i\ge1}1/(mi(m+i))\). Expanding two logarithms, then substituting \(y=1-x\) and using the geometric series gives
\[
D=\int_0^1\frac{\log^2(1-x)}x\,dx=\int_0^1\frac{\log^2 y}{1-y}\,dy=2\zeta(3).
\]
All expansions are nonnegative. Grouping \(D\) by \(m+i\) shows \(\sum_{m\ge1}H_m/m^2=\zeta(3)+D/2=2\zeta(3)\). By partial fractions and symmetry,
\[
\sum_{m\ge1}\frac{H_{2m}-H_m}{m^2}
=\sum_{m\ge1}\sum_{i=1}^m\!\left(\frac1{i m^2}-\frac1{mi(m+i)}\right)
=2\zeta(3)-\frac{D}{2}-\frac{\zeta(3)}4
=\frac34\zeta(3).
\]
Therefore the k-boundary sum is \(2(3\zeta(3)/4)+3\zeta(3)/2=3\zeta(3)\), as required.

## Exact replay (Python + SymPy)

~~~python
from sympy import symbols, cancel, binomial, factorial
n,k=symbols('n k', integer=True, nonnegative=True)
X,U,P=n+k+1,2*n+k+2,3*n+2*k+2
r=X**2/U**2
s=(n+1)**3*X**2/(2*(2*n+1)*U**2*(U+1)**2)
q=1+r*(2*k+5*n+5)/(4*n+2)
Q=-X*(2*k+5*n+5)*(2*k**2+9*k*n+7*k+9*n**2+14*n+5)/(2*(2*n+1)*U**2*P*(P+1))
dk=1/P+2/(P+1)+1/(P+2)-2/X
dn=dk+1/(P+2)+1/(P+3)+1/(n+1)
assert cancel(s-1-r*q.subs(k,k+1)+q)==0
assert cancel(s*dn-r*q.subs(k,k+1)*dk-r*Q.subs(k,k+1)+Q)==0
assert cancel((2*n+1)*q.subs(k,0)-(21*n+13)/8)==0
assert cancel(8*(2*n+1)*(Q.subs(k,0)-q.subs(k,0)/(3*n+2))+4*(27*n+16)/(3*(3*n+2)))==0
print("Both WZ rational identities and both boundary coefficients verified")
~~~

## Discovery and bounded priority check

A slope enumeration of the published WZ-seed catalogue identified [Au’s Seed3](https://arxiv.org/html/2602.08721v4#S2.SS1), obtained by duplication in Dougall’s very-well-poised 5F4. In its arguments (a,b,d,k_inner), use (−n−t,−n,−n−t,k+2n+1) and remove common sine factors by reflection before specializing. At t=0 the 3n+2k gamma factors cancel against the linear factor, giving F above; the logarithmic derivative is L. The rational first-order WZ mate Q was then reconstructed by solving for a degree-four numerator over \(U^2P(P+1)\). The displayed proof only uses finite rational identities and does not require the parameterized seed theorem or an analytic differentiation under an infinite sum.

Exact author/title, (3.12), distinguishing summand coefficients, and MathOverflow lookups did not locate a previous proof of this weighted series. The MathOverflow post has zero answers and one non-proving comment; its other two items are different series. [Zeilberger’s base series](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/pun.pdf), [Hessami Pilehrood–Hessami Pilehrood's Eq. (28)](https://arxiv.org/abs/1104.3659), and [Hou–Sun Theorem 1.9 / Remark 1.7](https://arxiv.org/html/2604.15172#S1) do not give the displayed weighting directly; the last specifically cites a distinct Au identity weighted by \(H_{2j-1}-H_{j-1}\) instead of \(2H_{3j-1}-H_{j-1}\). Hou–Sun actually use the same unperturbed factorial kernel in their proof of Theorem 1.9 (§3), but differentiate along the row index, unlike the transverse deformation producing the \(H_{3j-1}\) terms here. Generic WZ method and Seed3 are published prior ingredients, not a claim of novelty for the seed. The priority check is bounded, not an exhaustive literature guarantee.
