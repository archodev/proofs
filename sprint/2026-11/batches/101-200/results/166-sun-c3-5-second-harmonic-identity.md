# Sun C3.5 second-harmonic identity

**Primary source:** [Original problem](https://arxiv.org/html/2603.29973v3#S3).

**Verified scope:** Equation (3.9) follows from an exact rational WZ identity and analytic boundary/parameter derivative evaluation, not just numerical fit.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/166/embedded-01.py)

---

# Sun Conjecture 3.5: second harmonic numbers, −12288

**Complete independent proof, via a cotangent-valued hypergeometric family.** Exact target: [Sun, arXiv:2603.29973v3, Conjecture 3.5, equation (3.9)](https://arxiv.org/html/2603.29973v3#S3). With \(H_m^{(2)}=\sum_{j=1}^m1/j^2\), it asserts
\[
S=\sum_{n\ge0}\frac{\binom{2n}{n}^2\binom{4n}{2n}}{(-12288)^n}
\left[(28n+3)(36H_{4n}^{(2)}-9H_{2n}^{(2)}-H_n^{(2)})+\frac{12}{4n+1}\right]
=\frac{16\pi}{3\sqrt3}.
\]
The similar [Sun 2210.07238v9, Conj. 41(i), Eq. (119)](https://arxiv.org/pdf/2210.07238#page=26) has base −1024, the factor 20n+3, and different coefficients; it is not this target. Bounded search on the exact paper, C3.5, denominator, harmonic weights, Prove2Me, TruReTuring, and cotangent form found no prior exact target or family. It found the old unweighted base and the two old first-derivative Guillera families from C3.4 only; neither is used below. The related MathOverflow Q508786 link did not open in the search tool.

## Exact parametric identity

Use \(q=1/4\), \((a)_n=\prod_{j=0}^{n-1}(a+j)\); a paired ± sign denotes the product of both factors. Define
\[
 g_n(t)=\left(-\frac1{48}\right)^n
 \frac{(1/2)_n(q+3t)_n(q-3t)_n(3q+3t)_n(3q-3t)_n}
 {(1)_n(1+2t)_n(1-2t)_n(q)_n(3q)_n},\quad
 R(n,t)=28n+3-\frac{48t^2}{4n+1},\quad
 Y(t)=\sum_{n\ge0}g_n(t)R(n,t).
\]
Then, meromorphically on \(\mathbb C\),
\[
 Y(t)=\frac{16}{\pi\sqrt3}\,2\pi t\cot(2\pi t).
\]

### 1. Rational telescoping certificate

Let \(r(n,t)=g_{n+1}(t)/g_n(t)\) and \(Q(n,t)=t\,g_n(t+1)/[(t+1)g_n(t)]\), ratios taken generically. Pochhammer cancellation gives
\[
r=-\frac{(n+1/2)(n+q+3t)(n+q-3t)(n+3q+3t)(n+3q-3t)}
 {48(n+1)(n+1+2t)(n+1-2t)(n+q)(n+3q)},
\quad
Q=\frac{(n-2t)(n-2t-1)(n+q+3t)_3(n+3q+3t)_3}
 {(n+1+2t)(n+2+2t)(n+q-3t-3)_3(n+3q-3t-3)_3}.
\]
Take
\[
 W(n,t)=\frac{n(n-2t)(n-q)P(n,t)}
 {(n+1+2t)(n+q-3t-3)_3(n+3q-3t-3)_3},
\]
where
\[
 \begin{aligned}
 P(n,t)={}&9(2t+1)(4t+1)(4t+3)(144t^2+144t+41)-48(2t+1)n\\
 &-24(2t+1)(144t^2+144t+23)n^2+192(2t+1)n^3-384(2t+1)n^4.
 \end{aligned}
\]
Direct rational identity:
\[
 Q(n,t)R(n,t+1)-R(n,t)=r(n,t)W(n+1,t)-W(n,t).
\]
The identity is an exact polynomial check after clearing denominators. It was independently checked with symbolic parameters; a short executable replay appears below. Multiply by \(g_n(t)\) and sum from n=0. The bottom endpoint is \(W(0,t)=0\), and the top endpoint vanishes by the term-ratio limit \(-1/48\) and rational growth of W at fixed generic t. Thus \(tY(t+1)=(t+1)Y(t)\). The original series converges locally normally off the nonzero half-integers: the rational term recurrence tends uniformly to its limiting ratio on compact sets after sufficiently large n. At each nonzero half-integer each term has at most a simple pole, from just one of \( (1\pm2t)_n\), and multiplying the series by \(t-t_0\) gives local normal convergence by the same uniform-ratio bound for sufficiently large n. Thus the periodicity identity extends meromorphically.

### 2. Determine the entire periodic function

The function \(E(t)=\sin(2\pi t)Y(t)/t\) is entire, even, and 1-periodic. At 0 the apparent singularity is removable because \(\sin(2\pi t)/t\) is analytic, while at other half-integers the sine kills the at-most-simple pole.

Here is a growth estimate ensuring that no Fourier frequencies beyond 0 and ±1 can occur. Let \(t=x+iy\), \(0\le x\le1\), \(v=|y|\ge1\). In the product defining \(g_n(t)\) use the \(q\pm3t\) pair against \(1\pm2t\). For j≥2 the single-factor ratios are bounded by
\[
 \frac{|j+q+3t|}{|j+1+2t|}\le \frac{3(j+4)}{2(j+1)},\qquad
 \frac{|j+q-3t|}{|j+1-2t|}\le \frac{3(j+4)}{2(j-1)}.
\]
This follows by bounding the squared horizontal parts by \((j+4)^2\) above, and by \((j+1)^2\) and \((j-1)^2\) below, and comparing \(9v^2\) to \(4v^2\). For j=0,1 the same ratios have an absolute constant bound since the denominator is at least \(2v\). The products of the rational j-factors are polynomial in n by cancellation of successive integers. The remaining \(3q\pm3t\) pair is bounded by \((j+4+3v)^2\); its two fixed denominator factors satisfy \((j+q)(j+3q)\ge(3/16)(j+1)^2\). Finally, \((1/2)_n/(1)_n\le1\). Multiplying by \(48^{-n}\) gives
\[
 |g_n(t)|\le C(n+1)^M\,4^{-n}
       \left(\frac{(4+3v)_n}{n!}\right)^2
\]
for absolute C,M, since \((9/4)(16/3)/48=1/4\). The bound \(|R(n,t)|\le C(n+1)(1+v^2)\) and absorption of the fixed polynomial in n into the exponential ratio \((36/25)^n\) reduce the sum to
\[
 |Y(x+iy)|\le C(1+v^2)\sum_{n\ge0}
   \left[\left(\frac35\right)^n\frac{(4+3v)_n}{n!}\right]^2
 \le C(1+v^2)(5/2)^{8+6v}.
\]
Here the sum of squares is at most the square of the sum, evaluated by the binomial series. Since \(6\log(5/2)<6<2\pi\), \(E\) has strip growth strictly below \(e^{4\pi v}\), allowing a fixed polynomial factor. By periodicity and horizontal contour shift, its coefficient \(\int_0^1 E(x)e^{-2\pi ikx}\,dx\) can be computed on the segment at any imaginary height. For k≥2 shift to \(-i\infty\); for k≤−2 shift to \(+i\infty\). The bound makes these coefficients zero. Fourier uniqueness and evenness give \(E(t)=A+B\cos(2\pi t)\).

At \(t=1/4\), the parameter \(3q-3t\) and \(R(0,t)\) both vanish, so \(Y(1/4)=0\); hence \(A=0\). At \(t=1/12\), the parameter \(q-3t\) vanishes, so \(Y(1/12)=R(0,1/12)=8/3\). It follows that \(Y(t)=B t\cot(2\pi t)\) with \(B=32/\sqrt3\). This also proves the known unweighted base \(Y(0)=16/(\pi\sqrt3)\) without importing it.

### 3. Extract the exact second-order coefficient

At zero, \(g_n(0)=\binom{2n}{n}^2\binom{4n}{2n}/(-12288)^n\), by grouping factors of \((4n)!\) in four residue classes. Its relative coefficient of \(t^2\), obtained by multiplying the factors paired in ±t, is
\[
 -9\sum_{j=0}^{n-1}\left(\frac1{(j+q)^2}+\frac1{(j+3q)^2}\right)+4H_n^{(2)}
 =-4(36H_{4n}^{(2)}-9H_{2n}^{(2)}-H_n^{(2)}).
\]
The coefficient of \(t^2\) in \(R(n,t)\) is \(-48/(4n+1)\). Normal convergence at zero yields \([t^2]Y(t)=-4S\). But the displayed cotangent evaluation gives \([t^2]Y(t)=-[16/(\pi\sqrt3)]\,4\pi^2/3\). Thus \(S=16\pi/(3\sqrt3)\), exactly (3.9).

## Exact certificate replay (Python + SymPy)

~~~python
import sympy as s
n,t=s.symbols("n t")
q=s.Rational(1,4)
r=-(n+2*q)*s.prod(n+c+j*3*t for c in (q,3*q) for j in (-1,1))
r/=48*(n+1)*(n+1+2*t)*(n+1-2*t)*(n+q)*(n+3*q)
h=s.prod(s.rf(n+c-3*t-3,3) for c in (q,3*q))*(n+1+2*t)
Q=(n-2*t)*(n-2*t-1)*s.prod(s.rf(n+c+3*t,3) for c in (q,3*q))
Q/=h*(n+2+2*t)
P=(2*t+1)*(9*(4*t+1)*(4*t+3)*(144*t*t+144*t+41)-48*n
             -24*(144*t*t+144*t+23)*n*n+192*n**3-384*n**4)
W=n*(n-2*t)*(n-q)*P/h
R=28*n+3-48*t*t/(4*n+1)
assert s.cancel(Q*R.subs(t,t+1)-R-r*W.subs(n,n+1)+W)==0
~~~

**Priority follow-up:** A search-result-specific URL for [Sun's MathOverflow Q508786](https://mathoverflow.net/questions/508786/conjectural-series-arising-from-ramanujans-series-for-1-pi?noredirect=1) was accessible. It concerns higher derivatives of a few other Ramanujan series and a broad existence conjecture, not C3.5's second-order harmonic sum or the cotangent family above.

The exact replay passed with SymPy using factor in place of cancel in the final assertion; factor was faster (roughly six seconds wall time).
