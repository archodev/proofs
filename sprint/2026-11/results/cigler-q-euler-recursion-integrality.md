# Cigler’s q-recursion gives integral polynomials

**Exact source.** Johann Cigler, [A recursion which defines polynomials with integer coefficients?](https://mathoverflow.net/questions/361598/a-recursion-which-defines-polynomials-with-integer-coefficients), MathOverflow 361598, May 28, 2020. GCD is the monic polynomial GCD (the author's comment confirms this). For \([n]=1+q+\cdots+q^{n-1}\), put \(u_n=\prod_{j=1}^n\gcd([j],[n])\) and \(r_1=1\). The source asks to show that the recursively defined
\[
r_n=\sum_{\substack{d\mid n\\d>1}}\frac{(-1)^d u_n}{d\,u_{n/d}^d}r_{n/d}^d+\frac{(1-q)^{n-1}u_n}{n[n]}
\]
lies in \(\mathbb Z[q]\) for all \(n\). The following proves the complete claim. No assumptions on roots or specialization of \(q\) are needed.

**Priority.** Exact words, original identifier and topic searches including Left to Solve did not reveal a subsequent solution. The official Stack Exchange API was independently read by the parent on November 28, 2026: zero answers and only the two comments asking and confirming which GCD is intended. Classical formal Euler/Witt products are a tool, not a prior answer for this exact q-integrality question.

## 1. Identify the normalized recurrence

Work initially in \(\mathbb Q(q)\) and write \(x_n=r_n/u_n\). Set \([n]!=\prod_{j=1}^n[j]\) and \([0]!=1\). The recurrence is exactly
\[
\sum_{d\mid n}\frac{(-1)^{d-1}}{d}x_{n/d}^d=\frac{(1-q)^n}{n(1-q^n)}
\]
for \(n\ge1\), including \(x_1=1\). The left side is the coefficient of \(T^n\) in \(\log\prod_{k\ge1}(1+x_kT^k)\).

Define \(F(T)=\sum_{n\ge0}T^n/[n]!\). There is an elementary formal identity \(F(qT)=(1-(1-q)T)F(T)\): in degree \(n>0\) it follows from \((1-q^n)/[n]!=(1-q)/[n-1]!\). Take formal logarithms and compare coefficients to get
\[
[T^n]\log F=\frac{(1-q)^n}{n(1-q^n)}.
\]
Both logarithms have constant term zero, so exponentiating gives the normalized product identity
\[
\boxed{\prod_{k\ge1}(1+x_kT^k)=\sum_{n\ge0}\frac{T^n}{[n]!}}.
\]
All these formal products stabilize to finite products in each degree.

## 2. Bound the denominator in two independent ways

First prove \(A_n=[n]!x_n\in\mathbb Z[q]\) by induction. The \(T^n\) coefficient of the product is \(x_n\) plus products \(\prod_{j\in S}x_j\) over sets of distinct positive indices all below \(n\) with \(\sum_{j\in S} j=n\). Multiplying by \([n]!\) and invoking the induction hypothesis gives integral polynomials termwise, because
\[
\frac{[n]!}{\prod_{j\in S}[j]!}\in\mathbb Z[q].
\]
Indeed, \([n]!=\prod_{\ell=2}^n\Phi_\ell(q)^{\lfloor n/\ell\rfloor}\) and the exponent in the quotient is \(\lfloor n/\ell\rfloor-\sum_{j\in S}\lfloor j/\ell\rfloor\ge0\). The \(T^n\) coefficient on the right is exactly \(1/[n]!\), completing this induction. In particular this step shows there is no denominator coming from a rational integer, a fact not obtained by considering complex poles alone.

Second, the original normalized recurrence over \(\mathbb Q(q)\) shows by induction that the only possible polynomial denominators of \(x_n\) are cyclotomic factors \(\Phi_\ell\) with \(\ell>1\) and \(\ell\mid n\): the explicit inhomogeneous term has denominator \(n[n]\), and each previous index \(n/d\) divides \(n\). On the other hand, a given \(\Phi_\ell\) with \(\ell>1\) occurs once in \(\gcd([j],[n])\) iff \(\ell\) divides both \(j\) and \(n\), so
\[
u_n=\prod_{\substack{\ell\mid n\\\ell>1}}\Phi_\ell(q)^{n/\ell}.
\]
This contains the entire \(\Phi_\ell\)-part of \([n]!\) for every allowed \(\ell\). It follows that \(A_n\in\mathbb Z[q]\) is divisible over \(\mathbb Q[q]\) by \([n]!/u_n\). This divisor is monic and lies in \(\mathbb Z[q]\), so the exact quotient \(r_n=A_n/([n]!/u_n)\) belongs to \(\mathbb Z[q]\). This proves the original conjecture for all \(n\).

## 3. Two elementary further exact properties

For \(n\ge2\), the degree is exactly \(\deg u_n-1\) and the leading coefficient is \((-1)^n\). To see this, work at \(q=\infty\) with \(v=1/q\): coefficientwise \(F(T)=1+T+vT^2+O(v^2)\), since \([2]^{-1}=v+O(v^2)\) and \(1/[n]!=O(v^3)\) for \(n\ge3\). The unique Euler coordinates reduce at \(v=0\) to \(x_1=1\) and \(x_n=0\) for \(n\ge2\); this follows recursively by coefficients, which also confirms regularity there. Thus to first order \(F(T)/(1+T)=1+\sum_{n\ge2}x_nT^n+O(v^2)\). Comparing gives \(x_n=(-1)^n v+O(v^2)\) for \(n\ge2\). Multiplication by monic \(u_n\) gives the result.

At \(q=0\), \(F(T)=1/(1-T)=\prod_{i\ge0}(1+T^{2^i})\) by uniqueness of binary expansion, and \(u_n(0)=1\). In fact
\[
r_n\equiv \mathbf 1_{\{n\text{ a power of }2\}}-\mathbf 1_{\{n>1\text{ odd}\}}q\pmod{q^2}.
\]
For the linear coefficient, write \(Y_n=x_n'(0)\). Since the linear coefficient of \(1/[n]!\) is \(-(n-1)\) for \(n\ge1\), \((\partial_q\log F)|_{q=0}=-T^2/(1-T)\). The log derivative of the product is
\[
\sum_{n\ge1}\frac{Y_n T^n}{1+\mathbf 1_{\{n\text{ a power of }2\}}T^n}.
\]
Here \(Y_1=0\). In degree \(2^s\), \(s\ge1\), comparison gives \(Y_{2^s}-\sum_{i<s}Y_{2^i}=-1\), i.e. \(Y_{2^s}=-2^{s-1}\). For an even non-power of two \(n=2^sm\), \(m>1\) odd, the total contribution from all power-of-two indices \(2^i\mid n\) is the same \(Y_{2^s}-\sum_{i<s}Y_{2^i}=-1\), so \(Y_n=0\). For odd \(n>1\) this contribution is \(Y_1=0\), so \(Y_n=-1\). Finally \(u_n'(0)\) counts the factors with \(\gcd(j,n)>1\), namely \(n-\phi(n)\), and this cancels \(Y_{2^s}\) precisely when it contributes to \(r_n'\).

## 4. Independent exact replay

The following script computes the normalized source recurrence and separately the Euler product coordinates by building successive subset-sum coefficients. Their agreement, integrality, and both structural supplements are asserted.

```python
import sympy as s
q=s.Symbol('q')
N=22
quant=[s.Integer(1)]+[sum(q**i for i in range(n)) for n in range(1,N+1)]
D=[s.Integer(1)]
for n in range(1,N+1): D.append(s.expand(D[-1]*quant[n]))
U=[s.Integer(1)]
for n in range(1,N+1):
 U.append(s.prod(quant[s.gcd(j,n)] for j in range(1,n+1)))
X=[None,s.Integer(1)]
for n in range(2,N+1):
 X.append(s.cancel(((1-q)**(n-1)/quant[n]+sum((-1)**d*(n//d)*X[n//d]**d for d in s.divisors(n) if d>1))/n))
# Independent Euler expansion: distinct-index subset sum, with per-stage exact comparison.
C = {0:s.Integer(1)}
for n in range(1,N+1):
 a=s.cancel(1/D[n]-C.get(n,0))
 assert a==X[n], n
 for j in range(N-n,-1,-1):
  if j in C: C[j+n]=s.cancel(C.get(j+n,0)+a*C[j])
 R=s.Poly(s.cancel(U[n]*a),q,domain=s.ZZ)
 assert R.nth(0) == int(n&(n-1)==0)
 assert R.nth(1) == -int(n>1 and n%2)
 if n>1:
  assert R.degree()==s.degree(U[n],q)-1
  assert R.LC()==(-1)**n
 if n<=7: print(n,R.as_expr())
print('exact recurrence, Euler product, and coefficient checks through',N)
```
