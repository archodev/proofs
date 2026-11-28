# Full positivity for Cigler's two q-central-binomial determinant deformations

**Exact source.** Johann Cigler, [Positivity of q-analogs of central binomial coefficients?](https://mathoverflow.net/questions/328013/positivity-of-q-analogs-of-central-binomial-coefficients), MathOverflow 328013, April 14, 2019. For \(n,k\ge1\), let
\[
b(n,k,r,q)=\det\left(q^{r\binom{i-j}{2}}\frac{[2i+k+1]_q}{[i+j+k]_q}
 \begin{bmatrix}i+j+k\\i-j+1\end{bmatrix}_q\right)_{0\le i,j<n}.
\]
Gaussian coefficients with negative lower argument are zero. The author already gives \(b(n,k,1,q)=\begin{bmatrix}2n+k-1\\n\end{bmatrix}_q\) and conjectures positivity for \(r=0,2\). **Both clauses hold for the full range.** More precisely, with \(N=n(n+k-1)\) and \(v=\binom n2\), the \(r=0\) polynomial has strictly positive integer coefficients in every degree \(v,\ldots,N\), and in no other degrees; the \(r=2\) one has strictly positive integer coefficients precisely in degrees \(0,\ldots,N-v\).

**Priority.** The live official Stack Exchange API independently confirmed zero answers, and the exact source, title and identifier searches including Left to Solve turned up no matching proof. Exact internal ID search was empty before the sprint. Author's papers about other q-Chebyshev/Hankel determinant deformations do not identify this determinant or its two positivity cases in the surveyed results. Credit the \(r=1\) result and \(r=0,2\) reciprocity to the post itself; only the remaining proof below is being claimed.

## 1. The lower Hessenberg matrix and its column generating functions

Suppress the fixed \(k\) and write \(D_n=b(n,k,0,q)\), \(D_0=1\). For column \(j\), put \(m_j=2j+k\) and \(h=i-j+1\). For \(h\ge0\), the matrix entry is
\[
a_{h,j}=\frac{[m_j+2h-1]}{[m_j+h-1]}
 \begin{bmatrix}m_j+h-1\\h\end{bmatrix}
=q^h\begin{bmatrix}m_j+h-1\\h\end{bmatrix}+
 \begin{bmatrix}m_j+h-2\\h-1\end{bmatrix}.
\]
The right expression follows from \([m_j+2h-1]=q^h[m_j+h-1]+[h]\) and the Gaussian factorial formula. If \(h=0\), the value is 1 directly from the original entry whenever it occurs in the matrix (and the second term is declared zero, including the harmless formal extrapolation \(j=0,k=1,h=0\)). For \(h<0\) the entry is zero. Thus the superdiagonal is all ones. With \((z;q)_a=\prod_{s=0}^{a-1}(1-zq^s)\), the complete homogeneous/geometric expansion of the Gaussian coefficients gives
\[
K_j(z)=\sum_{h\ge0}a_{h,j}z^h
  =\frac{1}{(qz;q)_{m_j}}+\frac{z}{(z;q)_{m_j}}
  =\frac{1-q^{m_j}z^2}{(z;q)_{m_j+1}}.
\]
For completeness, the Gaussian expansion used here is
\([z^h]\prod_{s=0}^{m-1}(1-q^s z)^{-1}=\begin{bmatrix}m+h-1\\h\end{bmatrix}\).
It follows by taking the coefficient in the identity obtained by multiplying by \(1-q^{m-1}z\), and using the Gaussian Pascal recurrence, with \(m=1\) the geometric series.

Expand the determinant along its last row. For column \(j\), the minor has leading block of determinant \(D_j\) and a lower-triangular remaining block with diagonal entries 1, and zero upper-right block. Hence
\[
D_n=\sum_{j=0}^{n-1}(-1)^{n-1-j}D_j a_{n-j,j}.
\]
Equivalently, comparing each degree,
\[
1=\sum_{j\ge0}(-1)^j D_j z^j K_j(z).
\]
Replace \(z\) by \(-z\) and put
\[
U_j(z)=\frac{z^j}{(-z;q)_{m_j+1}}.
\]
The identity becomes
\[
1=\sum_{j\ge0}D_j U_j(z)(1-q^{m_j}z^2). \tag{*}
\]

## 2. A positive change of basis and the entire conjecture

The \(U_j\) give a formal triangular basis over \(\mathbb Z[q]\): \(U_j=z^j+O(z^{j+1})\), so each coordinate of a series is uniquely defined by finitely many triangular coefficient operations. For every \(r\ge0\), all coordinates of \(z^r U_j\) in this basis lie in \(\mathbb Z_{\ge0}[q]\). For \(r=0\) this is immediate. For \(r>0\), use
\[
z^r U_j=z^{r-1} U_{j+1}(1+q^{m_j+1}z)(1+q^{m_j+2}z).
\]
Apply the same identity repeatedly in each term of positive \(z\)-exponent. For any fixed coordinate \(U_n\), terms \(z^s U_\ell\) with \(\ell+s>n\) vanish by triangularity; all recursive substitutions strictly increase \(\ell\). Thus only finitely many are relevant and every weight is nonnegative. Denote these coordinates by \(c_{j,r}(n)\), and write \(A_n=[U_n]1\). From \(1=U_0\prod_{s=0}^k(1+q^s z)\), also \(A_n\in\mathbb Z_{\ge0}[q]\).

Now take coordinates in (*):
\[
D_n=A_n+\sum_{j=0}^{n-2}D_j q^{m_j}c_{j,2}(n).
\]
The shorter-index induction proves nonnegativity with integers, and \(D_n\) is at least \(A_n\) coefficientwise. No cancellations are needed in this final recurrence.

## 3. Exact support and strict positivity

The positive coordinate expansion has this explicit subset interpretation. Each substitution from \(z^r U_j\), \(r>0\), chooses a subset from the two new weights \(m_j+1,m_j+2\). If \(\delta\) weights are chosen, its multiplier is \(q\) to their sum and the new index/exponent are \(j+1,r-1+\delta\). The process stops the first time the exponent reaches zero.

For \(A_n\) with \(n>0\), first choose a subset of weights \(0,\ldots,k\) from the product for 1, setting the initial exponent equal to its cardinality. Then make \(n\) substitutions and stop at \(U_n\). The resulting subset has size \(n\); the exponent after \(l\) substitutions is the number chosen in \([0,k+2l]\) minus \(l\). Consequently these subsets are exactly the increasing \(n\)-tuples
\[
0\le s_1<\cdots<s_n,\qquad s_i\le k+2i-2,
\]
weighted by \(q^{s_1+\cdots+s_n}\). Indeed the upper bound on \(s_i\) is exactly the required positive exponent after \(i-1\) substitutions; the final pair is unchosen and the final exponent is zero. Conversely the subset uniquely specifies the initial and all subsequent choices. The minimum tuple is \(s_i=i-1\), the maximum is \(s_i=k+2i-2\); move from one to the other by raising one coordinate by one, in order from the rightmost coordinate back to the leftmost. Every intervening sum is attained, so \(A_n\) has a positive coefficient in every degree from \(\binom n2\) to \(n(n+k-1)\).

For the lower bound on the valuation of \(D_n\), suppose \(D_j\) has valuation at least \(\binom j2\). In a contribution to \(c_{j,2}(n)\), exactly \(L-2\) distinct weights are chosen across \(L=n-j\ge2\) substitutions; these weights are all at least \(2j+k+1\). Therefore every monomial of \(D_j q^{m_j}c_{j,2}(n)\) has degree at least
\[
\binom j2+(2j+k)+(L-2)(2j+k+1)+\binom{L-2}{2}
=\binom n2+j(L-2)+(k-1)(L-1)\ge\binom n2.
\]
This proves the lower bound inductively, including \(D_0=1\).

For the upper degree bound, the original entry is monic of degree \(h(2j+k)\) for \(h\ge0\), either by its displayed Gaussian ratio or its polynomial decomposition. If \(i_j\) is the row assigned to column \(j\) in a determinant term, then the term's total degree, when nonzero, is
\[
\sum_j(i_j-j+1)(2j+k)
=N-\sum_j(i_j-j)^2.
\]
This uses \(\sum i_j=\sum j\), \(\sum i_j^2=\sum j^2\). Only the identity permutation attains \(N\); it contributes leading coefficient 1. Together with the coefficientwise lower bound \(D_n\ge A_n\), this proves the exact support and monicity.

## 4. Reciprocity for the second deformation

The \(r=0\) entry at \(1/q\) is \(q^{-h(2j+k)}\) times that at \(q\), by reversibility of q-integers and Gaussian coefficients (the degree relation also identifies the exponent). On any contributing determinant term, multiplication by \(q^N\) restores the \(r=0\) term at \(q\) times
\[
q^{\sum_j(i_j-j)^2}=q^{\sum_j2\binom{i_j-j}{2}},
\]
because \(\sum(i_j-j)=0\). This gives exactly the \(r=2\) deformation, proving \(b(n,k,2,q)=q^N D_n(1/q)\) as in the source and its stated strict support. In particular the zero lower coefficients of \(r=0\) for \(n\ge2\) reflect a forced monomial factor, not a counterexample to coefficient positivity.

## Exact independent replay

The following replay compares the positive basis recurrence with the signed determinant recurrence using the alternate entry split that places the q shift on the second Gaussian. Exact polynomial agreement and strict support were confirmed for 84 pairs, k=1..7 and n=1..12.

```python
from functools import lru_cache
from sympy import Poly, ZZ, symbols
q=symbols('q')
P=lambda x: Poly(x,q,domain=ZZ)
zero,one=P(0),P(1)
@lru_cache(None)
def mon(i): return P(q**i)
@lru_cache(None)
def G(m,h):
    if h<0 or h>m:return zero
    if not h:return one
    return G(m-1,h)+mon(m-h)*G(m-1,h-1)
for k in range(1,8):
    @lru_cache(None)
    def c(j,r,n):
        if j+r>n:return zero
        if r==0:return one if j==n else zero
        a=2*j+k+1
        return (c(j+1,r-1,n)+(mon(a)+mon(a+1))*c(j+1,r,n)
                +mon(2*a+1)*c(j+1,r+1,n))
    a=[one]+[zero]*(k+1)
    for s in range(k+1):
        for r in range(k+1,0,-1): a[r]+=mon(s)*a[r-1]
    D=[one]; direct=[one]
    for n in range(1,13):
        p=sum((a[r]*c(0,r,n) for r in range(k+2)),zero)
        p+=sum((D[j]*mon(2*j+k)*c(j,2,n) for j in range(n-1)),zero)
        t=zero
        for j in range(n):
            m=n-1+j+k; h=n-j
            H=G(m,h)+mon(m)*G(m-1,h-1)
            t+=(-1)**(n-1-j)*H*direct[j]
        assert t==p
        v,N=n*(n-1)//2,n*(n+k-1)
        assert p.degree()==N and p.LC()==1
        assert all(p.nth(d)==0 for d in range(v))
        assert all(p.nth(d)>0 for d in range(v,N+1))
        D.append(p); direct.append(t)
print('exact independent recurrences and strict supports agree for k=1..7, n=1..12')
```
