# Exact p-adic root count and valuation formulas for an alternating factorial sum

**Status: complete proof of the boxed root count in MO509609 for every prime, and proof of the separately asked odd-prime Mahler phase.** Count the bundled source once. There are \(p\) distinct roots in \(\mathbb Z_p\), with one per residue mod \(p\) for odd \(p\); for \(p=2\), the roots are zero and one nonzero root \(\alpha\equiv16\pmod{32}\). In particular its earlier prose saying one root for \(p=2\) can only hold if excluding the trivial root; its boxed claim counts every root. The proof also turns the author's approximate 2-adic valuation formula into an exact one.

Primary: [John C, MO509609](https://mathoverflow.net/questions/509609/number-of-p-adic-roots-for-the-mahler-expansion-of-an-alternating-factorial-su), March 28, 2026, revised March 31. At integer \(N\ge0\), let
\[
S(N)=\sum_{k=1}^N w(k),\quad
w(k)=(-1)^{\lfloor k/p\rfloor}U(k),\quad
U(k)=\frac{(pk)!}{p^k k!}.
\]
The boxed conjecture asks whether its displayed Mahler interpolation has exactly \(p\) distinct \(p\)-adic roots. That interpolation's natural domain is \(\mathbb Z_p\), not the full algebraic closure. The existing [Keith Conrad answer](https://mathoverflow.net/a/509611) gives general Weierstrass and Mahler-analyticity advice and a reformulation in \(\Gamma_p\), warns that Mahler coefficients are not ordinary power coefficients, and does not give the root counts or the exact phase. Indexed exact title and ID searches, including major problem trackers, found no prior exact proof. The internal project corpus had no previous proof; its only exact ID match was the newly updated live controller routing this investigation.

## Two elementary block lemmas

First, suppose an integer sequence \(g(n)\), \(n\ge0\), satisfies \(g(n)\equiv1\pmod{p^c}\) with \(c\ge1\), and \(g(n+p^r)\equiv g(n)\pmod{p^{r+c+1}}\) for all \(r\ge0\). For any \(n\),
\[
\prod_{i=0}^{p^r-1} g(n+i)\equiv1\pmod{p^{r+c}}. \tag{1}
\]
At \(r=0\) this is given. For the step, split the next block into \(p\) successive length-\(p^r\) blocks. Each product is the same mod \(p^{r+c+1}\), because each of their individual factors differs only by a multiple of that power. The combined product is therefore a \(p\)-th power of a number congruent to \(1\bmod p^{r+c}\); its binomial expansion proves (1).

Second, suppose \(T(n+1)-T(n)=B(n)\) for integer \(n\ge0\), where \(B(n)\equiv b\pmod p\) for a fixed unit \(b\), and \(B(n+p^r)\equiv B(n)\pmod{p^{r+2}}\) for every \(r\ge0\). Then
\[
T(n+p^r)-T(n)\equiv b p^r\pmod{p^{r+1}}. \tag{2}
\]
The same block induction works additively: in the induction step the \(p\) blocks of length \(p^r\) have equal sums modulo \(p^{r+2}\), hence the new sum is \(p\) times the old one there. For any two unequal nonnegative \(n,n'\), split \(|n'-n|\) into blocks of length \(p^{v_p(n'-n)}\) to deduce \(v_p(T(n')-T(n))=v_p(n'-n)\). Thus \(T\) extends by density to an isometry on \(\mathbb Z_p\). It is onto: given a target and a preimage mod \(p^r\), exactly one of the \(p\) next digits attains the target mod \(p^{r+1}\) by (2). Iterating gives the unique preimage.

## Odd primes

Put \(h(n)=(-1)^n U(n)\), so \(h(0)=1\) and
\[
h(n+1)=g(n)h(n),\qquad
g(X)=-\prod_{a=1}^{p-1}(pX+a).
\]
By Wilson's theorem, \(g\equiv1\bmod p\). By expanding the product, \(g(X)\equiv -(p-1)!\pmod{p^2}\) coefficientwise: all coefficients of \(X^j\), \(j\ge2\), are multiples of \(p^2\), and the coefficient of \(X\) has that divisibility because \(\sum_{a\in\mathbb F_p^\times}a^{-1}=0\) for odd \(p\). Thus \(g(n+p^r)-g(n)\equiv0\bmod p^{r+2}\), and (1) gives \(h(n+p^r)-h(n)\equiv0\bmod p^{r+1}\).

Write \(k=pm+a\), \(0\le a<p\). Since \(p\) is odd, \((-1)^{\lfloor k/p\rfloor+k}=(-1)^a\), hence \(w(k)=(-1)^a h(k)\). For each residue \(a\in\{0,\ldots,p-1\}\), define \(T_a(n)=S(pn+a)\). Its increment \(B_a(n)\) is a block sum of \(p\) weights with one of each residue. Because \(h\equiv1\bmod p\), this block is \(1\bmod p\). Translating \(n\) by \(p^r\) translates every weight's index by \(p^{r+1}\), leaving its sign unchanged and changing its \(h\) by a multiple of \(p^{r+2}\). Thus (2) applies with \(b=1\). Each \(T_a\) gives a unique zero of \(S\) in \(a+p\mathbb Z_p\), exactly \(p\) in all.

If the zero is \(\alpha_a\), the isometry also gives \(v_p(S(x))=v_p(x-\alpha_a)-1\) for \(x\in a+p\mathbb Z_p\). Since \(S(a)\equiv0\) for even \(a\) and \(-1\) for odd \(a\), the initial digits are \(\alpha_a\equiv a\bmod p^2\) if \(a\) is even and \(\alpha_a\equiv a+p\bmod p^2\) if \(a\) is odd.

## Prime 2

Here \(U(k)=1\cdot3\cdots(2k-1)\). Put \(H(n)=w(2n)=(-1)^nU(2n)\), \(H(0)=1\), so
\[
H(n+1)=F(n)H(n),\qquad F(X)=-(4X+1)(4X+3)=1-4-16X(X+1).
\]
Thus (1) with \(p=c=2\) yields \(H(n+2^r)-H(n)\equiv0\bmod2^{r+2}\): \(F\equiv1\bmod4\) and its variation under this shift is divisible by \(2^{r+4}\), better than needed. The two-step increment of the original sum is
\[
S(2n+2)-S(2n)=W(n)H(n),\qquad W(X)=-2(4X+1)(2X+1).
\]
Indeed \(w(2n+1)=(4n+1)H(n)\) and \(w(2n+2)=F(n)H(n)\). For any positive integer \(d\),
\[
S(2(m+d))-S(2m)=H(m)P_d(m),\quad
P_d(X)=\sum_{j=0}^{d-1}W(X+j)\prod_{i=0}^{j-1}F(X+i).
\]
The entire finite coefficient check is the following table. Each entry is a polynomial congruence in \(q\), not just an evaluation at a few integers. It follows by the two-factor updates included after this proof.

    d       a      modulus     P_d(dq+a)
    1       0      4                 2
    2       0      16                8
    4       0      64               32
    8       0      256               0
    16      0      1024            256
    16      8      1024            768

Every term \(w(k)\) is odd, so \(S(x)\) is odd when \(x\) is odd. The first three rows, summed from \(S(0)=0\), say \(S(2q)/2\equiv S(4q)/8\equiv S(8q)/32\equiv q\bmod2\). Hence when \(v_2(x)=1,2,3\), the valuation of \(S(x)\) is \(1,3,5\), respectively. The fourth row shows \(256\mid S(16q)\) always.

The only remaining input classes are \(x=32n+16a\), \(a=0,1\). Define \(T_a(n)=S(32n+16a)/256\). Its increment is
\[
B_a(n)=H(16n+8a)\,P_{16}(16n+8a)/256.
\]
The last two rows show that the polynomial part is integral and is a constant odd number modulo 4 coefficientwise. Thus its variation under \(n\mapsto n+2^r\) is divisible by \(2^{r+2}\). The corresponding variation of \(H\) is divisible by \(2^{r+6}\) by (1), because its index changes by \(2^{r+4}\). The hypothesis of (2) is proved, so each normalized function is a bijective isometry of \(\mathbb Z_2\). Their unique zero inputs correspond to \(0\) and a nonzero \(\alpha\equiv16\bmod32\). These are all the 2-adic roots. The extension to each other residue class also exists, as justified next.

For every \(x\in\mathbb Z_2\), allowing infinity at the roots, the exact valuation formula is
\[
v_2(S(x))=v_2(x)+v_2(x-\alpha)-\min(1,v_2(x)).
\]
For \(v_2(x)<4\) this follows from the four residue valuations above and \(v_2(\alpha)=4\). If \(x\equiv0\bmod32\), the isometry gives \(v_2(S(x))=8+v_2(x/32)=3+v_2(x)\), and \(v_2(x-\alpha)=4\). The other class \(x\equiv16\bmod32\) is the same with \(\alpha\) replacing zero in the isometry.

## Interpolation and the asked phase

In all cases \(S\) has a unique continuous extension from the nonnegative integers. For odd \(p\) this follows already from the isometries on the finitely many residue balls. For \(p=2\), \(H\) is uniformly continuous by (1); the even subsequence increments \(W(n)H(n)\) are uniformly continuous, which also implies their indefinite sum is uniformly continuous. To see the last implication directly, for any fixed \(s\) the increments are periodic modulo \(2^s\) with some period \(2^t\). A block of length \(2^{s+t}\) consists of \(2^s\) identical blocks modulo \(2^s\), so its sum is \(0\bmod2^s\). This proves the required uniform continuity of \(S(2n)\) and of \(S(2n+1)=S(2n)+(4n+1)H(n)\). All finite congruences and valuations on residue classes above then carry to \(\mathbb Z_2\) by continuity. By [Mahler's continuous interpolation theorem](https://doi.org/10.1515/crll.1958.199.23), the series with coefficients \(\Delta^m S(0)\) is this unique extension; the identity \(\Delta S(n)=w(n+1)\) identifies them with the exact coefficient formula in the displayed boxed series. The later phase setup in the MO text drops one minus sign relative to the boxed formula; that changes all coefficients' signs but none of their valuations or roots.

For odd \(p\), \(\Delta^m S(0)=\Delta^{m-1}w(1)\) for \(m\ge1\). Modulo \(p\), \(w(k)\) is the periodic sequence \(k\mapsto(-1)^{k\bmod p}\). If \(E\) denotes shift, \((E-1)^p=E^p-1\) in characteristic \(p\), so each coefficient is \(0\bmod p\) for \(m>p\). For \(m<p\), there is no wrap in the difference formula, and \(\Delta^{m-1}w(1)\equiv(-1)^m2^{m-1}\not\equiv0\bmod p\). At \(m=p\) only the final term wraps, changing its value from \(-1\) to \(+1\), so the previous expression is corrected by \(+2\) and the result is \(-2^{p-1}+2\equiv1\bmod p\). This proves exactly the proposed flat/jump phase. It also shows that the later comment's (different) conjectural lower bound \(\lfloor(m-1)/(p-1)\rfloor\) cannot hold at \(m=p\), since that coefficient is a unit. None of these statements presumes the invalid use of the Mahler-basis last minimum for ordinary Weierstrass preparation.

## No hidden roots outside the natural domain

The displayed Mahler series in fact diverges at every \(x\) with \(v_p(x)<0\). If it converged at such a point, its terms would have valuations tending to infinity. Since \(v_p(x-i)=v_p(x)\) for every ordinary integer \(i\), this would imply
\[
v_p(a_m/m!)+m v_p(x)\longrightarrow+\infty,
\]
and in particular \(a_m/m!\longrightarrow0\). The Mahler series, now written using \((a_m/m!)\prod_{i=0}^{m-1}(X-i)\), would then converge in the Gauss norm to a single restricted power series on the whole closed unit disk (the product polynomials have integral coefficients). Thus \(w(X)=S(X)-S(X-1)\) would be a restricted power series there too.

For odd \(p\), the identities on integers proved above give \(w(k+1)=-g(k)w(k)\) when \(k\not\equiv p-1\bmod p\), but \(w(k+1)=g(k)w(k)\) when \(k\equiv p-1\bmod p\). The restricted power series \(w(X+1)+g(X)w(X)\) would vanish at all integers \(k\) in an entire nonwrap residue class, which have an accumulation point inside the disk. It must be identically zero by the analytic identity principle, contrary to any positive integer in the wrap class because \(g(k)w(k)\ne0\). For \(p=2\), use \(w(k+1)=(-1)^k(2k+1)w(k)\) instead: \(w(X+1)-(2X+1)w(X)\) vanishes at even positive integers, but not at odd ones. This contradiction proves divergence at every point outside \(\mathbb Z_p\) in \(\mathbb Q_p\) (indeed outside the unit disk in any complete valued extension). It also explains why a global ordinary Weierstrass preparation argument was inapplicable.

## Exact finite verification source

The following standalone Python code uses only coefficients modulo the modulus stated in each row, and certifies the 2-adic block table. List entries are in increasing monomial degree.

```python
def residue(d, a, modulus):
    def plus(f, g):
        h=[0]*max(len(f),len(g))
        for j,c in enumerate(f): h[j]=(h[j]+c)%modulus
        for j,c in enumerate(g): h[j]=(h[j]+c)%modulus
        return h
    def times(f,g):
        h=[0]*(len(f)+len(g)-1)
        for i,c in enumerate(f):
            for j,e in enumerate(g): h[i+j]=(h[i+j]+c*e)%modulus
        return h
    total,h=[0],[1]
    for j in range(d):
        F=times([-(4*(a+j)+1),-4*d],[4*(a+j)+3,4*d])
        W=times([-2*(4*(a+j)+1),-8*d],[2*(a+j)+1,2*d])
        total=plus(total,times(h,W))
        h=times(h,F)
    while len(total)>1 and total[-1]==0: total.pop()
    return total
for d,a,modulus,expected in [
    (1,0,4,2),(2,0,16,8),(4,0,64,32),(8,0,256,0),
    (16,0,1024,256),(16,8,1024,768),
]:
    assert residue(d,a,modulus)==[expected]
    print(d,a,modulus,expected)
```
