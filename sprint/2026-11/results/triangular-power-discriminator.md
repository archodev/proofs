# Triangular-exponent discriminator: exact formula and full power-of-two clause

**Source.** Zhi-Wei Sun, [MathOverflow 507271](https://mathoverflow.net/questions/507271/least-m-in-mathbb-z-such-that-akk-1-2-1-le-k-le-n-are-incongruent), posted January 21, 2026, asks about the least modulus (s_a(n)) making (a^{k(k-1)/2}), (1\le k\le n), distinct. In explicit clause (iii), for every fixed integer (a\equiv\pm3\pmod8), infinitely many (s_a(n)) are powers of two. **Clause (iii) is proved below, unconditionally and uniformly in (a).** The source also asks to determine (s_a(n)) explicitly; we give a divisor formula for the entire prefix length of each modulus, and an explicit finite search limit. This note does not claim the universal ratio limit (i) or the entire exception bound (ii).

**Priority (updated with live API).** The cached direct page showed zero answers, but an active listing exposed a newer answer. The official Stack Exchange API shows [Mauricio Montiel, answer 518287](https://mathoverflow.net/a/518287), posted November 28, 2026 at 17:52 UTC, before this proof. Montiel's answer gives the complementary-divisor formula for unit moduli, discusses Fermat/Proth-prime obstructions to (i), and says (i) is plausible for ±2. It explicitly does not solve (i), does not treat (ii), and does not address (iii). Credit the unit formula and the stated Fermat/Proth obstruction to Montiel; the nonunit shifted formula, uniform progression proving (iii), safe-prime characterization in base 2, and converse directions for bases ±3 are absent from his answer. The private notes had no 507271 before this sprint; no further matching prior for (iii) surfaced. Do not treat the ratio reductions as a solve of (i).

## Exact collision formula for any modulus

Use zero-based indices and set (T_i=i(i+1)/2). Write (m=m_0m_1), where (m_0) is the largest divisor of (m) coprime to (a); all primes of (m_1) divide (a). Define (d=\operatorname{ord}_{m_0}(a)), with (d=1) if (m_0=1), and
[
K=\min\{i\ge0:T_i\ge \max_{p\mid m_1}\lceil v_p(m_1)/v_p(a)\rceil\}.
]
The empty maximum is zero. For (i<j) with (i<K), the residues (a^{T_i},a^{T_j}) have different truncated valuations at a prime of (m_1) that is not yet saturated at (i); they cannot be equal modulo (m). For (i,j\ge K), both residues vanish modulo (m_1), so equality modulo (m) is exactly (d\mid T_j-T_i).

Put (u=j-i), (v=j+i+1). The pairs to consider are positive opposite-parity (u,v) with (v\ge u+2K+1) and (2d\mid uv), and (j=(u+v-1)/2). Write (d=2^e t), (t) odd. If (O,E) are the odd and even factors of any pair, let (g=\gcd(O,t)), (h=2d/g). Then (g\mid O), (h\mid E). Conversely, an odd multiple of (g) paired with any positive multiple of (h) gives a valid divisibility. For each (g\mid t), the minimal pair of each given parity orientation is obtained by first making the smaller-position factor as small as possible, then minimizing the larger-position factor subject to the gap. The length (L_K(d)) of the longest initial injective prefix modulo (m) is therefore the following minimum over (g\mid t):
[
\frac12\min\left(
g+h\left\lceil\frac{g+2K+1}{h}\right\rceil-1,
\quad h+g\left[2\left\lceil\frac{h+2K+1-g}{2g}\right\rceil+1\right]-1
\right).
]
Indeed the first collision has later zero-based index (j=L_K(d)), so the first (j) terms (indices 0 through (j-1)) are distinct. In particular the formula is not a pairwise testing loop.

For (K=0), one simply sorts the complementary pair (g,h), since opposite parities guarantee the gap is at least 1. Thus
[
L_0(d)=\min_{g\mid t}(g+2d/g-1)/2.
]
In particular (L_0(2^e)=2^e), (L_0(d)=(d+1)/2) for odd prime (d), and generally the choice (g=t) gives (L_0(d)\le (t+2^{e+1}-1)/2); the AM–GM lower bound is (L_0(d)\ge \sqrt{2d}-1/2).

A finite search for (s_a(n)) scans (m) up to the following explicit bound and selects the first with (L_K(d)\ge n). Choose any odd prime (\ell\nmid a), let (d_0=\operatorname{ord}_\ell(a)), (c=v_\ell(a^{d_0}-1)), and take (r=c+\lceil\log_\ell(n^2)\rceil) for (n\ge2). The standard prime-power order lifting, obtained from the binomial theorem and (\ell\nmid d_0), gives (\operatorname{ord}_{\ell^r}(a)=d_0\ell^{r-c}\ge n^2). Therefore (s_a(n)\le\ell^r=O_a(n^2)). This does not provide the source's proposed sharp ratio.

## Full proof of (iii), with an explicit infinite progression

For every (a\equiv3) or (5\pmod8), and every integer (s\ge22) with (s\equiv22\pmod{30}), set (n=2^s). Then
[
s_a(n)=4n.
]
The 2-adic order of (a) modulo (2^r) is (2^{r-2}) for (r\ge3): (v_2(a^2-1)=3), and subsequent squaring increases this valuation by 1. (For (r=3) the initial order is 2.) Thus (4n) has order (n), precisely the desired injective prefix length.

We exclude (m<4n). An odd prime (q<4n) with (q\equiv1\pmod n) would be (n+1,2n+1,) or (3n+1). None is prime:
- (s\equiv22\pmod{30}) cannot be a power of 2 (positive powers have residues (2,4,8,16\pmod{30})). Therefore (s) has an odd divisor greater than one, and the sum-of-odd-powers factorization makes (2^s+1) composite.
- (s+1) is odd, so (2n+1) is divisible by 3.
- (s\equiv1\pmod3) and (2^s\equiv2\pmod7), so (3n+1) is divisible by 7.

There are two other excluded integers near (4n): (4n-1=2^{s+2}-1) is composite since (s+2) is even and greater than 2; (4n-5) is divisible by 11 since (s+2\equiv4\pmod{10}) and (2^4\equiv5\pmod{11}).

For any coprime factor (m_0\mid m<4n), the order (d=\operatorname{ord}_{m_0}(a)) has (e=v_2(d)\le s-1). Indeed CRT splits (d) as an lcm of prime-power orders; at an odd prime power the 2-part is bounded by that of (q-1), and the three prime exclusions above apply. The (2^r) factor has (r\le s+1), hence its order has 2-valuation at most (s-1) (also for (r=0,1,2)).

First let (m=m_0), so (K=0). If (2\le e\le s-1), using (d<4n) and (x=2^e\in[4,n/2]), the displayed upper bound on (L_0) gives (2L_0(d)\le4n/x+2x-1\le n+7<2n). The middle bound follows by convexity in (x>0): at either endpoint the expression before subtraction is (n+8). If (e=1), a length \(\ge n\) would force (t\ge2n-3\), hence (d\ge4n-6\). An even (m) has (\phi(m)\le m/2), so this is impossible. An odd composite (m) near (4n) has (m-\phi(m)\ge\sqrt m>5), using a smallest prime divisor, again impossible. A possible prime (m) must have (d=m-1) since (d>(m-1)/2); (v_2(d)=1) and (4n-6\le d\le4n-2) force (m=4n-5) or (4n-1), both excluded. If (e=0), for (m\ge3) the totient is even, so (d\le\phi(m)/2\le(m-1)/2\le 2n-1). Again (L_0\ge n) requires equality throughout and (m=4n-1) prime. The moduli 1 and 2 plainly have too few residues.

Finally let (m_1>1). Since (a) is odd, (m_1\ge3), so (d\le m_0<4n/3); also (K\le s+1), because each prime-power exponent in (m<2^{s+2}) is at most (s+1). Choose a sorted complementary divisor pair (u<v) attaining (L_0(d)=(u+v-1)/2). It satisfies (L_0(d)\le2n/3+4<n): for (e=0) use ((d+1)/2), for (e=1) use ((d/2+3)/2), and for (2\le e\le s-1) use the same convex upper bound (n/2+4) as above. If (v-u\ge2K+1), this already gives a valid collision after saturation. Otherwise (u\le\sqrt{2d}) and (v\le\sqrt{2d}+2K). Replace (v) by the least positive odd multiple (v'\ge u+2K+1) of (v), so (v'<u+2K+1+2v). This preserves parity and divisibility. The collision has later index
[
j=(u+v'-1)/2<u+v+K\le2\sqrt{2d}+3K<4\sqrt n+3(s+1)<n
]
for all (s\ge22). Thus every smaller (m) fails, completing the proof.

## What the ratio conjecture already entails: exact safe-prime reduction at base 2

Let \(p_1<p_2<\cdots\) be the safe primes \(p=2q+1\) with \(q\) prime, if there are infinitely many. The following conclusions do not assert their infinitude.

1. For every \(\epsilon>0\), for all sufficiently large \(n\), every modulus \(m\le(6-\epsilon)n\) that distinguishes the initial \(n\) terms for \(a=2\) is a safe prime.
2. Consequently, \(\liminf s_2(n)/n=4\) if and only if there are infinitely many safe primes (equivalently Sophie Germain primes). If there are only finitely many, \(\liminf s_2(n)/n\ge6\).
3. The full limit \(s_2(n)/n\to4\) holds if and only if the safe primes are infinite and \(p_{j+1}/p_j\to1\). Thus universal conjecture (i) includes an unresolved open prime-pair distribution statement even in base 2.

**Proof of 1.** We can assume \(0<\epsilon<1\). Decompose \(m=m_0m_1\) as above, so \(m_0\) is odd, \(m_1\) is a power of two, \(d=\operatorname{ord}_{m_0}(2)\), \(K=O(\log n)\). A distinguishing modulus in this range must have \(L_0(d)\ge n\). Otherwise an optimal complementary pair produces a collision before \(n\): if its gap is at least \(2K+1\) no change is needed, and if the gap is smaller, the odd-multiple construction above produces a collision with index at most \(2\sqrt{2d}+3K=O(\sqrt n+\log n)<n\). The case \(m_0=1\) is excluded since \(L_0(1)=1\).

Write \(d=2^e t\), \(t\) odd. If \(e\ge2\), put \(x=2^e\). We have
\[
2n\le 2L_0(d)\le t+2x-1,\qquad t\le(6-\epsilon)n/x.
\]
Since \(x\ge4\), this first gives \(x\ge n/4\), hence \(t=O(1)\), then \(x\ge n-O(1)\). By CRT some odd prime \(p\mid m_0\) already has \(v_2(\operatorname{ord}_{p}(2))=e\): passage to an odd prime power can only multiply the order by a power of that odd prime. Then \(p=hx+1\) with \(h\ge1\). Since eventually \(e\ge3\), \(p\equiv1\pmod8\); quadratic reciprocity gives \((2/p)=1\). Thus \(x\mid(p-1)/2\) and \(h\) is even. But \(p\le m\le(6-\epsilon)n\) and \(x\ge n-O(1)\) imply \(h<6\) eventually. So \(h=2\) or 4, and \(p=2^{e+b}+1\) with \(b=1\) or 2. The congruence \(2^{e+b}\equiv-1\pmod p\) implies \(\operatorname{ord}_p(2)\mid 2(e+b)\), contradicting \(\operatorname{ord}_p(2)\ge2^e\) as \(e\to\infty\).

Now \(e\le1\). If \(e=0\), \(L_0(d)\le(d+1)/2\), so \(D=2d\ge4n-2\). If \(e=1\), \(L_0(d)\le(d/2+3)/2\), so put \(D=d\ge4n-6\). In either case \(D\mid\lambda(m_0)\mid\phi(m_0)\), where \(\lambda\) is the Carmichael group exponent; in the odd-order case \(\lambda(m_0)\) is even, as \(-1\) has order two. The inequalities \(D\ge4n-6\), \(\phi(m_0)<m_0\le m\le(6-\epsilon)n<2D\) for large \(n\) force \(\lambda(m_0)=\phi(m_0)=D\), and \(m=m_0\) since \(m_0>m/2\). If odd \(m_0\) has two distinct prime divisors then the prime-power totients are all even, so their lcm (an upper bound on the group exponent) is at most \(\phi(m_0)/2\). Thus \(m=p^r\) for one odd prime \(p\).

If \(r\ge2\), \(p^{r-1}\mid d\) from \(D=\phi(m)\). Use the odd divisor \(g=p^{\lfloor r/2\rfloor}\) in the prefix formula; it is between \(m^{1/3}\) and \(\sqrt m\), so \(2L_0(d)\le\sqrt m+2m^{2/3}-1=o(n)\), impossible. Thus \(m=p\) is prime, with \(t=(p-1)/2\). If \(t\) is composite, let \(r_0\) be its smallest prime factor, \(3\le r_0\le\sqrt t\), and take \(g=t/r_0\) in the formula. This gives \(2L_0(d)\le t/3+4\sqrt t\), which is at most \(n+O(\sqrt n)<2n\). The case \(t=1\) would give the bounded modulus \(p=3\). Hence \(t=q\) is prime, proving 1.

**Proof of 2–3.** For a safe prime \(p=2q+1>5\) the order of \(2\bmod p\) is \(q\) or \(2q\): the divisors 1 and 2 are impossible. Hence the divisor formula gives exact maximum prefix length \((q+1)/2\) or \((q+3)/2\), respectively, namely \((p+1)/4\) or \((p+5)/4\). In particular a safe prime that distinguishes \(n\) satisfies \(p\ge4n-5\). The classification 1 now implies the unconditional \(\liminf\ge4\), and gives \(\liminf\ge6\) if the safe primes are finite. If they are infinite, put \(n\) equal to the exact maximum prefix length at each such prime in turn to get \(\liminf\le4\).

If the unbounded safe primes have consecutive ratios tending to 1, choose the least safe prime \(p\ge4n\). This \(p=(4+o(1))n\) distinguishes \(n\), giving the full limit. Conversely, if the full limit holds, for each sufficiently large \(n\) its minimizing modulus is a safe prime by 1. At \(n_j=\lfloor(p_j+5)/4\rfloor+1\), all safe primes at most \(p_j\) have prefix lengths smaller than \(n_j\). It follows that \(p_{j+1}\le s_2(n_j)=(4+o(1))n_j=(1+o(1))p_j\), as required.

## A small strengthening of the power-of-two clause

The same \(n=2^s\), \(s\equiv22\pmod{30}\) with \(s\ge22\), actually gives \(s_a(n)\ge4n\) simultaneously for *every* \(|a|>1\). For an arbitrary odd \(a\), the 2-power order always divides \(2^{r-2}\) for \(r\ge3\), since every odd square is \(1\bmod8\); the proof excluding \(m<4n\) is unchanged. For an even \(a\), \(m_0\) is odd, hence the odd-prime exclusion alone controls \(e\). If \(m_1>1\), use \(d\le m_0<2n\) in place of \(4n/3\) and, when \(e=0\) and \(m_0\ge3\), oddness of \(d\) yields \(d\le\phi(m_0)/2<m_0/2<n\). All \(e\) then give \(L_0(d)\le n/2+4\), and the same close-gap argument bounds the collision index by \(4\sqrt n+3(s+1)<n\). Hence \(\limsup s_a(n)/n\ge4\) for all bases. At modulus \(4n\), for odd \(a\not\equiv\pm3\pmod 8\) the order is at most \(n/2\) because \(a^2\equiv1\bmod16\); for even \(a\), the sequence is constant modulo \(4n\) from \(K\le s+2\) onward. Thus equality on this progression is exactly the \(\pm3\bmod8\) case.

## Exact Fermat-prime barrier at base \(3\) and \(-3\)

For either \(a=3\) or \(a=-3\),
\[
\liminf_{n\to\infty}\frac{s_a(n)}n=
\begin{cases}
1,&\text{if infinitely many Fermat primes exist},\\
4,&\text{if only finitely many Fermat primes exist}.
\end{cases}
\]
The full ratio limit 4 in either of these bases is equivalent to finiteness of the Fermat primes and infinitude of the safe primes with consecutive ratios tending to 1.

To prove the liminf statement, suppose \(m\le(4-\epsilon)n\) distinguishes \(n\), with \(n\to\infty\). Again \(L_0(d)\ge n\) since the shifted collision costs only \(O(\sqrt n+\log n)\) when needed. If \(e=v_2(d)\le1\), the earlier argument gives \(D\ge4n-6\) with \(D\mid\phi(m_0)\), impossible. If \(e\ge2\), it again follows that \(x=2^e\ge n-O(1)\). Any contribution of the \(2^r\) factor of \(m_0\) to \(v_2(d)=e\) requires \(2^r\ge4x\), ruled out. So an odd prime divisor \(p\mid m_0\) has \(v_2(\operatorname{ord}_p(a))=e\). Write \(p=hx+1\), now with \(h\in\{1,2,3\}\). The value \(h=3\) gives \(p\equiv1\bmod12\) and hence \((\pm3/p)=1\), incompatible with the order having the full 2-part of \(p-1\). With \(h=1\) or 2, \(p=2^E+1\) for \(E=e\) or \(e+1\), and primality requires \(E\) to be a power of two. These are precisely Fermat primes. For sufficiently large such \(p\), \(p\equiv5\bmod12\), so \((\pm3/p)=-1\); the order is then \(p-1=2^E\). In fact \(h=2\) is impossible since \(E>e\). Thus any subsequence of distinctly undersized moduli would require an unbounded sequence of Fermat primes. If those primes are finite, combine this obstruction for each \(\epsilon>0\) with the exactly known ratio 4 on the earlier progression. If they are infinite, take \(n=p-1\) at those Fermat primes. The order is a pure power of two and the prefix has length \(p-1\), so \(1\le s_a(p-1)/(p-1)\le p/(p-1)\to1\).

For the full limit, sufficiency follows from the preceding lower bound and from choosing the least safe prime at least \(4n\); as in base 2, a safe prime \(p=2q+1>|a|+1\) has \(\operatorname{ord}_p(a)\in\{q,2q\}\) and distinguishes at least \((p+1)/4\) terms. For necessity, Fermat finiteness already follows. For any distinctness modulus with \(m\le(4+o(1))n\), the earlier small-\(e\) argument (which used no property of base 2 beyond the oddness of \(m_0\), and in fact itself proves \(m_0=m\) and \(m\) odd from the totient bound) gives a safe prime if \(e\le1\): here \(\phi(m_0)/m_0\to1\) excludes even \(m_0\) immediately. If \(e\ge2\), as before \(x=2^e\ge n-O(1)\). An odd prime source of the full 2-part of the order would have \(p=hx+1\) now with \(h\le4\); \(h=3\) is ruled out as before, while \(h=1,2,4\) require arbitrarily large Fermat primes. Thus the 2-part comes from \(2^r\mid m\). Necessarily \(2^r\ge4x\), so \(m\le(4+o(1))n\) forces \(m=2^r=4x\) for large \(n\), since a further power of two or odd factor is already too large. In particular every near-optimal minimizer is either a safe prime or \(4x\) with \(x\) a power of two, and in the latter case the full limit would give \(x/n\to1\).

If the limit 4 holds, taking \(n=3\cdot2^u\) shows the safe primes must be infinite (no power of two can have ratio tending to 1 with these \(n\)). If consecutive safe prime ratios do not tend to 1, fix \(0<\eta\le1/4\) and take infinitely many gaps \(p_{j+1}\ge (1+\eta)p_j\). For either \(n^-=\lfloor(1+\eta/3)p_j/4\rfloor\) or \(n^+=\lfloor(1+2\eta/3)p_j/4\rfloor\), the full limit forces the minimizing modulus strictly into that gap. Both therefore use \(4x^-,4x^+\) with \(x^\pm\) powers of two. But \(x^+/x^-\to(1+2\eta/3)/(1+\eta/3)\in(1,2)\), impossible. This gives the converse.

**Related primary context.** Sun's motivating 2013 article is [On functions taking only prime values](https://arxiv.org/abs/1202.6589), comparing simple polynomial values modulo a least modulus. Sun's [The least modulus for which consecutive polynomial values are distinct](https://arxiv.org/abs/1304.5988) analyzes discrimination for ordinary triangular numbers, not the present exponential sequences. Exact title/ID plus safe-prime and Fermat-prime bridge searches yielded no matching public answer.
## Concrete and computational checks

The exclusion proof also applies at s=9, even though this is outside the sufficient arithmetic progression. For n=512 the five numbers that need excluding have factorizations 513=3·171, 1025=5·205, 1537=29·53, 2047=23·89, and 2043=3·681, and all explicit bounds in the proof hold. Thus s_a(512)=2048 for every a≡±3 mod 8. This is the first dyadic n at which the equality holds uniformly in these bases: for n=1 use modulus 1; for n=2 use a=3 modulo 3; for n=4 use a=3 modulo 5; for n=8 or 16 use prime 17; for n=32 use 97; for n=64 use 193; and for n=128 or 256 use 257. In the last four prime examples one can choose a primitive root modulo the indicated prime and simultaneously a≡3 mod 8 by CRT. Their prefix lengths from the divisor formula are 16, 33, 65, and 256 respectively.

The exact general formula (including its nonunit shift and negative bases) was replayed against direct modular multiplication for 24,800 base/modulus pairs, abs(a) in 2..32 and 1≤m≤400. The replay also returns the author's first eight s_2(n) values.

```python
from math import gcd,isqrt

def primepowers(n):
    for p in range(2,isqrt(n)+1):
        if p*p>n: break
        q=0
        while n%p==0:
            n//=p; q+=1
        if q: yield p,q
    if n>1: yield n,1

def order(a,m):
    if m==1: return 1
    d=m
    for p,_ in primepowers(m): d=d//p*(p-1)
    for p,_ in list(primepowers(d)):
        while d%p==0 and pow(a,d//p,m)==1: d//=p
    return d

def exact_length(a,m):
    m0=m
    while (g:=gcd(m0,a))>1: m0//=g
    cutoff=0
    for p,alpha in primepowers(m//m0):
        b=a;v=0
        while b%p==0: b//=p; v+=1
        cutoff=max(cutoff,(alpha+v-1)//v)
    K=0
    while K*(K+1)//2 < cutoff: K+=1
    d=order(a,m0)
    t=d//(d&-d)
    ds=set()
    for g in range(1,isqrt(t)+1,2):
        if t%g==0: ds.update([g,t//g])
    def ceil(a,b): return -(-a//b)
    best=m+1
    for g in ds:
        h=2*d//g
        L1=(g+h*ceil(g+2*K+1,h)-1)//2
        L2=(h+g*(2*ceil(h+2*K+1-g,2*g)+1)-1)//2
        best=min(best,L1,L2)
    return best

def direct(a,m):
    x=1%m; y=a%m
    S=set()
    while x not in S:
        S.add(x)
        x,y=x*y%m,y*a%m
    return len(S)

for a in range(-32,33):
    if abs(a)<=1: continue
    for m in range(1,401):
        assert exact_length(a,m)==direct(a,m), (a,m)
print("checked 24,800 base/modulus pairs")
for a in (2,-2,3,-3,4,5,-4,7,19):
    found=[];best=0
    for m in range(1,10001):
        l=exact_length(a,m)
        if l>best:
            found+= [m]*(l-best)
            best=l
    print(a, found[:12], len(found))
assert [next(m for m in range(1,20) if exact_length(2,m)>=n) for n in range(1,9)] == [1,2,4,5,13,17,17,17]
```
