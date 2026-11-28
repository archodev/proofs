# The reciprocal-digit threshold correction need not be bounded or converge

**Status: complete negative answer to the conjecture and final question in MO508309.** A monic integer polynomial with positive reciprocal coefficients produces corrections tending to infinity along one parity and equal to zero along the other (for \(m=1\)). A separate cubic example shows that even bounded corrections can oscillate, with the two eventual values exactly \(2\) and \(12\). This is one source bundle.

Primary: [John C, The digits of \(1/P(n)\) in base \(n+m\), MO508309](https://mathoverflow.net/questions/508309/the-digits-of-frac1pn-in-base-nm), February 19, 2026, revised March 2. Write
\[
a_k=[z^k]\frac1{P(z^{-1}-m)}
\]
for a monic integer polynomial \(P\). If the coefficients are eventually positive, define \(i_k\) to be the least integer such that for all integer \(n\ge a_{k+1}+i_k\), the \(k\)-th base-\((n+m)\) digit of \(1/P(n)\) equals \(a_k\). The main conjecture claims a finite limit, and the last question explicitly asks for boundedness and convergence. The current primary displays no answers. Targeted exact-title/ID searches including Left to Solve, Halmos and TruReTuring found no exact prior proof or counterexample, and the corpus's sole ID match was the live controller routing this exact attempt. Some additional comments are collapsed on the primary; no exhaustive priority claim is made.

## Exact digit identity

For an integer base \(b=n+m\) in the range of convergence of the reciprocal series, set
\[
T_k(b)=\sum_{r\ge1}\frac{a_{k+r}}{b^r}.
\]
The ordinary canonical digit of a nonnegative number \(v\) is the remainder of \(\lfloor b^k v\rfloor\) modulo \(b\). The series with reciprocal polynomial has integer coefficients, so the contributions through \(k-1\) in \(b^k/P(n)\) are all integer multiples of \(b\). Therefore the digit is exactly
\[
d_k(n)=(a_k+\lfloor T_k(b)\rfloor)\bmod b. \tag{1}
\]
In particular, if \(b>a_k\) and \(0\le T_k(b)<1\), equality holds. Also equality is impossible when \(b\le a_k\) because of the digit range. For these examples the tails are positive and strictly decreasing as functions of \(b\) in their convergence region.

## Unbounded example, exact eventual thresholds

Fix any integer \(m\ge1\), and put \(s=X+m\) in
\[
P(X)=(s^2-24)(s^3-s^2-20s+24).
\]
This is monic of degree five. The cubic has distinct real roots \(\lambda_1,\lambda_2,\lambda_3\) in \((-\sqrt{24},-4),(1,2),(4,\sqrt{24})\), respectively, by sign checks at the endpoints. Hence \(P(n)>0\) for all \(n\ge1\): at \(s=2,3,4\) the quadratic and the cubic are both negative, and at all \(s\ge5\) both are positive. (For \(m\) large some starting values are skipped.)

Put \(a_{t+5}=c_t\) where the generating function of \(c_t\) is
\[
C(z)=\frac1{(1-24z^2)(1-z-20z^2+24z^3)}.
\]
Indeed \(P(z^{-1}-m)=z^{-5}/C(z)\). Define \(D(t)=\prod_{j=1}^3(1-\lambda_j^2 t)\). Writing the cubic denominator factor as \(1-20z^2-z(1-24z^2)\) and multiplying by its partner with \(z\mapsto-z\) gives the exact decomposition
\[
C(z)=\frac{1-20z^2}{(1-24z^2)D(z^2)}+\frac{z}{D(z^2)}.
\]
The coefficients of \(1/D(t)\) are strictly positive: each factor expands geometrically in a positive real number \(\lambda_j^2\). The coefficients of \((1-20t)/(1-24t)=1+4t/(1-24t)\) are also positive. Thus every \(c_t>0\) (and is an integer directly from the original denominator), satisfying the source hypothesis.

Let \(L=\max_j|\lambda_j|<\sqrt{24}\). Then
\[
c_{2h+1}\le \binom{h+2}{2}L^{2h}=o(24^h),
\qquad
4\cdot24^{h-1}\le c_{2h}\le C_0 24^h\quad(h\ge1)
\]
for some fixed \(C_0\). The lower bound comes from the constant term of \(1/D\); the upper bound follows by convolution with \((1-20t)/(1-24t)\) and by \(\sum_{h\ge0} [t^h](1/D(t))\,24^{-h}=1/D(1/24)<\infty\).

Already the digit range disproves boundedness: on \(k=5+2h\), \(a_k\) grows like \(24^h\), and \(a_{k+1}=o(a_k)\), so the success threshold in \(n\) must be at least \(a_k+1-m\). Thus
\[
i_k\ge a_k-a_{k+1}+1-m\longrightarrow+\infty.
\]
Here is why the exact eventual offsets are
\[
i_k=
\begin{cases}
 a_k-a_{k+1}+1-m,&k=5+2h,\\
 1-m,&k=6+2h .
\end{cases}
\tag{2}
\]
Let \(\rho=\sqrt{24}\). The growth bounds above give fixed constants bounding \(a_j\) above by a constant times \(\rho^{j-5}\) for all \(j\ge5\), and bounding it below by a positive constant times \(\rho^{j-5}\) when \(j=5+2h\). If \(k=5+2h\), at \(b=a_k+1\) the first tail term is \(a_{k+1}/b=o(1)\) and the sum for \(r\ge2\) is \(O(a_k/b^2)=o(1)\) by the geometric bound. Hence this and all larger bases succeed, while \(b=a_k\) is impossible; the least success threshold is \(b=a_k+1\).

If \(k=6+2h\), put \(A=a_{k+1}\) and \(B=a_{k+2}\). Now \(a_k=o(A), B=o(A)\), and the later tail \(r\ge3\) is \(O(A/b^3)\). At \(b=A\) the tail is \(1+o(1)>1\), hence is in \((1,2)\) eventually, and by (1) the digit is \(a_k+1<b\), not \(a_k\). At \(b=A+1\) the tail satisfies
\[
T_k(b)-1=-1/b+B/b^2+O(A/b^3)<0
\]
eventually. This and all larger bases succeed. Subtract \(m\) from the two base thresholds to give (2). In particular for \(m=1\), one sequence of offsets tends to infinity and the other is eventually zero.

## Bounded but nonconvergent alternative

For comparison take \(m=1\) and the simpler eventual polynomial \(P(X)=(X-4)(X+6)(X-1)\), which is positive for \(X\ge5\) (only that eventual range is used). Then
\[
a_{t+3}=[z^t]\frac1{(1-25z^2)(1-2z)}=:u_t,\qquad
u_{2h+1}=2u_{2h},\quad u_{2h+2}=25u_{2h}+2^{2h+2}.
\]
Thus consecutive ratios are between \(2\) and \(15\), alternate between exactly \(2\) and asymptotically \(25/2\), and all coefficients are positive. Put \(A=a_{k+1}\), \(B=a_{k+2}\). For bounded integer \(j\), at \(b=A+j\) the geometric tail \(r\ge3\) is \(O(A/b^3)\), uniformly. Therefore
\[
\frac{b^2}{A}(T_k(b)-1)=B/A-j+O(A^{-1}).
\]
At either decisive neighboring base below the threshold, \(1<T_k<2\) and \(a_k+1<b\) eventually, so by (1) the digit differs from \(a_k\). When \(k\) is odd, \(B/A\to25/2\); bases \(A+12,A+13\) fail and succeed respectively, so \(i_k=12\). When \(k\) is even, \(B/A=2\) exactly and \(a_{k+3}\ge25A\). At \(b=A+2\),
\[
b^2(T_k(b)-1)\ge -4+25A/(A+2)>0.
\]
At \(b=A+3\) the asymptotic expression is negative, so \(i_k=2\). This gives a genuinely bounded nonconvergent example in addition to the unbounded counterexample.

## Independent exact digit sanity check

This is supplemental (the proof above is asymptotic and exact). The code checks the asserted last failing and first successful bases in representative ranges by modular integer division, without evaluating any real power series.

```python
def series(q,n):
    c=[1]
    for m in range(1,n+1):
        c.append(-sum(q[j]*c[m-j] for j in range(1,min(m,len(q)-1)+1)))
    return c
def digit(b,k,p):
    # divide b^k by P, once only the residue modulo bP is retained.
    return pow(b,k,b*p)//p
c=series([1,-1,-44,48,480,-576],201)
P=lambda b:(b*b-24)*(b**3-b*b-20*b+24)
for k in range(100,200):
    a,A=c[k-5],c[k-4]
    b=max(A,a)+1
    assert digit(b,k,P(b))==a
    assert digit(b-1,k,P(b-1))!=a
c=series([1,-2,-25,50],101)
P=lambda b:(b-5)*(b+5)*(b-2)
for k in range(20,100):
    a,A=c[k-3],c[k-2]
    b=A+(3 if k%2==0 else 13)
    assert digit(b,k,P(b))==a
    assert digit(b-1,k,P(b-1))!=a
print('exact checks passed')
```
