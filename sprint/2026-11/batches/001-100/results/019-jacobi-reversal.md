# Failure of the Jacobi reversal conjecture over the complex principal stratum

**Primary source:** [original statement](https://arxiv.org/html/2605.14817v2#S7.SS2).

**Scope:** Conj. 7.3: exact rational seven-by-seven counterexample, minimal order in the complex principal stratum; no claim for positive-real Jacobi pencils. Primary source corrects the mixed Shapiro identifier in an early controller line.

**Replay:** [019-proof-block-1.py](../replay/019-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: disproved, with minimum order 7.** [Shapiro, arXiv:2605.14817v2, Conjecture 7.3](https://arxiv.org/html/2605.14817v2#S7.SS2) concerns monic factors of \(\chi_n(\lambda,w)=\det(\lambda I+A+wB)\) with \(A=\operatorname{diag}(a_i)\), \(B\) symmetric tridiagonal with zero main diagonal and off-diagonal entries \(b_i\), all \(a_i\) pairwise distinct and all \(b_i\ne0\). It predicts any factor's set of indices at \(w=0\) is invariant under \(i\mapsto n+1-i\).

Take
\[
a=(0,2,3,61/65,1,-1,47/51),\qquad
c=(2,3,427/65,-94/455,54/7,-427/51),
\]
with any complex square roots \(b_i^2=c_i\). All seven diagonal entries are distinct and all six couplings are nonzero, so this is in the specified complex principal stratum. This is not a claim about the nonnegative real-Jacobi squared-coupling locus.

With \(t=w^2\) and \(\lambda=l\), the exact factorization is
\[
\begin{aligned}
P_7(l,t)={}&[l(l-1)(l+1)+t]\bigg[(l+2)(l+3)(l+61/65)(l+47/51)\\
&\hspace{2em}-\left(\frac{7097}{663}l^2+\frac{97141}{3315}l+\frac{59932}{3315}\right)t+\frac{1586}{255}t^2\bigg].
\end{aligned}
\]
The cubic specializes to the sites \(S=\{1,5,6\}\) (one-based), while its reversal is \(\{2,3,7\}\). The factor is also irreducible over \(\mathbb C[l,w]\), as \(w^2+l(l-1)(l+1)\) would split only if \(-l(l-1)(l+1)\) were a square in \(\mathbb C(l)\), which its simple roots preclude.

## Short continuant certificate

Let \(P_k(l,t)\) be the leading prefix continuant, with \(P_0=1,P_1=l\), \(P_k=(l+a_k)P_{k-1}-tc_{k-1}P_{k-2}\). Set \(t=-l(l^2-1)\) and \(P_k=l^k Q_k\). Starting at \(Q_0=Q_1=1\), the resulting relation is
\[
 l Q_k=(l+a_k)Q_{k-1}+c_{k-1}(l^2-1)Q_{k-2}.
\]
Direct substitution gives
\[
\begin{aligned}
Q_2&=2l+1,\quad Q_3=5l+7,\\
Q_4&=2(427l^2+376l-47)/65,\\
Q_5&=108(l+1)(51l+47)/455,\\
Q_6&=6588(l-1)(l+1)^2/65.
\end{aligned}
\]
Thus \((l+47/51)Q_6-(427/51)(l^2-1)Q_5=0\), so \(P_7(l,-l(l^2-1))\equiv0\). This proves divisibility by the claimed monic-in-\(t\) factor directly. The stdlib replay below separately computes the full Leibniz determinant with exact fractions and verifies the displayed product.

## The positional mean is always the chain center, giving minimality

The failure of full reversal invariance leaves a meaningful general necessary condition:
\[
\sum_{j\in S}j=\frac{n+1}{2}|S|.
\tag{1}
\]
Here is a proof avoiding compactification of the factor curve. Let \(F(\lambda,w)\) be any monic factor with specialization subset \(S\), \(d=|S|\). Denote the length-\(n-1\) prefix and suffix continuants by \(L,R\), respectively, and consider the univariate resultants \(\operatorname{Res}_\lambda(F,L)\), \(\operatorname{Res}_\lambda(F,R)\). Near \(w=0\), the roots of \(F\) are the distinct analytic eigenbranches \(\lambda_j(w)\), \(j\in S\), with \(\lambda_j(0)=-a_j\). Along one such branch choose a kernel vector \(u\) with \(u_j=1\). The complementary left and right diagonal blocks are invertible near zero. Solving each side by its inverse from the equation with source at the neighbor of site \(j\) gives
\[
\operatorname{ord}_{w=0}u_1=j-1,\qquad \operatorname{ord}_{w=0}u_n=n-j.
\]
Indeed the end-to-end inverse entry of an invertible tridiagonal block is, up to sign, the product of its off-diagonal entries divided by its determinant, by the cofactor formula; the source adds one further factor \(w b\). The corresponding endpoint value is 1 when the block is empty. The left endpoint recurrence in the full kernel then gives \(L(\lambda_j(w),w)=(-1)^{n-1}w^{n-1}(\prod_i b_i)u_n/u_1\). Its order is \(2(n-j)\), while the reverse relation gives order \(2(j-1)\) for \(R\). In particular neither resultant is identically zero. Because \(F\) is monic, the resultant is the product of these evaluations over its roots. Their respective orders at zero are \(2\sum_{j\in S}(n-j)\) and \(2\sum_{j\in S}(j-1)\).

For every complex \(w\), each root of \(F\) is an eigenvalue with sign reversed of \(A+wB\) and is \(O(1+|w|)\) by the matrix row-sum bound. Both continuants have total degree at most \(n-1\) in \((\lambda,w)\), so each resultant polynomial has degree at most \(d(n-1)\). The two zero orders sum to \(2d(n-1)\), so each equals its upper bound. This proves (1). Therefore every one-site specialization is central and every two-site specialization is a reflected pair, for all \(n\).

To see that order 7 is minimal, for \(n\le5\) one of a proper factor and its complement has degree at most 2; (1) makes that subset and therefore both subsets symmetric. For \(n=6\), every factor degree is even by [Shapiro's Proposition 2.3](https://arxiv.org/html/2605.14817v2#S2), so again one of the two subsets has size 2. The witness above is therefore a minimum-order disproof.

Targeted preliminary public search located no earlier exact proof or disproof.

## Independent exact verifier

```python
from fractions import Fraction as F
from itertools import permutations

# Sparse bivariate polynomials, keys are (lambda exponent,w exponent).
def mul(P,Q):
    R={}
    for (i,j),a in P.items():
        for (k,l),b in Q.items():
            key=(i+k,j+l)
            R[key]=R.get(key,0)+a*b
    return {k:v for k,v in R.items() if v}

a=list(map(F,(0,2,3,F(61,65),1,-1,F(47,51))))
c=list(map(F,(2,3,F(427,65),F(-94,455),F(54,7),F(-427,51))))
assert len(set(a))==7 and all(c)

M={}
for i in range(7):
    M[i,i]={(1,0):F(1),(0,0):a[i]}
for i in range(6):
    M[i,i+1]={(0,1):F(1)}
    M[i+1,i]={(0,1):c[i]}
det={}
for perm in permutations(range(7)):
    if not all((i,j) in M for i,j in enumerate(perm)):
        continue
    inversions=sum(perm[i]>perm[j] for i in range(7) for j in range(i+1,7))
    term={(0,0):(-1)**inversions}
    for i,j in enumerate(perm):
        term=mul(term,M[i,j])
    for key,q in term.items():
        det[key]=det.get(key,0)+q
det={k:v for k,v in det.items() if v}

S={0,4,5}
assert S!={6-j for j in S}
first={(0,2):F(1),(3,0):F(1),(1,0):F(-1)}
second={(0,0):F(1)}
for i in set(range(7))-S:
    second=mul(second,{(1,0):F(1),(0,0):a[i]})
second.update({(2,2):F(-7097,663),(1,2):F(-97141,3315),
               (0,2):F(-59932,3315),(0,4):F(1586,255)})
assert det==mul(first,second)
print('Exact Leibniz determinant proves the nonreversal factor.')
```
