# MO501319: exact Hurwitz formula and finiteness of the odd-row zeroes

**Primary:** Mats Granvik, [Are there a finite numbers of zeros in this integer sequence?](https://mathoverflow.net/questions/501319/are-there-a-finite-numbers-of-zeros-in-this-integer-sequence), October 7, 2025. The direct page had no posted answers; Peter Taylor supplies the corrected column recurrence and its one-variable product in a September 2026 comment. The displayed T(n,1)=1 and displayed upper bound floor(n/2) for the odd-column index both conflict with the displayed matrix and numerical sequence: e.g. the posted value O(3)=3 needs T(3,1)=0 and the odd diagonal entry T(3,3)=3. The author's code explicitly sets T(n,1)=[n=1] and sums all odd columns, which unambiguously specifies the intended target. The proof below gives the exact intended sequence, classifies its zeros, proves unconditional finiteness, and answers the revised formal-weight column question. The typos are not the main result.

**Result.** Writing d(n) for the divisor count and H for the Hurwitz class number with H(n)=0 for n≡1,2 mod 4, the intended odd-column row sum is
```
O(n) = d(n)/2 + (−1)^(n+1) ( H(4n) + 2 H(n) ).
```
Consequently O(n)=0 iff n is not a sum ab+bc+ca with positive integers a,b,c and n∉{1,4}. There are unconditionally at most 17 zeroes: the 16 displayed by the question plus at most one above 10^11. Under GRH the displayed 16 are all, using the precise existing result of Borwein–Choi. This does not claim the exact finite list without GRH.

## 1. Row generating functions

Extend T(n,k)=0 for n<k. For k≥2 the author's original recurrence (with corrected initial column) is equivalent to Taylor's T(n,k)=[n=k]+T(n−1,k−1)−T(n−k,k−1), by subtracting consecutive n-rows; equivalence also follows from its formal ordinary series. Define C_k(q)=Σ_(n≥k)T(n,k)q^n and F(x,q)=Σ_(k≥1) C_k(q)x^k. Then C_1=q and C_k=q^k+(q−q^k)C_(k−1) for k≥2. In particular
```
C_k(q) = q^k Σ_(m=1)^k (q^m;q)_(k−m).
(1−xq) F(x,q) = xq/(1−xq) − xq F(xq,q).
```
The latter also follows by summing C_k over k with a formal zero C_0. Iteration in increasing q-adic order gives
```
F(x,q) = Σ_(ell≥1) (−1)^(ell−1) x^ell q^[ell(ell+1)/2]
          / [ (xq;q)_(ell−1) (1−xq^ell)^2 ].
```
Here (a;q)_r=Π_(j=0)^(r−1)(1−aq^j). At x=1, the C_k formula telescopes, since q^k(q^m;q)_(k−m)=(q^m;q)_(k−m)−(q^m;q)_(k−m+1). Thus
```
F(1,q) = Σ_(m≥1) [1−(q^m;q)_∞]
       = Σ_(r≥1) r q^r (q^(r+1);q)_∞
       = (q;q)_∞ Σ_(r≥1) r q^r/(q;q)_r
       = Σ_(j≥1) q^j/(1−q^j)
       = Σ_(n≥1) d(n)q^n .
```
The second equality is another telescoping, 1−(q^m;q)_∞=Σ_(r≥m)q^r(q^(r+1);q)_∞. For the fourth apply z∂/∂z to Euler's Σ z^r/(q;q)_r=1/(z;q)_∞ and set z=q. Euler's identity itself follows by matching coefficients in G(z)=(1−z)^−1 G(qz) with G(0)=1. This also proves the divisor-sum observation in the source comments.

## 2. Exact identification with the overpartition rank series

[Lovejoy, Rank and conjugation for the Frobenius representation of an overpartition, Proposition 1.1, equation (1.1)](https://lovejoy.perso.math.cnrs.fr/frobrank2.pdf) at rank variable z=−1 gives the overpartition rank specialization
```
fbar(q)=Σ_(ell≥0) (-1;q)_ell q^[ell(ell+1)/2] / (-q;q)_ell^2.
```
For ell≥1, (-1;q)_ell=2(-q;q)_(ell−1). Specializing our F(x,q) to x=−1 therefore yields exactly F(−1,q)=−(fbar(q)−1)/2. The required odd-column series is
```
Σ O(n)q^n = [F(1,q)−F(−1,q)]/2
          = 1/2 Σ d(n)q^n + [fbar(q)−1]/4 .
```
[Bringmann–Lovejoy, Overpartitions and class numbers of binary quadratic forms, Theorem 1.1(i)](https://www.mi.uni-koeln.de/Bringmann/overclass_final.pdf) evaluates fbar(−q)=−16 H_series(q) − theta(q)^3/3. For n≥1 [Gauss's three-square identity, quoted in this uniform form as equation (1.2) in Bringmann–Manschot](https://www.mi.uni-koeln.de/Bringmann/exact_formulas_final.pdf), gives [q^n]theta(q)^3=12(H(4n)−2H(n)). Thus [q^n]fbar(q)=4(−1)^(n+1)(H(4n)+2H(n)), giving the stated formula. All known identities are explicitly credited; the new bridge is from the recurrence's parity specialization to this exact rank series.

## 3. Zero set and unconditional finiteness

For positive n, the reduced integral binary quadratic forms [A,0,C] of discriminant −4n are exactly the pairs AC=n with A≤C. Their total Hurwitz weight is d(n)/2: each nonsquare pair contributes 1, while a square pair A=C contributes the square-lattice weight 1/2. Thus H(4n)≥d(n)/2; equality is equivalent to absence of an off-diagonal reduced form, by uniqueness of reduced representatives with the customary sign convention on boundaries and positivity of every class weight.

For odd n the proved formula is positive. For n divisible by 4 it is negative, because H(n)>0 (the form [1,0,n/4] already gives a positive contribution) and H(4n)≥d(n)/2. For n≡2 mod 4, H(n)=0, and O(n)=0 iff there is no off-diagonal reduced form of discriminant −4n. Since 4|−4n, every middle coefficient B is even. If 0<|B|≤A≤C, put a=|B|/2, b=A−a, c=C−a. Then 1≤a≤b≤c and AC−a²=ab+bc+ca=n. Conversely such a triple yields a reduced form [a+b,2a,a+c], with the appropriate positive sign for ties. Hence
```
O(n)=0 iff n≡2 mod 4 and n has no positive (a,b,c) representation.
```
Every odd n≥3 is represented as 1+2c with a=b=1. Every multiple n≥8 of 4 is represented as 4+4c with a=b=2 (order may be rearranged). Thus the only nonrepresentable positive integers exempted from zeroes are 1 and 4; indeed O(1)=1 and O(4)=−1. This answers the intended first question more sharply than a literal counterexample and the substantive second question affirmatively.

[Borwein–Choi, On the representations of xy+yz+zx, Theorem 1.1](https://www.sfu.ca/~schoia/paper/rep.pdf) gives at most 19 nonrepresentable integers, namely the 18 known up to 462 and possibly one above 10^11 (ruled out by GRH). Removing 1 and 4 proves at most 17 zeroes. The explicit nonrepresentability list and its conditional completeness are their results, not new class-number bounds here. Alternatively, Siegel's lower bound for the class number of the fundamental discriminant, extended via the elementary order-class-number formula, gives H(4n) ≫_ε n^(1/2−ε) versus d(n)=O_ε(n^ε), and thus finiteness independently of the possible exceptional value.

## 4. Formal-weight version of the columns

Replace the coefficient of the first sum by u (source p) and the coefficient of the second sum by v (source m), using the signs as in the attached code. Let C_k(q;u,v) be its column series with C_1=q. Summing the weighted recurrence directly,
```
C_k(q;u,v) = [q^k+u(q−q^k) C_(k−1)(q;u,v)]/[1−(1+v)q].
```
Writing A=1−(1+v)q, expansion is the finite formula (k≥2)
```
C_k(q;u,v)/q^k
  = Σ_(r=0)^(k−2) (u^r/A^(r+1)) Π_(i=k−r)^(k−1)(1−q^i)
    + (u^(k−1)/A^(k−1)) Π_(i=1)^(k−1)(1−q^i).
```
The empty product is 1. Taylor's comment treats u=1,v=−1; the display above answers the editor's full weighted polynomial version. Coefficient extraction by expanding the finite products and A^−j via the binomial theorem gives individual polynomial columns; for example the first formal odd-column diagonal values are 1, 1+u+u², 1+u+u²+u³+u⁴.

## Priority

Exact ID/title searches across private notes and public Left to Solve, TruReTuring, MathDB/Diderot and indexed mathematical sources yielded no exact previous solution to the recurrence's zero characterization/finiteness. The MO primary shows no posted answer. Its directly visible Taylor comment already proves the unweighted column product, and the OP already reports the observed factor-count identity and the zero-set similarity; both are credited. Three further comments are hidden by the read-only public crawler; exact-ID and term searches did not uncover an earlier Hurwitz/overpartition bridge. This priority check is conservative, not proof of exhaustive global precedence.

## Independent exact replay through n=2,000

This compares the stated recurrence with direct reduced-form enumeration and, independently, positive triple enumeration. It prints the 16 zero positions given in the question. No finite computation is needed in the general proof.

```python
from math import isqrt
N=2000
O=[0]*(N+1)
C=[0]*(N+1)
C[1]=1
O[1]=1
for k in range(2,N+1):
    D=[0]*(N+1)
    for n in range(k,N+1):
        D[n]=int(n==k)+C[n-1]-C[n-k]
        if k%2: O[n]+=D[n]
    C=D
d=[0]*(N+1)
for k in range(1,N+1):
    for n in range(k,N+1,k): d[n]+=1
def H6(n):
    if n%4 not in (0,3): return 0
    cnt=0
    for a in range(1,isqrt(n//3)+1):
        for b in range(-a,a+1):
            c,r=divmod(n+b*b,4*a)
            if r or a>c or (b<0 and (abs(b)==a or a==c)):
                continue
            cnt+=3 if a==c and b==0 else 2 if a==b==c else 6
    return cnt
rep=set()
for a in range(1,isqrt(N//3)+1):
    for b in range(a,N):
        if a*b+(a+b)*b>N: break
        for n in range(a*b+(a+b)*b,N+1,a+b): rep.add(n)
for n in range(1,N+1):
    assert 6*O[n]==3*d[n]+(-1)**(n+1)*(H6(4*n)+2*H6(n))
    assert (O[n]==0)==(n%4==2 and n not in rep)
print([n for n in range(1,N+1) if O[n]==0])
```
