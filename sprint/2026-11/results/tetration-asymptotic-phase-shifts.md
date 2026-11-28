# Ripà's asymptotic tetration phase-shift classification (full)

Primary: [MathOverflow 481090](https://mathoverflow.net/questions/481090/a-new-conjecture-at-oeis-sequence-a376842), posted October 22, 2024. The author listed 23 possible sequences there and additionally claimed every listed value occurs. The latest [Ripà, Graham's number stable digits, arXiv:2411.00015v2, Appendix](https://arxiv.org/html/2411.00015v2), September 12, 2025, explicitly conjectures the corrected 21 values, dropping 1397 and 1793, and additionally the 14-value bound for even bases. [OEIS A376842](https://oeis.org/A376842) still labels the 21-value bound a conjecture, while [A378419](https://oeis.org/A378419) reports the values' occurrence. Both latest clauses are proved below, including exact attainability. This answers the original 23-value *inclusion* affirmatively, but refutes its obsolete assertion that all 23 occur. One source bundle.

**Theorem.** For a base n≥2 with 10∤n, the complete range of decimal APS is
```
2  4  5  6  8  9  19  28  46  64  82
2486  2684  3971  4268  4862  6248  6842  7931  8426  8624
```
For even n its complete range is
```
2  4  6  8  28  46  64  82  2486  4268  4862  6248  6842  8426
```

## 1. Exact conventions and lifting

Let T₀=1, Tᵢ₊₁=n^{Tᵢ}, and Δⱼ=Tⱼ−Tⱼ₊₁ for j≥0. Let dⱼ=min(v₂(Δⱼ),v₅(Δⱼ)) for j≥1. Crucially, **V₁=d₁**, and Vⱼ=dⱼ−dⱼ₋₁ for j≥2: T₀ is only an algebraic convenience; its decimal valuation is not subtracted from the first speed. This follows directly from equation (1), which sums the speeds starting at height 1, in [Ripà–Onnis](https://nntdm.net/papers/nntdm-28/NNTDM-28-3-441-457.pdf). The first stable height B is the least j≥1 such that Vⱼ and all subsequent speeds are equal. The phase at height j is the nonzero digit Sⱼ=(Δⱼ/10^{dⱼ}) mod 10. It equals the difference of the first different decimal digits since the lower digits cancel; the sign is Tⱼ−Tⱼ₊₁ as in Ripà's Definition 3.2. The APS is the four Sⱼ starting at B, shortened to the minimum period 1, 2, or 4.

Because Δⱼ₊₁=n^{Tⱼ}(1−n^{−Δⱼ}), at a prime p dividing n its valuation is exactly v_p(n)Tⱼ. For a 5-unit n put h=ord₅(n)∈{1,2,4}, β=v₅(n^h−1), R=(n^h−1)/5^β mod 5, and Uⱼ=Δⱼ/5^{v₅(Δⱼ)} mod 5. If h∤Δⱼ, the next valuation is zero. If h|Δⱼ, LTE and its leading-unit version yield
```
v₅(Δⱼ₊₁)=v₅(Δⱼ)+β,
Uⱼ₊₁ = n^{Tⱼ} (R/h) Uⱼ  (mod 5).
```
Here and below division in a leading-unit formula is in F₅. In detail, if x=1+p^r c with v_p(c)=0, p odd and r≥1, or p=2 and r≥2, for any integer e>0 the normalized leading term of x^e−1 is c(e/p^{v_p(e)}) mod p. Indeed v_p(binomial(e,k))≥v_p(e)−v_p(k), and r(k−1)−v_p(k)≥1 for all k≥2 in these cases. Apply this to x=n^h, e=−Δⱼ/h; the two minus signs in the expression for Δⱼ₊₁ cancel.

For odd n put s=v₂(n−1), α=v₂(n²−1)−1=max(v₂(n−1),v₂(n+1))≥2. The even-exponent 2-adic LTE gives v₂(Δⱼ)=s+αj for j≥0. It applies from Δ₀=1−n even; all further Δ are even as well.

## 2. Odd n coprime to 5

For j≥1, v₅(Δⱼ)=β(j+δ), with δ=1 if h=1, δ=0 if h=2 or if h=4 and n≡1 mod 4, and δ=−1 if h=4 and n≡3 mod 4. To check initial activation, Δ₀=1−n is divisible by h except in the last case, while consecutive positive-height odd towers have the same residue n modulo 4, so Δⱼ≡0 mod 4 for all j≥1. If h=1 then v₅ Δ₀=β, and otherwise it is zero. This proves the table via LTE.

**No transient tie or switch after B.** The two valuations are affine for all j≥1. If slopes differ, let P be the line with smaller slope γ, so eventually the minimum is P. If Qⱼ<Pⱼ for some j≥1, let k>j be the first later index with Pₖ≤Qₖ. Necessarily Vₖ=Pₖ−Qₖ₋₁>γ. Thus j<B. If Qⱼ=Pⱼ at j≥2, the strictly larger slope of Q yields Qⱼ₋₁<Pⱼ₋₁, so also Vⱼ>γ and j<B. A tie at j=1 gives V₁=s+α>γ and is likewise before B. If slopes are equal and intercepts unequal the same line always strictly controls. We have shown that at and after B the same side strictly controls, except when the two lines are identical.

Strict control by the 2-valuation gives the digit 5 always. For strict control by the 5-valuation, each digit is the even lift of a nonzero residue mod 5. Its residue changes by the fixed multiplier n^{Tⱼ}(R/h)2^{−β} mod 5 by the leading-unit recurrence; this is independent of j≥1 because h|4 and Tⱼ≡n mod 4. A fixed multiplier in F₅^× gives exactly the following pool of possible cycles: the four even digits 2,4,6,8; the four oriented two-cycles 28,82,46,64 (multiplier −1); and the eight four-cycles 2486,2684,4268,4862,6248,6842,8426,8624 (multiplier 2 or 3). This phase recurrence applies for every j≥B.

Identical lines require α=β and s=βδ, hence δ=1 and s=α=β. Since α≥2, this is exactly n=1+10^a D with a≥2 and gcd(D,10)=1. The valuations both equal a(j+1), so V₁=2a and B=2. Starting at Δ₀=−10^a D, apply the leading-unit formula at 2 and 5 with x=n to see that the normalized signed decimal digit at consecutive j multiplies by D mod 10: n^{Tⱼ}≡1 mod 10 and the normalized first-order term is (n−1)Δⱼ. Thus the first stable digit is −D³ mod 10, followed by repeated multiplication by D. For D≡1,3,7,9 mod 10 the shortened cycles are respectively 9,3971,7931,19. This excludes 1397 and 1793 definitively.

## 3. Odd multiples of 5

Write w=v₅(n)≥1. Then v₅(Δⱼ)=w Tⱼ₋₁, while v₂(Δⱼ)=s+αj. For n≥15 the 5-valuation is strictly larger at j=2 because w n≥n>3 log₂(n+1)≥s+2α. For later j the former at least doubles (n^m≥2m for integer n≥2,m≥1); the latter increases by α and at most doubles. If B=1, we would need d₁=V₁=α but then V₂=(s+2α)−α=s+α>α, contradiction. So the 2-side strictly controls from B onwards and APS=5. For n=5 the first dⱼ are 1,5,8,10, and the 2-side is strictly smaller from j=3 onward by the same doubling argument. The speeds are 1,4,3,2,2,…, so B=4 and APS=5 here too.

## 4. Even n (necessarily 5∤n)

Here v₂(Δⱼ)=w Tⱼ₋₁, w=v₂(n), for j≥1. The 5-valuation for j≥1 is β(j+1) if h=1, β max(j−1,0) if h=2 or if h=4 and 4|n, and β max(j−2,0) if h=4 and n≡2 mod 4. For h=1, Δ₀ already has 5-valuation β. For h=2, Δ₀ is odd while Δ₁ is even. For h=4, Δ₀ is odd, Δ₁≡n mod 4 (since T₂=n^n≡0 mod 4), and all Δⱼ for j≥2 are divisible by 4. Thus the table follows from activation and LTE.

The 5-valuation is *strictly smaller* for every j≥2. For h=1, n≥6 and 3β≤3 log₅(n−1)<n at j=2; the inequality holds at n=6 and the right minus left strictly increases. For h=2, β≤log₅(n+1)<n. For h=4 with 4|n, β=v₅(n²+1)≤log₅(n²+1)<n. The last inequality holds for all n≥2, by 5^n>n²+1 (base n=2 and induction, since 5(n²+1)>(n+1)²+1). For h=4 and n≡2 mod 4 the 5-valuation is zero at j=2 and is β<T₂ at j=3. Beyond the first positive 5-valuation comparison, the 2-valuation at least doubles while the smaller linear 5-valuation increases by β and at most doubles. This proves the strict comparison.

For h=1, d₁=min(w,2β), d₂=3β and from j=2 the slope is β. Hence B=2 if w≥2β, and B=3 otherwise; B=1 is impossible since d₁ would have to be β and equal 2β to make V₂=β. For h=2, or h=4 and 4|n, d₁=0,d₂=β and later speed β, so B=2. For h=4 and n≡2 mod 4, d₁=d₂=0,d₃=β, so B=3.

All phases beginning at B are even lifts of their residues mod 5. Since positive-height towers Tⱼ are divisible by h for j≥2, the fixed multiplier is now W=(R/h)2^{−β}. The initial residue modulo 5 is:
```
case                                 S_B mod 5
h=1, B=2                            −W³
h=1, B=3                            −W⁴
h=2                                 −2W
h=4, 4|n                            (n−1)W
h=4, n≡2 mod 4                      −2W
```
For h=1 iterate the leading-unit relation from Δ₀, whose normalized residue is −R, and divide by 2^{β(j+1)}. For h=2 and h=4 with 4|n, T₂≡1 (mod 5) and Δ₁≡n−1. The leading-unit step from j=1 gives S₂=(n−1)W, which is −2W for h=2. In the last case T₂≡−1, T₃≡1 (mod 5), so Δ₂≡−2 and the same step gives −2W. For W=1,4, these produce only the single even digits and the four two-cycles already listed. For W=2 the possible starting, even lifted digits from the table are 2,4,6 (cycles 2486,4862,6248); for W=3 they are 4,6,8 (cycles 4268,6842,8426). This is exactly the even-only upper list.

## 5. Attainability and reproducibility

The following pairs (phase: base at first stable height) are witnesses:
```
all: 2:9@1  4:11@2  5:5@4  6:52@2  8:2@3  9:101@2
     19:901@2  28:18@3  46:3@2  64:16@2  82:39@1
     2486:21@2  2684:7@2  3971:301@2  4268:6@3  4862:19@1
     6248:4@2  6842:8@2  7931:701@2  8426:31@2  8624:77@1

even: 2:48@2  4:36@2  6:52@2  8:2@3  28:18@3
      46:12@2  64:16@2  82:88@2  2486:72@2  4268:6@3
      4862:28@2  6248:4@2  6842:8@2  8426:32@2
```
These may be verified by the valuation formulas and modular powering. For all bases here ≤901, the two odd-unit linear valuations have intercept difference at most 17: s≤9 and β≤8 (for h=4 use n²+1), so by j=20 the line of smaller slope is permanently smaller if slopes differ. Equal slopes need no finite cutoff. Even bases and multiples of 5 have exact stabilization at height at most 4 by the previous analysis. Thus the following compact independent replay verifies all witnesses, including least stable height, without unbounded tower construction:
```python
def v(x,p):
    e=0
    while x%p==0:
        x//=p
        e+=1
    return e
def check(n):
    M=10**300
    T=[1]
    cap=1
    for _ in range(25):
        T.append(pow(n,cap if cap<300 else T[-1]+M,M))
        cap=min(300,n**cap) if cap<300 else 300
    if n%5==0:
        alpha=v(n*n-1,2)-1
    else:
        h=next(h for h in (1,2,4) if pow(n,h,5)==1)
        alpha=v(n**h-1,5)
        if n%2: alpha=min(alpha,v(n*n-1,2)-1)
    prev=0
    last=0
    S=[]
    for j in range(1,25):
        D=(T[j]-T[j+1])%M
        assert D
        d=v(D,10)
        if d-prev!=alpha: last=j
        prev=d
        S.append(D//(10**d)%10)
    a,b,c,d=S[last:last+4]
    return (a if a==b==c==d else 10*a+b if a==c and b==d else 1000*a+100*b+10*c+d),last+1
full={2:(9,1),4:(11,2),5:(5,4),6:(52,2),8:(2,3),9:(101,2),19:(901,2),28:(18,3),46:(3,2),64:(16,2),82:(39,1),2486:(21,2),2684:(7,2),3971:(301,2),4268:(6,3),4862:(19,1),6248:(4,2),6842:(8,2),7931:(701,2),8426:(31,2),8624:(77,1)}
even={2:(48,2),4:(36,2),6:(52,2),8:(2,3),28:(18,3),46:(12,2),64:(16,2),82:(88,2),2486:(72,2),4268:(6,3),4862:(28,2),6248:(4,2),6842:(8,2),8426:(32,2)}
for table in (full,even):
    for value,(n,B) in table.items():
        assert check(n)==(value,B)
```
Why the modular shortcut is exact: if the previous exponent is below 300, cap stores it exactly; otherwise both the real exponent and T[-1]+M are at least 300, forcing zero in each nonunit prime-power component. For each unit component, Euler's period for 2^300 or 5^300 divides 10^300, so the chosen exponents give the same modular power. Every needed difference is nonzero mod 10^300 as explicitly checked. The displayed Python is diagnostic confirmation; the preceding proofs of containment are analytic, not extrapolations.

## Priority

Targeted exact MO IDs, theorem title, 21-value set and named public tracker searches (Left to Solve, TruReTuring, MathDB, Diderot, hexagonmath) produced no exact affirmative proof or disproof. The current 2025 primary paper explicitly still marks both clauses conjectural. Earlier work by Ripà–Onnis already supplies valuation/speed facts, and the author's OEIS records numeric occurrence witnesses and a larger candidate pool; this result is the sharp exclusion proof using leading units at the correctly indexed first stable height.
