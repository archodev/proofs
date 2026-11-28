# The signed Borel coefficients of Bogdanov’s extremal polynomials

**Source and exact scope.** Ilya Bogdanov, [A strange polynomial equality](https://mathoverflow.net/questions/220631/a-strange-polynomial-equality), MathOverflow 220631, October 11, 2015. The source asks to prove that the polynomial square root \(q_n\) of the nonnegative endpoint extremizer has the signed diagonal coefficients of Borel's triangle, as observed by Robert Israel and Douglas Zare in the [preceding problem and examples](https://mathoverflow.net/questions/220440/non-negative-polynomials-on-0-1-with-small-integral). For the intended extremizing polynomials the claim is fully true:
\[
q_n(x)=\frac{2P_{n+1}'(x)}{(n+1)(n+2)}
      =2^{-n}\sum_{j=0}^{\lfloor n/2\rfloor}(-1)^j B(n-j,j)x^{n-2j}.
\]
Here \(P_j\) are the Legendre polynomials and \(B(m,k)\) is the zero-based Borel triangle, OEIS [A234950](https://oeis.org/A234950).

**Two literal transcription errors.** The post's normalized Legendre sum uses weights \(2/(2j+1)\); these are the norms squared, but the minimizing weights must be their reciprocals, proportional to \(2j+1\). The literal formula already fails at \(n=2\): its value is \((P_2(x)+5)/6=(x^2+3)/4\), while the correct \(q_2\) and displayed experimental polynomial are \((5x^2-1)/4\). Also its displayed \(q_5\) omits the overall factor \(x\), which is present after taking the square root of the correctly displayed \(p_{10}\) in the predecessor answer. The intended coefficient identity and not merely these corrections is proved completely below.

**Priority.** The live official Stack Exchange API independently confirmed zero answers. The lone comment, by Dan Romik on October 11, 2015, proposes comparing explicit coefficients as a hypergeometric identity and leaves the details open. Borel-triangle literature supplies its own closed coefficient formula, but no exact identification with these extremizers was found in exact ID/title/Left To Solve searches or in the relevant OEIS entries and the cited Barry/Cai–Yan papers. The earlier thread solves the extremal integral, proposes the signed diagonal pattern on evidence, and propagates the inverted weight typo; the requested exact connection is this follow-up. No internal exact ID match before this sprint.

## 1. The normalized Legendre derivative

The Rodrigues formula shows \(P_j(1)=1\), \(P_j(-1)=(-1)^j\), \(\int_{-1}^1 P_jP_k=0\) for \(k<j\), and \(\int_{-1}^1 P_j^2=2/(2j+1)\). For the norm, integrate Rodrigues by parts \(j\) times against \(P_j\), use \(P_j^{(j)}=(2j)!/(2^jj!)\), and substitute \(x=2u-1\) in \(\int_{-1}^1(1-x^2)^j\,dx=2^{2j+1}(j!)^2/(2j+1)!\).

For every \(0\le j\le n\), integration by parts gives
\[
\int_{-1}^1 P_{n+1}' P_j=[P_{n+1}P_j]_{-1}^1-\int_{-1}^1P_{n+1}P_j'=1-(-1)^{n+1+j}.
\]
Thus the Legendre coefficient is \(2j+1\) when \(j\equiv n\pmod 2\) and zero otherwise. Evaluating at \(x=1\) sums these coefficients and gives \(P_{n+1}'(1)=(n+1)(n+2)/2\). In the degree-\(\le n\) subspace of that parity, minimizing the squared \(L^2\) norm subject to evaluation 1 at \(x=1\) gives weights proportional to the reciprocal norms squared by Cauchy–Schwarz. The unique minimizer of this subspace problem is consequently
\[
q_n=\frac{P_{n+1}'}{P_{n+1}'(1)}.
\]
Its squared norm is \(2/P_{n+1}'(1)=4/[(n+1)(n+2)]\).

Here is an independent way to see that \(q_n^2\) is the actual unique nonnegative polynomial minimizer, without assuming the parity-square reduction. By orthogonality \(P_{n+1}\) has \(n+1\) simple roots in the open interval: otherwise multiply it by the product of its interior sign-changing factors to get a nonzero fixed-sign integrand against a polynomial of degree less than \(n+1\), a contradiction. Rolle then gives \(n\) simple interior roots \(x_i\) of \(P'_{n+1}\). The interpolatory quadrature with nodes \(-1,x_1,\ldots,x_n,1\) is exact for every polynomial \(f\) of degree at most \(2n+1\). In fact divide \(f=(x^2-1)P'_{n+1}s+r\), \(\deg s\le n-1\), \(\deg r\le n+1\). The first term vanishes at all nodes and its integral is zero by integration by parts and orthogonality against \([(x^2-1)s]'\); the remainder is interpolated exactly. For \(n=0\), \(s=0\).

Interior weights are positive: the polynomial
\[
(1-x^2)\left(P'_{n+1}(x)/(x-x_i)\right)^2
\]
is nonnegative on the interval and positive at precisely node \(x_i\); exactness shows its positive integral gives that node's weight times its positive value there. Endpoint weights are equal by parity; each is half the integral of \(q_n^2\) since \(q_n^2\) takes value 1 at the two endpoints and vanishes at all interior nodes. For any nonnegative \(p\) of degree at most \(2n+1\) with \(p(\pm1)=1\), quadrature therefore gives \(\int_{-1}^1p\ge\int_{-1}^1 q_n^2\). Equality forces \(p(x_i)=0\) for every interior node, with multiplicity at least two by nonnegativity, so \(p=q_n^2\) times an affine polynomial. The endpoint values force that affine polynomial to be 1. This also handles \(n=0\).

## 2. Coefficients of the Borel diagonal

The standard zero-based formula is
\[
B(m,k)=\frac{1}{m+1}\binom{2m+2}{m-k}\binom{m+k}{k},\qquad 0\le k\le m.
\]
It agrees with the indexing of A234950 (rows \(1;\ 2,1;\ 5,6,2;\ 14,28,20,5\)); see also the formula just after (8.2) in the [quasisymmetric flag variety article](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/quasisymmetric-flag-variety-a-toric-complex-on-noncrossing-partitions/6A754C6CE470EE248AD7BFE3D8FE78E5), whose first index is one larger. A self-contained verification from the OEIS row definition uses \(C(m,s)=(m+1-s)\binom{m+s}{s}/(m+1)\) for Catalan's triangle. Setting \(A=m+k\) and \(L=m-k\), the definition \(B(m,k)=\sum_{s=k}^m\binom{s}{k}C(m,s)\) yields
\[
B(m,k)=\frac{\binom{A}{k}}{m+1}\sum_{t=0}^{L}(L+1-t)\binom{A+t}{t}
      =\frac{\binom{A}{k}}{m+1}\binom{A+L+2}{L}.
\]
The last equality is the iterated hockey stick: write \(L+1-t\) as a count of indices \(u=t,\ldots,L\), sum first over \(t\le u\), then sum over \(u\le L\).

Now expand the Rodrigues formula by the binomial theorem and differentiate once:
\[
[x^{n-2j}]\,2^n q_n(x)
=(-1)^j\frac{(2n+2-2j)!}{(n+1)(n+2)\,j!\,(n+1-j)!\,(n-2j)!}.
\]
Substituting \(m=n-j,\ k=j\) in the Borel formula gives exactly the displayed factorial ratio. Coefficients of the opposite parity vanish. This proves the intended identity for every \(n\), including \(n=0\).

## Exact replay

Independent evaluation using SymPy Legendre polynomials and the original Catalan-triangle sum for Borel entries, rather than their closed factorial expressions. Verified all coefficients, endpoint values, and integral norms through n=30; n=0..6 agree with Israel after restoring the omitted x in q_5.

```python
from fractions import Fraction as F
from math import comb
from sympy import Poly, Rational, legendre, symbols
x=symbols('x')
def borel(m,k):
    return sum(F(comb(s,k)*(m+1-s)*comb(m+s,s),m+1) for s in range(k,m+1))
for n in range(31):
    q=Poly(2*legendre(n+1,x).diff(x)/((n+1)*(n+2)),x)
    q2=q*q
    expected=sum((-1)**j*borel(n-j,j)*x**(n-2*j) for j in range(n//2+1))
    assert (Poly(expected,x)-2**n*q).is_zero
    assert q.eval(1)==1 and q.eval(-1)==(-1)**n
    assert sum(q2.nth(i)*Rational(2,i+1) for i in range(0,2*n+1,2))==Rational(4,(n+1)*(n+2))
    if n<=6: print(n,q.as_expr())
print('exact replay through n=30')
```
