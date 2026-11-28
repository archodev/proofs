# Exactly 40 possible individual 105-sided dice

**Source:** [Original problem](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/nonstandarddice.pdf).

**Complete, rigorously bounded integer proof.** Joseph A. Gallian and David J. Rusin, [Cyclotomic polynomials and nonstandard dice](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/nonstandarddice.pdf), Discrete Mathematics 27 (1979), printed p. 259, conjecture exactly 40 individual solution dice of size 105, allowing an arbitrary number n of dice in a sum-preserving game. The answer is exactly **40**. This note proves a small exact search domain, checks it, and shows every survivor extends to an actual game, without relying on a particular interpretation of the old Theorem 1. Targeted priority searches for “40 solution dice,” “105-sided dice,” author names, and exact source returned the original conjecture, but no matching subsequent resolution. Chao–Gabel–Larson–Nasr [arXiv:2408.10331v2](https://arxiv.org/html/2408.10331v2) Theorem 5.7 classifies n=2, not arbitrary n, and therefore has different scope. Square-sided unequal-size results and the p²q arbitrary-n count are also separate.

## 1. All candidate polynomials and rigorous bounds

The 105 face labels are positive integers, with repetition permitted; the associated die polynomial is the sum of x to those labels. In an n-dice game each die has exactly one factor x and is monic: their product is x^n S_105(x)^n with S_j=1+x+⋯+x^(j−1), so positive labels force order one at zero and the positive integral leading coefficients multiply to one. Dividing each die by x, its remaining polynomial is a product of the irreducible cyclotomic factors of S_105. Since Φ_3(1)=3, Φ_5(1)=5, Φ_7(1)=7, and the mixed factors evaluate to 1, the 105-size condition forces one of each prime factor. Let
\[
 F=\Phi_3\Phi_5\Phi_7\Phi_{15}^{a}\Phi_{21}^{b}\Phi_{35}^{c}\Phi_{105}^{d},
 \qquad D=\deg F=12+8a+12b+24c+48d .
\]
The exponents a,b,c,d are nonnegative integers. Because F has nonnegative integer coefficients and F(1)=105, it has at most 105 nonzero terms. No nonzero root of a k-term polynomial has multiplicity k or more: the first k Euler derivatives (x d/dx)^j at a root ζ, for j=0,…,k−1, give a Vandermonde system in the distinct exponents with unknowns c_i ζ^(s_i). They cannot vanish simultaneously. Thus each exponent is at most 104, giving D≤9580.

We sharpen the domain by considering the first derivative at a primitive p-th root ζ, for p any of 3,5,7. The polynomial is reciprocal, so the nonnegative coefficients satisfy
\[
 |F'(\zeta)|\le \sum_n n[x^n]F=\frac{105D}{2}.
\]
Exactly one factor Φ_p vanishes at ζ. Thus its derivative is multiplied by the ordinary values of every other cyclotomic factor. For any distinct primes p,q, we have
\[
 \Phi_{pq}(\zeta)=q\,\frac{1-\zeta}{1-\zeta^q}.
\]
This follows by taking the limit in (1−x^(pq))(1−x)/[(1−x^p)(1−x^q)]. Its absolute norm in Q(ζ) is q^(p−1), as ζ↦ζ^q permutes the conjugates. All remaining nonzero factors (also Φ_p' at ζ) have absolute norm at least one since they are nonzero algebraic integers. Taking norms of F'(ζ) and applying the derivative estimate at every conjugate gives
\[
 5^a 7^b\le105D/2,\qquad 3^a 7^c\le105D/2,\qquad
 3^b 5^c\le105D/2.
\]
In particular 105D/2≤502950 forces a≤8,b≤6,c≤6. Finally [x]F=3−a−b−c+d, so d≥max(0,a+b+c−3).

## 2. Exact coefficient test

The rational power expansion for F is the product of (1−x^k)^(e_k) for the index list k=(1,3,5,7,15,21,35,105) and exponent list
\[
 e=(a+b+c-d-3,\ 1-a-b+d,\ 1-a-c+d,\ 1-b-c+d,\ a-d,\ b-d,\ c-d,\ d).
\]
The exponents follow directly from the cyclotomic formula. The integer coefficients f_n satisfy
\[
 f_0=1,\qquad n f_n=-\sum_k e_k k \sum_{\substack{j\ge1\\jk\le n}} f_{n-jk},
\]
by multiplying the logarithmic derivative xF'/F by F and extracting [x^n]. The inner sum is the sum of earlier coefficients in the residue n mod k and is maintained incrementally; all arithmetic is exact. Because F is reciprocal with even degree D, it is nonnegative iff it is nonnegative through D/2. If the cumulative sum through any degree below this midpoint exceeds 105/2 before any negative term occurs, the hypothetical nonnegative F would have mass >105 by reciprocity, so it can also be rejected early. At the midpoint the total is 2Σ_(n<D/2) f_n+f_(D/2).

Here is the complete self-contained verification code (Python 3), also available as a [Python script](../replay/213/replay-1.py):

~~~python
from itertools import product
K = (1, 3, 5, 7, 15, 21, 35, 105)
Dmax = 12 + 104*(8+12+24+48)
ceiling = 105*Dmax//2

def norm_bound(a,b,c):
    return max(5**a*7**b, 3**a*7**c, 3**b*5**c)

def accept(a,b,c,d):
    D = 12+8*a+12*b+24*c+48*d
    if norm_bound(a,b,c) > 105*D//2:
        return False
    e = (a+b+c-d-3, 1-a-b+d, 1-a-c+d, 1-b-c+d,
         a-d, b-d, c-d, d)
    accum = [[1]+[0]*(k-1) for k in K]
    half = 1
    for n in range(1,D//2+1):
        s = -sum(v*k*row[n%k] for k,v,row in zip(K,e,accum))
        f, rem = divmod(s,n)
        assert rem == 0
        if f < 0:
            return False
        if n == D//2:
            return 2*half+f == 105
        half += f
        if 2*half > 105:
            return False
        for k,row in zip(K,accum):
            row[n%k] += f
    raise AssertionError

tested = 0
solutions = []
for a,b,c in product(range(9),range(7),range(7)):
    if norm_bound(a,b,c)>ceiling:
        continue
    for d in range(max(0,a+b+c-3),105):
        tested += 1
        if accept(a,b,c,d):
            solutions.append((a,b,c,d))
assert tested == 19638
assert len(solutions) == 40
print(solutions)
~~~

The surviving exponent quadruples, using a four-digit abbreviation, are:
- a=0: 0000, 0010, 0020, 0100, 0110, 0111, 0120, 0121, 0200, 0210, 0211, 0221.
- a=1: 1000, 1010, 1011, 1020, 1021, 1100, 1101, 1110, 1111, 1121, 1122, 1200, 1201, 1211, 1212, 1222.
- a=2: 2000, 2010, 2011, 2021, 2100, 2101, 2111, 2112, 2122, 2201, 2212, 2223.

## 3. Every survivor occurs in an actual game

The frequency condition for a set of qualifying dice of equal size 105 is that each of the four mixed exponents has average 1; the three prime exponents are already fixed. Use offset vector (a−1,b−1,c−1,d−1). The first three positive and negative coordinate vectors are supplied by, respectively, 2111/0111, 1211/1011, 1121/1101; the negative fourth vector by 1110. The positive fourth vector is the sum of offsets of 1122 and 1101, since their first three offsets are opposite and their fourth offsets sum to 1. These eight generators of coordinate adjustments use surviving nonnegative dice only. For any given survivor, add dice supplied by these generators to cancel each coordinate of its offset. The resulting game has balance zero, hence exactly the desired sum frequencies. Distinct tuples give distinct die label multisets by unique factorization. This proves that the 40 survivors, not just at most 40, are exactly the individual solution dice.

## Independent direct coefficient replay

A separate replay used direct formal multiplication and geometric summation for each factor, not the logarithmic derivative recurrence. Of the 19,638 globally bounded candidates, 14,669 survived the sharper actual-degree norm bound, and 47 survived coefficient and half-mass tests through degree 12 (or the last coefficient before the midpoint for shorter polynomials). Expanding all 47 through their exact midpoint gave the same 40 listed survivors and checked total mass 105 by reciprocity for each. Both replays passed.
