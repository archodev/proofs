# Exact closed-richness constant of the Fibonacci word

**Primary source:** [original statement](https://arxiv.org/html/2605.19535#S5).

**Scope:** Conj. 5.3: infimum of the closed-factor count divided by length squared attained in the limit by explicit motifs, with the claimed exact golden-ratio constant. Exact finite reduction and certificate cover all lengths.

**Replay:** [006-proof.py](../replay/006-proof.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: complete**, pending ordinary independent review. Exact finite certificate, not a test of a bounded set of factor lengths. Proof also covers the convention excluding the empty word. The arithmetic verifier is appended below and uses only the Python standard library.

**Statement.** Maity and Puzynina, [Bounds on the closed-rich constant of infinite words, Conjecture 5.3](https://arxiv.org/html/2605.19535#S5), conjecture that for the fixed point `f=abaababa...` of `a→ab, b→a`,
\[
C_f = inf_{w\text{ nonempty factor of } f}\frac{\mathtt{Cl}(w)}{|w|^2}
    = \frac{5\phi+3}{\phi^2(\phi^3+2)^2}
    = \frac{\phi^{-3}}{(1+2\phi^{-3})^2}
    \approx 0.10892842882230536 .
\]
Here \(\phi=(1+\sqrt 5)/2\); \(\mathtt{Cl}(w)\) counts distinct nonempty words contained in \(w\) that are letters or have a proper nonempty border occurring just as prefix and suffix. Their definition in prose is slightly ambiguous as to the empty word, but their predicate `insideclosedfactor` explicitly excludes it. Including it cannot alter the conclusion, because the upper witnesses tend to infinite length. The existing upper bound is Theorem 4.19 of their paper. Nothing herein assumes the characterization of differences conjectured in Conjecture 5.2.

## 1. Closed factors as rectangle unions

Use the paper's indexing \(F_{-1}=F_0=1,F_1=2,F_2=3\) and \(F_{k+1}=F_k+F_{k-1}\). Index the Fibonacci bispecial factors by \(B_1=\epsilon,B_2=a,\ldots\). Use [Parshina and Zamboni, Open and closed factors of Arnoux–Rauzy words, §2 and Lemmas 2.3–2.6](https://arxiv.org/pdf/1810.05472), using that Fibonacci is Sturmian. The facts used from there are: successive bispecials are complete first returns to one another; the two complete first returns to a bispecial are distinguished by the next letter after its initial copy; the shortest bispecial containing the frontier (longest border) of a closed word has the form \(X S X^R\), with \(S\) newly appearing and uni-occurrent inside it; and the closed words of each of its two return types correspond bijectively to the factors of this bispecial containing that core \(S\). In their notation, the length of \(X\) is the minimum return gap minus one; see their equation (2) and the proof of Lemma 2.4.

For clarity, the induced gap pattern is derived here, not taken as an assumption. The occurrences of \(B_2=a\) are exactly the starts of the images of letters under the substitution. Consecutive occurrences have gap 1 or 2. Their gap sequence, with long called L and short called S, is the Fibonacci fixed point of `L→LS, S→L`. By induction suppose this for \(B_k\), with gap lengths \(p_k<q_k\). There is no SS in the gap word. Thus the short complete return cannot be right special: the next gap must be long, and its complete return prescribes the next letter after the overlapping final copy of \(B_k\). (The next letter is indeed beyond the current return, since the current return ends with its last copy of \(B_k\).) The next bispecial, known to be a complete first return to \(B_k\), is therefore the long one. Hence its starts are exactly the L positions. Each L is the start of a substitution block, so gaps between new starts are \(q_k\) or \(p_k+q_k\), and the new gap-type sequence is the same fixed point. This proves \(p_k=F_{k-2}, q_k=F_{k-1}, |B_k|=p_k+q_k-2=F_k-2\), starting at \(k=2\). All arguments may take occurrences sufficiently late in the uniformly recurrent Fibonacci word so that any finite amounts of left context exist.

Fix one of the two returns \(R\) to \(B_k\). The above frontier classification says the closed words of its class are exactly the words trimmed by \(0\le \ell,r<p_k\) from the left and right ends of \(R\): independently trimming any such amount from \(B_k\) leaves its core \(S\). Distinct trims and different classes give distinct words by the cited bijection and partition. We also need the occurrence-level strengthening: **every occurrence of a trimmed word extends to a copy of \(R\)** at the prescribed offset. Indeed the trimmed frontier \(v\) appears uniquely in \(B_k\). Any partial right extension of \(v\) inside \(B_k\) that ends strictly before the end of \(B_k\) is not its suffix, by that uniqueness. The only right-special word of its length is the corresponding suffix of \(B_k\) (being a suffix of a right-special word). Thus its next letter is forced until the end of \(B_k\); left extensions are symmetric. Apply forced left extension to the prefix occurrence of the frontier of the trimmed return and forced right extension to its suffix occurrence. This extends the trimmed word to its canonical return.

Write \(a=p_k\) and \(b=|R|+2\), so \(b=2p_k+q_k\) for the short return and \(b=p_k+2q_k\) for the long return. For a word whose occurrence has coordinates \([x,y-2)\), the return of this type starting at \(t\) makes available exactly the integer pairs with \(0\le\ell,r<a\), \(\ell\ge x-t\), \(r\ge t+b-y\). This count is equal to the area of the corresponding union of rectangles (with trim pairs represented as unit squares)
\[
\bigcup_t [\max(0,x-t),a]\times[\max(0,t+b-y),a],
\]
where intervals with lower endpoint above their upper endpoint are empty. Let
\[
U_t=(a-\max(0,x-t))_+,\qquad V_t=(a-\max(0,t+b-y))_+.
\]
For increasing \(t\), \(U_t\) is nondecreasing and \(V_t\) nonincreasing. Starting with \(U_{\rm previous}=0\), area is exactly \(\sum_t (U_t-U_{\rm previous})V_t\), as can be seen from the disjoint successive horizontal strips. The same formula defines a continuous, homogeneous degree-2 area for real parameters.

## 2. Four active scales, only 49 local patterns

Fix \(F_j\le n=|w|<F_{j+1}\), \(j\ge4\), with \(p=F_{j-4}, q=F_{j-3}\). Thus \(F_j=2p+3q\), \(F_{j+1}=3p+5q\). For \(k\ge j+2\), the shortest closed factors in the two classes are of lengths \(q_k\) and \(2q_k-p_k\), respectively, so they cannot occur. For \(k\le j-3\), both returns are guaranteed inside each window: the gap word contains no SS or LLL, so gaps between successive short-return starts are at most \(p_k+2q_k\), and between long-return starts at most \(p_k+q_k\). Having a window of length \(|R|+G-1\) suffices when start gaps are bounded by \(G\). For both types this is at most \(3F_k-3\), less than \(F_j\) when \(k\le j-3\). Thus these levels contribute \(2p_k^2\) each. Both letters are present as well (no SS or LLL in the Fibonacci word). The baseline, by the elementary Fibonacci sum of squares identity, is
\[
2+2\sum_{k=2}^{j-3}p_k^2=2p(q-p).
\]
For \(j=4\) the sum is empty and \((p,q)=(1,2)\), so the same equality holds. The only remaining contribution is from the eight return classes of \(k=j-2,j-1,j,j+1\), found by starting with gaps \((p,q)\) and applying the induced long-start construction three times.

Use the last base-level start at or before the left endpoint as \(t=0\), so \(0\le x<g\) where \(g\in\{p,q\}\) is the next gap. Take a motif of 48 gap letters, 10 before and 38 after this anchor. These motifs are precisely the 49 length-48 factors of the Fibonacci fixed point; the verifier generates a substitution prefix and finds 49 distinct motifs, which must exhaust them by Sturmian factor complexity. For integer windows the target region is
\[
0\le x\le g,\qquad 2p+3q+2\le y-x\le 3p+5q+1
\]
(the closed interval in \(x\) merely enlarges it). The normalized real reference region used below is \(p=1,q=\phi\) and \(2+3\phi\le y-x\le4+5\phi\).

Here is a margin justification that 48 letters suffice for both regions, after rescaling the reference by any \(p\ge1\). In all cases \(p\le q\le2p\) and \(y\le16p\). A contributing return anchor must satisfy \(x-a<t<y-b+a\), hence \(-5p\le t\le16p\) since the largest smaller return gap among the four levels is \(p+2q\le5p\). The motif starts at or before \(-10p\) and ends at or after \(38p\). For recognizing the four levels' outgoing gaps, recursively retaining a position as a next-level start uses one outgoing gap at the current level; hence sum of the four upper gap bounds suffices as context. These four bounds sum to \(q+(p+q)+(p+2q)+(2p+3q)=4p+7q\le18p\). This leaves enough right context, and no mark depends on earlier positions. Therefore the algorithm obtaining gaps in progressively retained lists determines all contributing anchors and their types. This same argument applies to the real reference motifs: classification depends only on which letters equal the short/long gaps, not on the ratio.

## 3. Exact finite certificate, in the real reference and all exceptional scales

For a fixed motif and \(p,q\), write \(Z(x,y)\) for the baseline plus the eight rectangle-union areas. Break at all vertical \(x=t,t+a\) and horizontal \(y=t+b-a,t+b\) lines, discarding boundaries outside the box. Each rectangular cell has a polynomial \(Z=Axy+Bx+Dy+E\), obtained by evaluating which linear branch of each \(U_t,V_t\) applies, multiplying and summing as above. The formula agrees with the continuous area on its closure. Intersect each rectangle with the desired strip \(\text{lo}\le y-x\le\text{hi}\). The target deficit is
\[
Z - c(y-x-h)^2,\qquad c=\phi^{-3}/(1+2\phi^{-3})^2,
\]
with \(h=0\) in the reference and \(h=2\) for integer scales. This is concave in \(x\) for fixed \(y\) and concave in \(y\) for fixed \(x\). Therefore some minimum is on the boundary, and any axis-aligned segment need only be checked at its endpoints. On either diagonal \(y=x+N\) the deficit is a quadratic in \(x\) with coefficient \(A\); test endpoints and its stationary point \(-(AN+B+D)/(2A)\) if \(A>0\) and this point lies in the segment. These checks also cover degenerate pinched cells. The exact verifier does precisely these tests with integer/rational arithmetic in \(\mathbb Q(\phi)\) (where \(\phi^2=\phi+1\)). It returns:

```
Reference (checks, equality): (2706, 20)
Finite scales, checks, first p beyond threshold: 24 55384 121393
Lengths 1 to 7 verified.
```

The reference inequality is homogeneous, so it holds with arbitrary positive scale \(p\), \(q_0=\phi p\), and strip \([2p+3q_0,4p+5q_0]\). The finite-scale verification covers all consecutive Fibonacci pairs \((p,q)\) with \(1\le p<100000\), and uses the shifted deficit to prove strict inequality against \(cn^2\). For \(n<8\) the exact verification simply computes all Fibonacci factors (again checked by Sturmian complexity) and counts their distinct closed factors directly.

## 4. Transfer from the normalized reference to all remaining Fibonacci scales

Let \(p\ge100000\), \(d=|q-q_0|\). By Binet's identity \(q-\phi p=(-1/\phi)^{j-2}\), so \(pd<1\). Use exactly the same motif and \(x,y\) as the original integer window, changing only \(q\) to \(q_0\). The reference strip contains this point: \(y-x\) is between \(2p+3q+2\) and \(3p+5q+1\), and \(3d<2\), \(1+5d<p\). If the next gap is \(p\), the \(x\) bounds are unchanged. If it is long, integrality gives \(x\le q-1<q_0\). Hence the reference lower bound gives \(Z_0(x,y)\ge c(n+2)^2\).

For the perturbation, each base or higher-level anchor has coordinate an integer combination of \(p,q\) with absolute coefficient on \(q\) at most 38, because it is always a position of the original 48-letter motif. In a return rectangle the upper endpoints \(a\) change by at most \(2d\) (the largest \(a\) is \(p+2q\)); the lower endpoints change by at most \(38d\) and \(46d\) since the coefficient of \(q\) in \(b\) is at most 8. All side lengths are at most \(5p\). The one-dimensional symmetric difference of two intervals is bounded by the sum of endpoint changes, also when an inverted interval denotes empty. The rectangle symmetric difference is therefore at most \(5p(38+2+46+2)d=440pd\). For rigor in the product bound, use \(|1_{I_1}1_{J_1}-1_{I_2}1_{J_2}|\le |1_{I_1}-1_{I_2}|1_{J_1}+1_{I_2}|1_{J_1}-1_{J_2}|\). Differences of unions are bounded by the sum of differences of the constituent rectangles. Across the eight classes there are at most \(4\cdot48=192\) records, and the baseline changes by at most \(2pd\). Thus \(|Z-Z_0|\le84482pd<84482\).

Since \(c>1/10\), \(n\ge2p+3q\) and \(q\ge3p/2\), we have
\[
c((n+2)^2-n^2)>0.4(n+1)>2.6p\ge260000.
\]
Consequently \(\mathtt{Cl}(w)=Z(x,y)>cn^2\) at every remaining scale. The infimum can nevertheless equal \(c\).

## 5. Upper bound and an independent witness from the same verifier

The upper bound \(C_f\le c\) is the already established upper half of Maity–Puzynina Theorem 4.19. Alternatively the structure above independently reproduces it with the fixed motif
```
LLSLSLLSLSLLSLLSLSLLSLLSLSLLSLSLLSLLSLSLLSLLSLSL
```
and coordinates \(x=0,y=2p+5q\). Its integer window length \(2p+5q-2\) lies in \([F_j,F_{j+1})\); the motif occurs in the base gap sequence, which is Fibonacci at every level. At the normalized parameters \((1,\phi)\), \((x,y)=(0,2+5\phi)\), the corresponding exact area polynomial in one incident cell is \(-\phi x+\phi y-2-2\phi\), and its value there is \(\phi(2+3\phi)\), exactly \(c(2+5\phi)^2\). This can be checked directly by the rectangle formula or by the optional check in the verifier. Homogeneity and continuity along \(q/p\to\phi\) imply that this sequence of ratios tends to \(c\). This finishes the proof of Conjecture 5.3 without relying on Conjecture 5.2.

## Reproducible certificate

Run the following with `python3 replay/006-proof.py`, without disabling assertions.

```python
#!/usr/bin/env python3
"""Exact finite certificate for the Fibonacci closed-rich constant.
Only Python standard library; run with python3 replay/006-proof.py.
"""
from fractions import Fraction as R
from functools import total_ordering

@total_ordering
class Q:
    """a+b*phi. Comparisons via a sign test in Q(sqrt(5))."""
    __slots__=('a','b')
    def __init__(self,a=0,b=0):
        self.a,self.b=R(a),R(b)
    @staticmethod
    def cast(x):
        return x if isinstance(x,Q) else Q(x)
    def __hash__(self):
        return hash(self.a) if not self.b else hash((self.a,self.b))
    def __eq__(self,t):
        t=Q.cast(t)
        return self.a==t.a and self.b==t.b
    def __lt__(self,t):
        t=Q.cast(t)
        x=2*(self.a-t.a)+(self.b-t.b)
        y=self.b-t.b
        if not y: return x<0
        if y>0: return x<0 and x*x>5*y*y
        return x<=0 or x*x<5*y*y
    def __add__(self,t):
        t=Q.cast(t)
        return Q(self.a+t.a,self.b+t.b)
    __radd__=__add__
    def __neg__(self):
        return Q(-self.a,-self.b)
    def __sub__(self,t):
        return self+-Q.cast(t)
    def __rsub__(self,t):
        return -self+t
    def __mul__(self,t):
        t=Q.cast(t)
        a,b,c,d=self.a,self.b,t.a,t.b
        return Q(a*c+b*d,a*d+b*c+b*d)
    __rmul__=__mul__
    def __truediv__(self,t):
        t=Q.cast(t)
        a,b=t.a,t.b
        norm=a*a+a*b-b*b
        return self*Q((a+b)/norm,-b/norm)
    def __rtruediv__(self,t):
        return Q.cast(t)/self
    def __repr__(self):
        return f'Q({self.a}, {self.b})'

PHI=Q(0,1)
D=2*PHI-3   # phi^(-3)
C=D/(1+2*D)/(1+2*D)
assert 10*C>1

def motifs():
    m=48
    w='L'
    while len(w)<8*m:
        w=''.join('LS' if c=='L' else 'L' for c in w)
    out=sorted({w[i:i+m] for i in range(len(w)-m+1)})
    assert len(out)==m+1
    return out

MOTIFS=motifs()

def geometry(w,p,q):
    t=[0]
    for c in w:
        t.append(t[-1]+(p if c=='S' else q))
    origin=t[10]
    t=[a-origin for a in t]
    g=t[11]
    out=[]
    for _ in range(4):
        ss=[]; ll=[]
        for a,b in zip(t,t[1:]):
            d=b-a
            assert d==p or d==q
            (ss if d==p else ll).append(a)
        out.extend([(p,2*p+q,ss),(p,p+2*q,ll)])
        t=ll
        p,q=q,p+q
    return g,out

def div(n,k):
    if isinstance(n,Q):
        return n/k
    return R(n,k)

def cells(w,p,q,lo,hi):
    g,scales=geometry(w,p,q)
    baseline=2*p*(q-p)
    # Rows outside this band contribute zero throughout the whole domain.
    scales=[(a,b,[t for t in ts if -a<=t<=g+hi-b+a]) for a,b,ts in scales]
    xs={0,g}; ys={lo,g+hi}
    for a,b,ts in scales:
        for t in ts:
            xs.update(v for v in (t,t+a) if 0<v<g)
            ys.update(v for v in (t+b-a,t+b) if lo<v<g+hi)
    xs=sorted(xs); ys=sorted(ys)
    for x0,x1 in zip(xs,xs[1:]):
        for y0,y1 in zip(ys,ys[1:]):
            if y1-x0<lo or y0-x1>hi:
                continue
            # Twice the midpoints, to avoid division.
            x=x0+x1; y=y0+y1
            A=B=E1=0; E0=baseline
            for a,b,ts in scales:
                s=r=0
                for t in ts:
                    if x>=2*(t+a) or y<=2*(t+b-a):
                        continue
                    v,u=(0,a) if x<=2*t else (-1,t+a)
                    z,h=(0,a) if y>=2*(t+b) else (1,a-t-b)
                    A+=(v-s)*z
                    B+=(v-s)*h
                    E1+=(u-r)*z
                    E0+=(u-r)*h
                    s,r=v,u
            yield (x0,x1,y0,y1),(A,B,E1,E0)

def extremal_points(rect,poly,lo,hi):
    x0,x1,y0,y1=rect
    A,B,E1,_=poly
    for x in (x0,x1):
        for y in (y0,y1):
            if lo<=y-x<=hi:
                yield x,y
    for n in (lo,hi):
        l=max(x0,y0-n); r=min(x1,y1-n)
        if l<=r:
            yield l,l+n
            yield r,r+n
            if A>0:
                x=div(-(A*n+B+E1),2*A)
                if l<=x<=r:
                    yield x,x+n

def prove_region(p,q,lo,hi,shift):
    seen=zeros=0
    for w in MOTIFS:
        for rect,poly in cells(w,p,q,lo,hi):
            A,B,E1,E0=poly
            for x,y in extremal_points(rect,poly,lo,hi):
                z=A*x*y+B*x+E1*y+E0
                d=y-x-shift
                deficit=z-C*d*d
                assert deficit>=0, (w,p,q,x,y,poly,rect,deficit)
                seen+=1
                zeros+=deficit==0
    return seen,zeros

def short_lengths():
    w='0'
    while len(w)<100:
        w=''.join('01' if c=='0' else '0' for c in w)
    def closed(v):
        if len(v)==1: return True
        for b in range(len(v)-1,0,-1):
            if v[:b]==v[-b:]:
                return all(v[i:i+b]!=v[:b] for i in range(1,len(v)-b))
        return False
    for n in range(1,8):
        W={w[i:i+n] for i in range(len(w)-n+1)}
        assert len(W)==n+1
        for u in W:
            z=len({u[i:j] for i in range(n) for j in range(i+1,n+1)
                   if closed(u[i:j])})
            assert z>=C*n*n

def check_upper_witness():
    motif='LLSLSLLSLSLLSLLSLSLLSLLSLSLLSLSLLSLLSLSLLSLLSLSL'
    assert motif in MOTIFS
    x=0
    y=2+5*PHI
    _,scales=geometry(motif,1,PHI)
    total=2*(PHI-1)
    for a,b,ts in scales:
        prev=0
        for t in ts:
            left=max(0,a-max(0,x-t))
            right=max(0,a-max(0,t+b-y))
            total+=(left-prev)*right
            prev=left
    assert total==PHI*(2+3*PHI)==C*y*y

if __name__=='__main__':
    result=prove_region(1,PHI,2+3*PHI,4+5*PHI,0)
    assert result[1]>0
    print('Reference (checks, equality):', result, flush=True)
    p,q=1,2
    total=scales=0
    while p<100000:
        a,b=prove_region(p,q,2*p+3*q+2,3*p+5*q+1,2)
        total+=a
        scales+=1
        assert b==0
        p,q=q,p+q
    short_lengths()
    check_upper_witness()
    print('Finite scales, checks, first p beyond threshold:',scales,total,p)
    print('Lengths 1 to 7 verified.')

```
