# Cigler's two alternating Gaussian-binomial evaluations

**Exact source.** Johann Cigler, [Some q-analogues of an alternating binomial identity](https://mathoverflow.net/questions/203695/some-q-analogues-of-sum-limits-j-kk-1-j-binomnk-j), MO203695, April 23, 2015. The two evaluations proposed from computation use exponents \(3\binom j2\) and \(2\binom j2\). Both are proved below for all \(0\le k\le n\), interpreting the second at \(k=0\) by its equivalent ratio formula. The author's different exponents \(j(3j-1)/2,j^2,\binom j2\) are stated as known and not counted.

**Priority.** Exact ID/title/Left To Solve searches and exact-formula searches gave the original question, but no matching proof of either of these two evaluations. The direct thread snapshot had no answers. The 2007 [Cigler paper](https://arxiv.org/abs/math/0701802) and 2020 [Prodinger paper, §2](https://www.finanz.math.tugraz.at/~prodinger/bressoud-recursion-andmore.pdf) establish/use the different \(j(3j-1)/2\) normalization. The latter explicitly proves the needed Pascal recurrence, reproduced here so the proof is self-contained. The \(j^2\) normalization is the usual finite q-binomial theorem. Internal exact ID search was empty before this sprint. These are two stated identities solved by one bridge, and one source bundle.

## 1. A short common contiguous relation

Write \(G(n,k)=\begin{bmatrix}n\\k\end{bmatrix}_q\), zero off \(0\le k\le n\), \(B_j=G(n,k-j)G(n,k+j)\), \(x=q^k\), \(y=q^{n-k}\). For \(a\ge1\) define
\[
F_a(z)=\sum_{j\in\mathbb Z}(-1)^j q^{a\binom j2}z^jB_j.
\]
The finite Laurent sum satisfies \(F_a(z)=F_a(q^a/z)\), by \(j\mapsto-j\), \(B_{-j}=B_j\), and \(\binom{-j}{2}=\binom j2+j\).

From the Gaussian factorial formula,
\[
(1-xq^{j+1})(1-yq^{j+1})B_{j+1}
 =(1-xq^{-j})(1-yq^{-j})B_j.
\]
This extends across both endpoints of the support \(|j|\le\min(k,n-k)\), because the appropriate boundary factor vanishes, and outside both sides are zero. Multiply by \((-1)^{j+1}q^{a\binom{j+1}{2}}z^{j+1}\) and sum in \(j\). The left side becomes \(F_a(z)-(x+y)F_a(qz)+xyF_a(q^2z)\), and the right becomes \(-z(F_a(q^az)-(x+y)F_a(q^{a-1}z)+xyF_a(q^{a-2}z))\). Thus
\[
F_a(z)-(x+y)F_a(qz)+xyF_a(q^2z)
 =-z\bigl(F_a(q^az)-(x+y)F_a(q^{a-1}z)+xyF_a(q^{a-2}z)\bigr).
\]

For \(a=3,z=1\), symmetry pairs \(F_3(q^3)=F_3(1)\) and \(F_3(q^2)=F_3(q)\). Collecting terms gives
\[
F_3(1)=(x+y-xy)F_3(q).
\]
For \(a=2,z=1\), symmetry instead gives \(F_2(q^2)=F_2(1)\) and leaves \(F_2(q)\) fixed. We get
\[
F_2(1)=\frac{x+y}{1+xy}F_2(q).
\]
The two source-known normalizations are \(F_3(q)=G(n,k)\) and \(F_2(q)=\begin{bmatrix}n\\k\end{bmatrix}_{q^2}\), justified below. Substitution yields the first formula in the post and the simpler uniform second formula
\[
F_2(1)=\frac{q^k+q^{n-k}}{1+q^n}
          \begin{bmatrix}n\\k\end{bmatrix}_{q^2}.
\]
For \(k\ge1\), split \(1-q^{2r}=(1-q^r)(1+q^r)\) in the factorials and cancel the numerator factor \(1+q^n\):
\[
F_2(1)
 =q^kG(n,k)\,
 \frac{(-q^{n-k+1};q)_{k-1}(1+q^{n-2k})}{(-q;q)_k},
\]
exactly Cigler's second expression. The ratio formula is valid also at \(k=0\) and avoids negative indices in the Pochhammer.

## 2. Short proofs of the two classical input values

For \(a=2\), compare \(z^{2k}\) in
\[
\prod_{r=0}^{n-1}(1+zq^r)(1-zq^r)=\prod_{r=0}^{n-1}(1-z^2q^{2r}).
\]
The finite q-binomial theorem on the left gives \((-1)^kq^{k(k-1)}F_2(q)\), since \(\binom{k-j}{2}+\binom{k+j}{2}=k(k-1)+j^2\), while the right gives the same prefactor times \(\begin{bmatrix}n\\k\end{bmatrix}_{q^2}\).

For \(a=3\), put \(e_j=(-1)^j q^{j(3j-1)/2}\), \(e'_j=q^je_j\), and \(f(n,k)=F_3(q)\). Expand the first Gaussian in \(f\) by \(G(n,h)=G(n-1,h)+q^{n-h}G(n-1,h-1)\):
\[
f(n,k)=A(n,k)+q^{n-k}C(n,k-1),
\]
where
\[
A(n,k)=\sum_j e_jG(n-1,k-j)G(n,k+j),\qquad
C(n,k)=\sum_j e'_jG(n-1,k-j)G(n,k+j+1).
\]
Expand the second Gaussian in \(A\) by the same version of Pascal. Its correction term, excluding its common \(q^{n-k}\), is
\(\sum_j(-1)^j q^{3j(j-1)/2}G(n-1,k-j)G(n-1,k+j-1)\).
It cancels under \(j\mapsto1-j\): the two Gaussians swap, the power is the same, and the sign reverses. Thus \(A(n,k)=f(n-1,k)\). Expand the second Gaussian in \(C\) instead by \(G(n,h)=q^hG(n-1,h)+G(n-1,h-1)\). Its correction, excluding \(q^{k+1}\), is
\(\sum_j(-1)^j q^{3j(j+1)/2}G(n-1,k-j)G(n-1,k+j+1)\),
which cancels under \(j\mapsto-1-j\). The remaining term equals \(f(n-1,k)\) by \(j\mapsto-j\). Therefore \(f\) satisfies Gaussian Pascal with the same starting row at \(n=0\), and \(f(n,k)=G(n,k)\). This is the classical Cigler/Prodinger proof, given explicitly to keep the new bridge self-contained.

## 3. An especially direct positive form for the second claim

In fact for \(n\ge1\),
\[
F_2(1)=q^k\begin{bmatrix}n-1\\k\end{bmatrix}_{q^2}
      +q^{n-k}\begin{bmatrix}n-1\\k-1\end{bmatrix}_{q^2}.
\]
Direct proof: expand degree \(2k\) of
\[
\prod_{r=0}^{n-1}(1+zq^r)(1-zq^{r-1})
=(1+zq^{n-1})(1-zq^{-1})\prod_{r=0}^{n-2}(1-z^2q^{2r}).
\]
The left coefficient is \((-1)^k q^{k(k-2)}F_2(1)\). On the right only the constant and quadratic terms in the first two factors contribute because the remaining factor is even in \(z\); applying the q-binomial theorem gives exactly the stated form. For \(k=0\) or \(k=n\), the out-of-range Gaussian is zero and the same conclusion holds. This also shows directly that the apparently rational product in the source is coefficientwise nonnegative.

## Official priority and exact replay

The live official Stack Exchange API also independently returned zero posted answers to MO203695. The following replay forms every summand using Gaussian Pascal and verifies both identities by exact polynomial arithmetic, using a cross-multiplied check for the ratio form. It confirmed all 351 pairs with 0≤k≤n≤25, including both endpoints and the positive two-term form.

```python
from functools import lru_cache
from sympy import Poly, ZZ, symbols
q=symbols('q')
P=lambda x: Poly(x,q,domain=ZZ)
zero,one=P(0),P(1)
@lru_cache(None)
def mon(j): return P(q**j)
@lru_cache(None)
def G(n,k,b=1):
    if k<0 or k>n:return zero
    if not k:return one
    return G(n-1,k,b)+mon(b*(n-k))*G(n-1,k-1,b)
count=0
for n in range(26):
    for k in range(n+1):
        a2,a3=zero,zero
        for j in range(-min(k,n-k),min(k,n-k)+1):
            d=j*(j-1)//2
            z=(-1 if j%2 else 1)*G(n,k-j)*G(n,k+j)
            a2+=mon(2*d)*z
            a3+=mon(3*d)*z
        assert a3==(mon(k)+mon(n-k)-mon(n))*G(n,k)
        assert (one+mon(n))*a2==(mon(k)+mon(n-k))*G(n,k,2)
        if n>0: assert a2==mon(k)*G(n-1,k,2)+mon(n-k)*G(n-1,k-1,2)
        count+=1
print('both exact identities and positive form confirmed for',count,'pairs (n,k)')
```
