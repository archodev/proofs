# Classification of two-prime Δ-primitive integers

**Primary source:** [original statement](https://arxiv.org/html/2605.25264).

**Scope:** Conj. 5.14: the only Δ-primitive integers with exactly two prime divisors are 24 and 40.

**Replay:** [004-proof-block-1.py](../replay/004-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Full elementary proof of Schvöllner's Conjecture 5.14.** The only Δ-primitive integers supported on exactly two primes are 24 and 40. In fact the Δ integers supported on exactly two primes are precisely \(2^{2a+3}3^{2b+1}\) and \(2^{2a+3}5^{2b+1}\), for \(a,b\ge0\).

Sources: [Schvöllner, *The Δ property: a bridge between split graphs and Number Theory*, arXiv:2605.25264, Proposition 2.3 and Conjecture 5.14](https://arxiv.org/html/2605.25264); [MathDB problem 374931](https://mathdb.com/p/374931/the-two-prime-primitive-number-conjecture). Limited public searching turned up the source and follow-up work on rational Δ-triples and the separate primitive-square conjecture, not a prior proof of Conjecture 5.14. No novelty certification or external disclosure.

## 1. A fully split factor pair must participate

Write \(D(a,b)=|a-b|\) for an unordered factor pair \(ab=n\). A Δ-witness is an equality \(D_0=D_1+D_2\) of three positive such differences, counted with occurrences (the summands can be equal). The pair \((1,n)\) cannot participate: \(n-1\) exceeds the sum of any two differences from nontrivial pairs (each is at most \(n/2-2\)), and cannot be a summand because it is the greatest difference. For a prime \(r\mid n\), call a participating pair r-unmixed if exactly one of its factors is divisible by \(r\). Equivalently, its difference is not divisible by \(r\).

If a Δ-witness for a primitive \(n\) contains no r-unmixed pair for a prime \(r\mid n\), divide both factors in each pair by \(r\). All differences are divided by \(r\), still positive, furnishing a Δ-witness of \(n/r^2\ge2\), contradiction. If precisely one of the three occurrences is r-unmixed, the additive equality contradicts reduction modulo \(r\). Thus at least two occurrences are r-unmixed.

Take \(n=p^Xq^Y\) with distinct primes and \(X,Y\ge1\). The sets of p-unmixed and q-unmixed occurrences must intersect. A pair unmixed in both primes is necessarily \((1,n)\) or \((p^X,q^Y)\); the former was excluded. Call the latter pair fully split; it therefore appears in every witness to a primitive two-prime number.

## 2. The repeated fully split pair

If the fully split pair occurs twice, it gives both summands (neither summand can equal their sum). The result difference is \(2|p^X-q^Y|\). For any odd \(r\in\{p,q\}\), this result is again r-unmixed because the original fully split difference is coprime to \(pq\). If both primes were odd, the result would be fully split, impossible. Thus rename the primes so that \(p=2\) and \(q\) is odd. The result is 2-mixed and q-unmixed. Put \(Q=q^Y\). Its factor pair is \((2^iQ,2^j)\) for \(i,j\ge1\) with \(i+j=X\). Its required difference gives
\[
|2^{i-1}Q-2^{j-1}|=|2^{i+j}-Q|.
\]
We can remove the absolute values in the displayed order. If \(Q>2^{i+j}\), the left expression before absolute values is positive, and the equation would give \((2^{i-1}-1)Q=2^{j-1}-2^{i+j}<0\). Thus \(Q<2^{i+j}\) (it cannot equal an even power of two). If the left expression were negative, the equation would give \((1-2^{i-1})Q=2^{i+j}-2^{j-1}>0\), also impossible. The equation is now
\[
2^{i-1}Q-2^{j-1}=2^{i+j}-Q.
\]
The right side is odd, so precisely one of \(i,j\) is one. If \(i=1\), the equation gives \(2Q=5\cdot2^{j-1}\), hence \(j=2,Q=5\). If \(j=1\), then \(Q-1=2^{i-1}(4-Q)\); positivity forces \(Q=3\) and then \(i=2\). Hence \(n\in\{24,40\}\). This also reproves the paper's elementary Lemma 5.10 for any odd \(Q\) without additional assumptions.

## 3. The fully split pair occurs once

Since each unmixed occurrence set has size at least two, and their intersection is exactly the fully split occurrence, each set has size two. Thus of the two other factor pairs, one is p-unmixed but q-mixed, and the other is q-unmixed but p-mixed. We can choose positive powers \(u,v\) of \(p\) and \(s,t\) of \(q\), with \(u,v,s,t\ge2\), to write the three pairs as
\[
(uv,st),\qquad (uvs,t),\qquad(stu,v).
\]
Here \(uv=p^X,st=q^Y\). Taking signs according to the difference equation, and multiplying the entire equation by \(-1\) if needed, gives
\[
(uv-st)+\eta(uvs-t)+\theta(stu-v)=0,\qquad \eta,\theta\in\{1,-1\}.
\]
When \(\eta=\theta=1\), the left side is \((u+us-1)v+(us-s-1)t>0\); when \(\eta=\theta=-1\), it is \(-(us-u-1)v-(us+s-1)t<0\). Thus the signs are opposite, and rearrangement yields
\[
A v=B t,\qquad A=us+1+\varepsilon u,\quad B=us+1+\varepsilon s,\quad \varepsilon=\pm1.
\]
Swapping \(p,q\) if necessary swaps \(u,s\) and \(v,t\), leaving the sign and this equation invariant; assume \(u<s\), which is a strict inequality since distinct prime powers cannot be equal. Since \(\gcd(v,t)=1\), putting \(g=\gcd(A,B)\) yields \(v=B/g\), \(t=A/g\). Moreover \(g\mid (B-A)\), so \(1\le g\le s-u\). In either sign case,
\[
v=\frac{B}{g}\ \ge\ \frac{(u-1)s+1}{s-u}>u-1.
\]
In particular \(v\ge u\), and \(u\mid v\) because both are powers of the same prime.

We first show \(t<s\). Otherwise \(s\mid t\), and therefore \(s\mid A\), giving \(s\mid (1+\varepsilon u)\). Since \(s>u\ge2\), only \(\varepsilon=1\) and \(s=u+1\) are possible. Then \(g=1\), \(B=s^2+1\), and \(u\mid v=B\) implies \(u\mid2\). But \(u=2,s=3\) would give \(v=10\), not a power of 2. Hence \(t<s\) holds, and \(t\mid s\). In particular \(t\mid 1+\varepsilon u\), because \(t\mid A\).

If \(\varepsilon=-1\), then \(B<A\), so \(u\le v<t\), whereas \(t\mid u-1\). Contradiction.

If \(\varepsilon=1\), then \(v>((us)/(s-u))>u\), so \(v\ge2u\) since \(v/u\) is a prime power. Also \(t\mid u+1\) and \(B/A<1+1/u\), giving
\[
2u\le v=\frac BA\,t < (1+1/u)(u+1)=u+2+1/u.
\]
For integer \(u\ge2\) this implies \(u=2\), then \(v=4\) and \(t=3\) (as \(t\ge2\) divides \(u+1\)). The equation \(4(2s+3)=3(3s+1)\) gives \(s=9\). Thus \(n=uvst=216\), which is not primitive because \(216=3^2\cdot24\). Indeed this exceptional witness is \(216/3-3=69=(216/4-4)+(216/8-8)=50+19\); it shows why one must use the arithmetic primitivity definition, not merely absence of a common factor in a single witness.

## 4. Verification and square closure

For 24 the divisor triple is \((2,3,3)\), giving \(10=5+5\); for 40 it is \((4,5,5)\), giving \(6=3+3\). Their only nontrivial square divisors are 4, and the remaining numbers 6 and 10 have positive factor differences \(\{1,5\}\) and \(\{3,9\}\) respectively, neither admitting an additive relation. So 24 and 40 are both Δ-primitive. Sections 1–3 prove there are no others on exactly two primes.

For the stronger classification, multiplying both factors in each witness pair by \(d\) proves that \(d^2n\) is Δ whenever \(n\) is. Conversely repeatedly divide a Δ number by a square whenever possible while staying Δ; the strictly decreasing process stops at a Δ-primitive. A prime power cannot be Δ: otherwise its descended primitive would still be a prime power, and the r-unmixed argument of §1 would require two occurrences of its only unmixed pair, the forbidden trivial pair. Therefore a two-prime Δ number descends to 24 or 40, not to a prime power. Its square multiplier uses only primes from that two-prime support, proving the formula at the top. No computational bound was used.

## Exact arithmetic check (not used in the proof)

The following direct check of the reduced equation finds only (u,v,s,t,ε)=(2,4,9,3,+1) when the prime bases are below 400 and the exponents of u and s are at most 35. The mathematical proof above has no such bounds.

```python
from math import gcd, isqrt

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def positive_power(n,p):
    if n < p: return False
    while n % p == 0: n //= p
    return n == 1

primes = [p for p in range(2,400) if prime(p)]
for i,p in enumerate(primes):
    for q in primes[i+1:]:
        for a in range(1,36):
            u = p**a
            for d in range(1,36):
                s = q**d
                for eps in (1,-1):
                    A, B = u*s+1+eps*u, u*s+1+eps*s
                    if B%p or A%q: continue
                    g = gcd(A,B)
                    v,t = B//g,A//g
                    if positive_power(v,p) and positive_power(t,q):
                        print(u,v,s,t,eps,u*v*s*t)
```
