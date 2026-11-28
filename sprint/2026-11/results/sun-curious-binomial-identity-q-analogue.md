# A mixed-base q-analogue of Sun's curious two-sum identity

**Source.** Zhi-Wei Sun, [For q-analogues of a known curious identity](https://mathoverflow.net/questions/303514/for-q-analogues-of-a-known-curious-identity), MO303514, June 24, 2018, asks for a q-analogue of
\[
(x+m+1)\sum_{i=0}^m(-1)^i\binom{x+y+i}{m-i}\binom{y+2i}{i}
-\sum_{i=0}^m\binom{x+i}{m-i}(-4)^i
=(x-m)\binom{x}{m}.
\]
The defining feature is that the first, explicitly \(y\)-dependent sum is in fact independent of \(y\). This note gives genuine finite q-deformations of *both* sums, and proves the full three-term identity and the preserved independence of the first sum. It is a mixed-base and regrouped analogue, not a claim that simply replacing both binomial coefficients by plain Gaussians and adding a monomial weight would work.

**Priority.** Live official Stack Exchange API confirmed zero posted answers and just the three original comments about the apparent typo/independence and reaction. Exact ID/title/Left To Solve searches and general searches for the exact 2002 curious identity turned up only the classical derivations; internal exact ID was absent. Guo's [On Jensen's and related combinatorial identities, equations (13), (26)](https://pefmath.etf.bg.ac.rs/vol5num2/AADM-Vol5-No2-201-211.pdf) calls a Hou–Zeng formula a q-analogue of “Sun's identity”, but its displayed equation (13) is a different Munarini/Simons-type identity, not the two sums above. Hou–Zeng's [A q-Analog of Dual Sequences with Applications](https://arxiv.org/abs/math/0501186) likewise concerns other Sun identities. [Callan's paper](https://arxiv.org/abs/math/0401216) includes the relevant original classical identity and proof, not this q-extension. This is an exact-source screen, not an absolute claim about all literature.

## Statement

Use \((a;q)_s=\prod_{u=0}^{s-1}(1-aq^u)\), \([a]_q=(1-q^a)/(1-q)\), and generalized Gaussian coefficients
\(\begin{bmatrix}x\\r\end{bmatrix}_q=(q^{x-r+1};q)_r/(q;q)_r\).
Write \(X=q^x,\ Y=q^y\), which can alternatively be treated as independent indeterminates, and set
\[
\Gamma_r(X)=q^{\binom r2}\begin{bmatrix}x\\r\end{bmatrix}_q
           =\frac{\prod_{u=0}^{r-1}(q^u-X)}{(q;q)_r},
\qquad P_\ell(X)=(-Xq;q)_\ell .
\]
The two *separately defined* finite sums for \(m\ge0\) are
\[
\begin{aligned}
A_m(X,Y)&=\sum_{\ell=0}^m\Gamma_{m-\ell}(X)
 \sum_{i=0}^{\ell}
 \frac{(-1)^i q^{(\ell-i)(\ell-i+1)} P_\ell(X)
                   (Yq^{2i-\ell+1};q)_\ell}
      {(q^2;q^2)_i(q^2;q^2)_{\ell-i}},\\
B_m(X)&=\sum_{\ell=0}^m\Gamma_{m-\ell}(X)P_\ell(X)
 \sum_{j=0}^{\lfloor\ell/2\rfloor}
      \binom{\ell-j}{j}(-[2]_q)^{\ell-2j}(-q)^j .
\end{aligned}
\]
Then \(A_m(X,Y)\) is independent of \(Y\) and
\[
\boxed{\quad
[x+m+1]_q A_m(X,Y)-X B_m(X)
=q^{\binom{m+1}{2}}[x-m]_q\begin{bmatrix}x\\m\end{bmatrix}_q.
\quad}
\]
All terms are explicit rational functions in \(q,X,Y\). After evaluation, for any nonnegative integer \(x\) the entire \(A_m,B_m\) are polynomials in \(q\). The Gaussian in \(\Gamma\) is in base \(q\); the inner alternating difference in \(A\) is in base \(q^2\).

## 1. The finite first sum loses its parameter \(Y\)

For a fixed \(\ell\), expand \((Yq^{2i-\ell+1};q)_\ell\) as a polynomial in \(Yq^{2i}\). For its term of degree \(d\), factor the common \(P_\ell(X)q^{\ell(\ell+1)}/(q^2;q^2)_\ell\) from the inner sum. The remaining finite q-binomial sum over \(i\) is
\[
\sum_{i=0}^\ell (-1)^i (q^2)^{\binom i2}
 \begin{bmatrix}\ell\\i\end{bmatrix}_{q^2}(q^{2(d-\ell)})^i
 =(q^{2(d-\ell)};q^2)_\ell.
\]
For \(1\le d\le\ell\), this product contains \(1-q^0=0\). At \(d=0\), the coefficient in the original Pochhammer polynomial is 1, and
\[
q^{\ell(\ell+1)}(q^{-2\ell};q^2)_\ell=(-1)^\ell(q^2;q^2)_\ell.
\]
Thus the whole inner sum is exactly \((-1)^\ell P_\ell(X)\), giving both the independence and integrality claim. The normalizing exponent works because
\((\ell-i)(\ell-i+1)=\ell(\ell+1)+i(i-1)-2\ell i\).

## 2. The independently weighted second sum

The inner weight in \(B_m\) is a monomer–domino tiling sum for a segment of length \(\ell\). With \(j\) dominoes, there are \(\ell-2j\) monomers and \(\binom{\ell-j}{j}\) orderings; their weights are respectively \(-q\) and \(-(1+q)\). Let \(H_\ell\) denote this sum. Deleting the first tile gives \(H_0=1,H_1=-(1+q)\) and
\[
H_\ell=-(1+q)H_{\ell-1}-qH_{\ell-2}.
\]
Its solution is \(H_\ell=(-1)^\ell[\ell+1]_q\) (by subtraction or characteristic factors \((u+1)(u+q)\)). Hence this second inner kernel is \((-1)^\ell[\ell+1]_q P_\ell(X)\), established without defining it by the desired identity.

## 3. The q-difference cancellation

Define \(E_X(z)=\sum_{r\ge0}\Gamma_r(X)z^r\), \(C_X(z)=\sum_{\ell\ge0}(-1)^\ell P_\ell(X)z^\ell\), and the formal Jackson derivative
\(\mathcal D_q f=(f(z)-f(qz))/((1-q)z)\).
Sections 1–2 give
\[
\sum_m A_m z^m=E_X(z) C_X(z),\qquad
\sum_m B_m z^m=E_X(z)\mathcal D_q(z C_X(z)).
\]
The consecutive coefficient ratio of \(C_X\) gives
\[
(1+z)C_X(z)+Xqz C_X(qz)=1.
\]
Likewise the explicit coefficients \(\Gamma_r\) give
\[
(1+z)E_X(qz)=(1+Xz)E_X(z),\qquad
\frac{E_X(z)}{1+z}=E_{X/q}(qz).
\]
For the first equality, compare the recurrence \((1-q^r)\Gamma_r=(q^{r-1}-X)\Gamma_{r-1}\). For the second, the coefficient of \(z^r\) in \((1+z)E_{X/q}(qz)\) is \(q^r\Gamma_r(X/q)+q^{r-1}\Gamma_{r-1}(X/q)\). For \(r\ge1\), factor out \(\prod_{u=1}^{r-1}(q^u-X)/(q;q)_r\); the remaining multiplier is \((q^r-X)+(1-q^r)=1-X\), as desired. In particular \(\mathcal D_q E_X=[x]_q E_X/(1+z)\).

Since \([x+m+1]_q=[x]_q+X[m+1]_q\), the generating function of the proposed left side is
\[
\begin{aligned}
[x]_q E_X C_X
 +X\mathcal D_q(z E_X C_X)-X E_X\mathcal D_q(z C_X)
 &= [x]_q E_X C_X + Xqz C_X(qz)\mathcal D_q E_X\\
 &=\frac{[x]_q E_X}{1+z}\bigl((1+z)C_X+Xqz C_X(qz)\bigr)\\
 &= [x]_q E_{X/q}(qz).
\end{aligned}
\]
Here the first equality is the exact \(q\)-Leibniz rule
\(\mathcal D_q(fg)=f\,\mathcal D_qg+g(qz)\mathcal D_q f\).
Degree \(m\) gives \([x]_q q^m\Gamma_m(X/q)=q^{\binom{m+1}{2}}[x-m]_q\begin{bmatrix}x\\m\end{bmatrix}_q\), since \([x]_q\begin{bmatrix}x-1\\m\end{bmatrix}_q=[x-m]_q\begin{bmatrix}x\\m\end{bmatrix}_q\) directly from the finite product. This proves the full identity.

## 4. Exactly Sun's two sums in the classical limit

Take \(q\to1\) along positive real values with \(X=q^x,Y=q^y\), for fixed \(x,y\); all sums are finite. The factor \(P_\ell(X)\) goes to \(2^\ell\). In \(A_m\) each inner summand goes to
\[
(-1)^i\binom{\ell}{i}\binom{y+2i}{\ell}
=(-1)^i\binom{y+2i}{i}\binom{y+i}{\ell-i}.
\]
Indeed the base-\(q^2\) factorial factors contribute \(2^\ell(1-q)^\ell i!(\ell-i)!\), canceled by the \(2^\ell\) and \(q\)-falling numerator factors in the displayed summand. Multiply by \(\binom{x}{m-\ell}\) from \(\Gamma_{m-\ell}\), regroup by \(i\), and use the ordinary Chu–Vandermonde convolution over \(\ell\). This gives *precisely* the first sum in Sun's statement, including its \(y\)-dependent summands.

In the second sum put \(i=\ell-j\); the tiling weight \(P_\ell(X)(-[2]_q)^{\ell-2j}(-q)^j\) tends to \(2^\ell(-2)^{\ell-2j}(-1)^j=(-4)^i\). With \(\binom{\ell-j}{j}=\binom{i}{\ell-i}\), regroup by \(i\) and apply ordinary Chu–Vandermonde against \(\binom{x}{m-\ell}\). This is *precisely* the second sum \(\sum_i\binom{x+i}{m-i}(-4)^i\). Finally \(X\to1\) and all prefactors and the right side have the asserted ordinary limits. The classical equality thus follows term by term after the two natural convolution regroupings.

## Exact independent evaluation

The following uses Fraction throughout and evaluates the two finite definitions without replacing either by the proved closed kernel. It independently confirmed the first sum's value and the identity at 432 rational (q,X,Y,m) choices, including independent X,Y not q-powers of integers, negative values, and every m=0..8.

```python
from fractions import Fraction as F
from math import comb, prod
def poch(a,q,l):
    return prod(1-a*q**j for j in range(l))
def wbin(X,q,r):
    return F(prod(q**u-X for u in range(r)))/poch(q,q,r)
def A0(X,Y,q,l):
    return sum((-1)**i*q**((l-i)*(l-i+1))*poch(-X*q,q,l)
        *poch(Y*q**(2*i-l+1),q,l)
        /(poch(q*q,q*q,i)*poch(q*q,q*q,l-i)) for i in range(l+1))
def B0(X,q,l):
    return poch(-X*q,q,l)*sum(comb(l-j,j)*(-1-q)**(l-2*j)*(-q)**j
                              for j in range(l//2+1))
count=0
for q in map(F,[2,F(2,3),-2]):
    for X in [F(1,2),F(7,3),F(-5,7),q**3]:
        for Y in [F(1,5),F(4,3),F(-2,7),q**2]:
            for m in range(9):
                A=sum(wbin(X,q,m-l)*A0(X,Y,q,l) for l in range(m+1))
                B=sum(wbin(X,q,m-l)*B0(X,q,l) for l in range(m+1))
                assert A==sum(wbin(X,q,m-l)*(-1)**l*poch(-X*q,q,l)
                              for l in range(m+1))
                lhs=(1-X*q**(m+1))/(1-q)*A-X*B
                rhs=q**m*(1-X/q**m)/(1-q)*wbin(X,q,m)
                assert lhs==rhs, (q,X,Y,m)
                count+=1
print(count,"exact rational evaluations of both finite sums, independence and identity")
``
