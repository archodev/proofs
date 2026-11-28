# Norm-power representation counts: the stated classifications fail, and a corrected exact test

**Status: complete answers to both posed clauses in MO504747 and their stronger revision MO504842, as a single source bundle.** Both versions of (A) are false as printed, and the nonpolynomial criterion fails in both directions even under the original answer's own restricted hypotheses. The revised (A) becomes valid in every stated case upon correcting a unit factor. An exact uniform ordinary/ray-class formula gives a finite necessary-and-sufficient polynomiality test for all odd primes \(p\) and represented \(m\).

Sources: [John C, MO504747](https://mathoverflow.net/questions/504747/the-number-of-integer-solutions-x-y-to-x2py2-mn-is-not-a-polynomial), Dec. 8, 2025, and the same author's [revised follow-up MO504842](https://mathoverflow.net/questions/504842/the-number-of-solutions-to-x2py2-mn-is-a-polynomial-for-some-m), Dec. 10, edited Dec. 11. The latter adds a factor for even \(m\) at \(p=7\), splits (A) into five cases, and extends the nonpolynomial disjunction to \(p\equiv7\bmod8,\ p\ne7,\ 2\mid m\). Hence the older \(p=7\) mistake alone is not a novel resolution of the latest question. The original [Achim Krause answer](https://mathoverflow.net/questions/504747/the-number-of-integer-solutions-x-y-to-x2py2-mn-is-not-a-polynomial) treats the ideal-class counting method when \(p\equiv1\bmod4\) and \(m\) is odd and prime to \(p\), expressly leaves polynomiality undecided, and tentatively identifies \(g_p(q)\) with a class order; that identification is false because the definition includes nonprimitive representations. The revised primary currently displays no answers. Targeted exact source and witness searches, including problem trackers, did not identify an earlier resolution of the revised claims. Internal ID search found only the live controller dispatch for the original.

## Definitions and universal class formula

Write \(A_n(m)=\#\{(x,y)\in\mathbb Z^2:x^2+py^2=m^n\}\), for odd prime \(p\), positive integer \(m\), and \(A_1(m)>0\). Write \(S(m)\) for the odd split rational primes dividing \(m\), \(e_q=v_q(m)\), \(\sigma_p(m)=\sum_{q\in S(m)}e_q\), and
\[
g_p(q)=\gcd\{k\ge1:x^2+py^2=q^k \text{ has an integer solution with }y\ne0\}.
\]

Let \(K=\mathbb Q(\sqrt{-p})\), \(\mathcal O=\mathcal O_K\), and \(R=\mathbb Z[\sqrt{-p}]\). If \(p\equiv1\bmod4\), \(R=\mathcal O\). Otherwise \(R=\mathbb Z+2\mathcal O\). Use the ordinary ideal class group \(G\), except when \(p\equiv3\bmod4\) and \(m\) is odd: in that case use the ray class group of modulus \(2\mathcal O\), so an integral ideal coprime to 2 is trivial exactly when it has a generator congruent to \(1\bmod 2\mathcal O\). In that ray case any generator lying in \(R\) necessarily has residue 1, since its norm is odd. The subgroup of units congruent to 1 then has order 2, including at \(p=3\), where the other four units reduce to the other two elements of \(\mathbb F_4^\times\).

When \(p\equiv3\bmod4\) and \(m\) is even, the conductor condition is instead local on the exponents of primes over 2. If \(p\equiv3\bmod8\), 2 is inert and any norm-even element is in \(2\mathcal O\), so there is no further restriction. If \(p\equiv7\bmod8\), 2 splits, \(\mathcal O/2\mathcal O\simeq\mathbb F_2\times\mathbb F_2\), and \(R\) maps to its diagonal. A norm-even element has at least one zero coordinate, so to lie in \(R\) it must have both zero coordinates. Thus each of the two split ideal exponents at 2 is at least 1.

For every split \(q\mid m\), including 2 when applicable, pick a prime \(\mathfrak q\) above it and set \(c_q=[\mathfrak q]\in G\). Its conjugate has inverse class because their product \((q)\) has trivial class (also modulo 2 whenever a ray group is used, since then \(q\) is odd). Set \(l_q=1\) for \(q=2\) split and \(l_q=0\) for all other split primes. Let \(g\) be the product in \(G\) of \([\mathfrak r]^{e_r}\) over ramified rational primes \(r\mid m\) with their unique prime ideals \(\mathfrak r\). Inert factors have even \(e_r\), by \(A_1(m)>0\), and contribute only rational principal ideals (also ray-trivial when used). Unique factorization of ideals and the preceding local restrictions now give the exact formula
\[
A_n(m)=w\cdot\#\left\{(j_q)_q:
 l_q\le j_q\le ne_q-l_q,\quad
 g^n\prod_{q\ {\rm split}}c_q^{\,2j_q-ne_q}=1\right\}. \tag{1}
\]
Here \(w=6\) if \(p=3\) and \(m\) is even (all Eisenstein units then allowed), and \(w=2\) otherwise. Each admissible ideal has exactly \(w\) permitted generators, all with the same positive norm, and \(\alpha=x+y\sqrt{-p}\) identifies these generators with the integer solutions. In the even split-2 case \(e_2\ge2\) because \(m\) is represented, so the stated exponent interval is nonempty.

Formula (1) provides both a universal quasipolynomial and a precise finite polynomiality test: let \(L\) be the exponent of \(G\) and enumerate \(n\bmod L\) and \(j_q\bmod L\) in the group constraint. On any fixed class \(n\bmod L\), each permitted residue \(r\) in coordinate \(q\) occurs
\[
\left\lfloor\frac{ne_q-l_q-r}{L}\right\rfloor-
\left\lfloor\frac{l_q-1-r}{L}\right\rfloor
\]
times. These are affine functions of \(n\) within that residue class, for every \(n\ge1\). Multiplying across split primes and summing over the allowed residue tuples gives explicit rational polynomials of degree at most the number of split primes. The count is a polynomial if and only if these finitely many constituent polynomials agree (equivalently evaluate each sufficiently many points to identify it). This correctly incorporates the conductor, the prime 2, the unit group, and possible cancellation of ideal classes among distinct primes.

A useful exact simplification: the full product \(w\prod_{q\ \mathrm{split}}(ne_q+1-2l_q)\) is attained for every \(n\) if and only if \(c_q^2=1\) for each split \(q\mid m\). Sufficiency: all allocations have the same class expression, and one allocation is feasible for each \(n\) by raising an initial representing element to the \(n\)-th power. Necessity: for large \(n\) every coordinate interval contains two consecutive integers, so if all allocations are feasible then changing one coordinate by one forces its squared class to be trivial.

## Counterexamples to (A), and complete correction of the revised (A)

**Original (A).** For \(p=7,\ m=44\), the sole odd split prime of \(m\) is \(11\) of exponent 1, and \(44=4^2+7\cdot2^2\); the Jacobi branch is positive. The printed formula predicts \(A_2=6\). Direct nonnegative-coordinate representatives of norm 1936 are
\[
(44,0),\ (37,9),\ (33,11),\ (19,15),\ (12,16),
\]
giving \(A_2=18\) with all signs. In fact \(A_n=2(2n-1)(n+1)\) by (1); the two relevant split ideals at 2 and at 11 are principal, generated on one branch by \((1+\sqrt{-7})/2\) of norm 2 and \(2+\sqrt{-7}\) of norm 11. The follow-up already explicitly repairs the missing split-2 factor at \(p=7\).

**Revised (A), case 5.** Take \(p=3,\ m=196=4\cdot7^2=13^2+3\cdot3^2\). Then \(\sigma_p(m)=2>1\) and \(m\) is even. The formula in the revision predicts \(2(2n+1)\). Actually \(A_n=6(2n+1)\): in the Eisenstein ring the class group is trivial, 2 is inert, 7 splits, and all six generators of each ideal land in \(R\) at even norm. Already \(A_1=18\), not 6. The order is norm-Euclidean: with basis \(1,(1+\sqrt{-3})/2\), round the two coefficients of any field quotient; the remainder after rounding has norm at most \(3/4<1\). This justifies triviality without a class-number table.

**Complete correction.** In the five stated cases of the revised (A), use its product unchanged except replace the leading factor \(2\) by \(6\) when \(p=3\) and \(m\) is even. The Jacobi test is always 1 under the assumed representability, because every odd inert prime away from \(p\) has even valuation in \(m\) and every split prime contributes 1. The proof that (1) gives the full product in each stated case is:
- Case 1, \(p=7\): the maximal order has class number 1, e.g. the only reduced primitive positive form of discriminant \(-7\) has first coefficient \(a\le\sqrt{7/3}<2\). If \(m\) is odd, the split residue group at 2 is trivial on units, so the ray class group is the same as the ordinary class group. If \(m\) is even, (1) requires both split 2 exponents to be positive and gives precisely \(ne_2-1\).
- Case 2, \(p\equiv7\bmod8\) and \(m\) odd with \(\sigma_p(m)\le1\): again the ray condition is automatic since \((\mathcal O/2)^\times=1\). If there is one split odd prime of exponent 1, its class must be trivial by \(A_1(m)>0\) because inert factors are trivial and the only odd ramified prime \(p\) is generated by \(\sqrt{-p}\).
- Case 3, class number 2: this forces \(p\equiv1\bmod4\), hence no conductor. For \(p\equiv3\bmod4\), the discriminant is \(-p\) and there is no nonprincipal reduced form equal to its inverse. Indeed a reduced form \([a,b,c]\) of order dividing 2 must have \(b=0\), \(b=a\), or \(a=c\) by uniqueness of reduced representatives and inversion \(b\mapsto-b\). Odd discriminant excludes \(b=0\). For \(b=a\), \(p=a(4c-a)\) and the reduced bound gives \(a=1\), hence the principal form. For \(a=c\), \(p=(2a-b)(2a+b)\) and \(0\le b\le a\), forcing \(a=b=1\), again principal (at \(p=3\)). In the ordinary class group of order 2 every squared split class is trivial.
- Case 4, \(p>3,\ p\not\equiv7\bmod8,\ \sigma_p(m)\le1\): with \(m\) odd the same argument as case 2 works in the ordinary or ray group, since \(\sqrt{-p}\equiv1\bmod2\mathcal O\) when any ray group is used. With \(m\) even, 2 is inert if \(p\equiv3\bmod8\), so adds no varying ideal class, or ramified if \(p\equiv1\bmod4\), so contributes a class of order at most 2. The existence of a representation at \(n=1\) then forces the sole possible odd split prime of exponent 1 to have class of order at most 2 as well. Units contribute 2.
- Case 5, \(p=3\): the ordinary group is trivial by norm-Euclideanity. When \(m\) is odd, the ray class group at 2 is also trivial because the units surject onto \(\mathbb F_4^\times\) (or multiply any generator to residue 1); only two units preserve residue 1. When \(m\) is even, 2 is inert and all six units are allowed as in the counterexample.

## The proposed polynomiality criterion fails in both directions

First, for any odd split \(q\), let \(h\) be the order of \([\mathfrak q]\) in the ordinary class group if \(p\equiv1\bmod4\) or in the ray class group modulo 2 otherwise (the norms \(q^k\) are odd). Then
\[
g_p(q)=\gcd(h,2).
\]
For a norm-\(q^k\) element in \(R\) with nonzero \(y\), the two ideal exponents \(a,b\) have \(a+b=k\) and \(a-b\) is a nonzero multiple of \(h\). If \(a=b\), the element is a rational generator times a unit preserving \(R\) at odd norm, necessarily \(\pm q^a\), giving \(y=0\); the converse is clear. Thus every \(k\) is divisible by \(\gcd(h,2)\). Conversely the principal (or ray-principal) ideal \(\mathfrak q^h\) has a permitted nonrational generator, and multiplication by \(q\) gives another permitted nonrational generator of norm \(q^{h+2}\). This proves the equality, correcting the original answer's tentative identification. In particular \(g_p(q)\) can discard substantial class information.

**Nonpolynomial even when every divisibility condition holds:** \(p=17,\ m=3^6=729=24^2+17\cdot3^2\). The split 3 prime has class order 4: \(8+\sqrt{-17}\) has norm \(3^4\) and is not divisible by rational 3, so generates one prime's fourth power; there is no norm-3 element, and the only norm-9 elements are \(\pm3\) with equal prime exponents. Thus \(g_{17}(3)=2\mid6\), and the revised nonpolynomial disjunction does not apply. But (1) gives
\[
A_n=2\,\#\{0\le j\le6n:2j-6n\equiv0\bmod4\}
=2+4\lfloor3n/2\rfloor,
\]
which is \(6n+2\) for even \(n\) and \(6n\) for odd \(n\), not a polynomial. This refutes original case (C), the implication that original (D) lists all nonpolynomial cases, and the analogous direction of revised (B).

**Polynomial despite failure of the divisibilities:** \(p=5,\ m=21=4^2+5\). The primes 3 and 7 both split and their chosen prime ideals have class order 2: there are no elements of norms 3 or 7, whereas \(2+\sqrt{-5}\) and \(2+3\sqrt{-5}\) have norms 9 and 49 and are not divisible by the corresponding rational prime. Norm 21 gives that their classes, of order 2, are equal. In particular both \(g_5\)'s are 2 and neither divides the exponent 1 in \(m\). Nevertheless all allocations have trivial combined class, so \(A_n=2(n+1)^2\). This disproves the sufficiency of original (D) and the corresponding revised (B) direction without relying on the conductor.

**Both behaviors in the extra split-2 disjunct:** \(p=23\), and \(m=4^s\). The prime 2 splits since the minimal polynomial \(X^2-X+6\) of \((1+\sqrt{-23})/2\) reduces to \(X(X-1)\). Its chosen prime ideal has class order 3: there is no norm-2 element even allowing integral or same-parity half-integral coordinates, and \((3+\sqrt{-23})/2\) has norm 8 and is not divisible by rational 2 in \(\mathcal O\), generating one of the prime cubes. The integer-coefficient restriction gives \(1\le j\le2sn-1\); the class condition is \(j\equiv sn\bmod3\). Thus
\[
A_n(4^s)=2+4\lfloor(sn-1)/3\rfloor.
\]
At \(s=4\), \(m=256=7^2+23\cdot3^2\), this is nonpolynomial despite \(S(m)=\varnothing\), another original counterexample (its revised status is already covered). At \(s=6\), \(m=4096=28^2+23\cdot12^2\), it is \(8n-2\), a polynomial despite satisfying the revised (B) disjunct \(p\ne7,\ p\equiv7\bmod8,\ 2\mid m\). These examples all have \(y\ne0\) in some representation of \(m\) itself.

## Independent finite arithmetic sanity replay

This enumerates every nonnegative-coordinate solution in small representative cases and weights each by its sign multiplicity. It is supplemental to the all-\(n\) proofs.

```python
from math import isqrt
def reps(p,N):
    out=[]
    for y in range(isqrt(N//p)+1):
        x=isqrt(N-p*y*y)
        if x*x+p*y*y==N: out.append((x,y))
    return out
def count(p,m,n):
    return sum((1+(x>0))*(1+(y>0)) for x,y in reps(p,m**n))
cases=[
  (7,44,lambda n:2*(2*n-1)*(n+1),3),
  (3,196,lambda n:6*(2*n+1),3),
  (17,729,lambda n:2+4*(3*n//2),3),
  (5,21,lambda n:2*(n+1)**2,4),
  (23,256,lambda n:2+4*((4*n-1)//3),3),
  (23,4096,lambda n:8*n-2,2),
]
for p,m,f,N in cases:
    values=[count(p,m,n) for n in range(1,N+1)]
    assert values==[f(n) for n in range(1,N+1)]
    print(p,m,values)
assert reps(7,44**2)==[(44,0),(37,9),(33,11),(19,15),(12,16)]
```
