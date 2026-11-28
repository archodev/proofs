# All gcd-normalized values of the Vieta expression

**Primary source:** [original statement](https://arxiv.org/html/2605.19083#S4.SS1).

**Scope:** Conj. 4.2: the exact sets of normalized values are {1,5}, {2,3}, and {4,8} for k=3,4,6 respectively.

Source: [Fibonacci Numbers and Vieta Jumping for a Rational Diophantine Equation, arXiv:2605.19083v2, §4.1, Conjecture 4.2](https://arxiv.org/html/2605.19083#S4.SS1). For positive integers a,b with (a+2)/b+(b+2)/a=k an integer, the exact values of T=2(a+b)/gcd(a,b)^2 are {1,5} for k=3, {2,3} for k=4, and {4,8} for k=6.

**Proof.** Clearing denominators gives a²+b²+2(a+b)=kab. The left side divided by ab is strictly greater than 2, so k≥3. If a>b, the other root a'=kb−2−a=b(b+2)/a is a positive integer, and a'<a because a²≥(b+1)²>b(b+2). Swapping if needed and applying the step repeatedly decreases a+b to a diagonal solution; a diagonal solution has a=b=4/(k−2). Consequently k∈{3,4,6}. This repeats the source's qualifying descent in a concise form.

Now put d=gcd(a,b), u=a/d, v=b/d, and s=u+v. Then
```
T = 2s/d = k uv−u²−v² = (k+2)uv−s².
```
In particular T is a positive integer and T divides 2s; also gcd(T,uv)=gcd(s²,uv)=1 because gcd(u,v)=1. Thus T divides 2(k+2)uv and therefore T divides 2(k+2). Coprimality leaves two parity cases: both u,v odd, or opposite parity.

- k=3: T is odd in either parity case by the expression k uv−u²−v². Its only possible values as a divisor of 10 are 1 and 5.
- k=4: In the opposite-parity case, T is 3 modulo 4, leaving only 3 among divisors of 12. If both are odd, T is 2 modulo 8 (odd squares are 1 modulo 8), leaving only 2.
- k=6: Opposite parity gives T≡3 modulo 4, which no positive divisor of 16 satisfies. If both are odd, 8uv≡8 modulo 16, while s²≡0 or 4 modulo 16. Thus T≡8 or 4 modulo 16, leaving exactly 8 or 4 among divisors of 16.

The diagonal and its first jump realize both values in each case: (4,4) and (4,6) for k=3; (2,2) and (2,4) for k=4; (1,1) and (1,3) for k=6, in value order as stated. This proves the conjecture for all solutions without solving recurrences. The core divisibility extends to integer shifts r>0: r(a+b)/gcd(a,b)^2 is a positive divisor of r(k+2) for every positive solution of (a+r)/b+(b+r)/a=k.

Private independent proof found November 28, 2026 UTC; check public priority separately before making a novelty claim.

Replay check: For each (k,a0)=(3,4),(4,2),(6,1), start a=b=a0 and apply (a,b)←(b,kb−2−a) for 200 pairs. Exact integer equation checks and gcd normalization recover [1,5], [2,3], and [4,8], respectively. This is a sanity check, not a step of the proof. Exact-title/identifier citation searches and literal searches of the Crab Research mathematics list and EvidencePress homepage disclosed no prior resolution; this is limited screening, not a priority guarantee.
