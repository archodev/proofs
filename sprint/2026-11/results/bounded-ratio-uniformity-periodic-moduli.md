# Bounded ratio increments can be jointly uniform and periodic modulo every integer

**Status: complete deterministic construction and counterexample for both scopes of MO509100, one source bundle.** There is an explicit computable strictly increasing positive-integer sequence \(x_n\) with \(2\le x_{n+1}/x_n<5\), whose fractional one-step and two-step ratios are jointly uniformly distributed, while \(x_n\) is periodic from its first term modulo every positive integer. Modulo every integer \(k\ge2\) the periodic sequence is nonconstant (\(x_1=1,x_2=2\)).

Primary: [John C, MO509100](https://mathoverflow.net/questions/509100/conjecture-on-bounded-multiplicative-increments-and-equidistribution-modulo-1), March 15, 2026, revised March 18. The first question asks for a deterministic example whose two fractional ratios are marginally uniformly distributed while ratios are bounded. The boxed conjecture adds joint uniform distribution and positive integral \(x_n\), and asserts that some fixed \(d\ge1\) rules out periodicity mod every \(k\) with \(\gcd(k,d)=1\). Our sequence has the joint property and is nontrivially periodic even for all primes, so it refutes the conjecture without exploiting \(k=1\). The direct primary displays zero answers; comments only address a decreasing-ratio variant, not this construction. The exact source ID/title plus Left to Solve, Halmos and TruReTuring searches found no exact prior. The only preexisting internal numeric substring hit was embedded in unrelated raw Gram data.

## An elementary uniformizing transition

For any real \(r\in[2,7/2]\), consider
\[
s=2+u+v/r,\qquad (u,v)\in[0,1]^2
\]
with the normalized area measure on the square, used only as an averaging argument. The fractional part \(\{s\}\) is uniform on the circle: holding \(v\) fixed, \(u\) runs through an entire unit interval. Likewise \(\{rs\}=\{2r+ru+v\}\) is uniform by holding \(u\) fixed. Both statements hold for each fixed \(r\). The image interval for \(s\) is \([2,3+1/r]\subseteq[2,7/2]\), and the induced distribution has no mass on any finite subset of \(s\)-values (each one-value inverse image is a line segment in the square).

## A completely deterministic sequence of rational target ratios

Enumerate all dyadic half-open intervals \(I\) partitioning \([0,1)\) at each level, and all their same-level rectangle pairs \(I,J\), in some fixed computable order (for example level-by-level, intervals before rectangles, left-to-right lexicographic). Use two types of test, with the following increment proposed for a transition from \(r\) to \(s\):
\[
G_I(r,s)=\mathbf1_{\{\{s\}\in I\}}-|I|,\qquad
H_{I,J}(r,s)=\mathbf1_{\{\{r\}\in I\}}\bigl(\mathbf1_{\{\{rs\}\in J\}}-|J|\bigr).
\]
Each test's increment has mean zero under the preceding averaging rule, for every fixed \(r\), and absolute value at most 1.

Start \(r_1=2\). At step \(n\), activate test number \(n\) with initial score 0. All earlier active tests retain their accumulated scores \(A_j\). Use the quadratic potential \(\sum_{j\le n}2^{-j}A_j^2\). On average over the allowed transition, the new potential is at most the old one plus \(\sum_{j\le n}2^{-j}\le1\): all linear cross terms have zero average, and each squared increment is at most 1. For the finitely many current tests the proposed potential is constant on each open subinterval of \(s\in(2,3+1/r_n)\) cut out by their relevant boundary points, which are rational because \(r_n\) is rational. The distribution on \(s\) is nonatomic, so some such open subinterval has proposed potential at most old potential plus 1. Define \(r_{n+1}\) to be the midpoint of the leftmost open subinterval **minimizing** that potential. This uses only finite rational arithmetic and has exactly specified tie-breaking. The integral argument proves its bound; no random value is chosen in the construction.

After \(N\) steps the potential is at most \(N\). For every fixed test \(j\), its average signed discrepancy therefore tends to zero: the magnitude of its accumulated score is at most \(2^{j/2}\sqrt N\), and the finite prefix before activation does not matter. The tests \(G_I\) first imply that \(\{r_n\}\) is uniformly distributed (using \(r_{n+1}\) instead changes only two endpoints of an empirical sum). Then the tests \(H_{I,J}\) give
\[
\lim_{N\to\infty}\frac1N\sum_{n=1}^N
  \mathbf1_{\{\{r_n\}\in I,\ \{r_nr_{n+1}\}\in J\}}
= |I||J|.
\]
All dyadic boxes follow by refining to a common level, and then all axis-parallel boxes by approximating their sides above and below by dyadic endpoints. This proves the full joint uniform distribution of \((\{r_n\},\{r_nr_{n+1}\})\).

## Integer rounding with compatible periodicities at every modulus

Put \(M_j=j!\) for \(j\ge0\), \(T_0=1\), and \(T_j=2M_jT_{j-1}\) for \(j\ge1\). Then \(M_i\mid M_j\) and \(T_i\mid T_j\) for \(i\le j\), and \(M_j\le 2^{T_j/2}\) (trivial for \(j=0\), and \(M_j\le T_j/2\) for \(j\ge1\)). Start \(x_1=1\). At step \(n\ge1\), let \(j\) be the largest index with \(T_j\le n\) and choose \(x_{n+1}\) to be the least integer at least \(r_n x_n\) satisfying
\[
x_{n+1}\equiv x_{n+1-T_j}\pmod{M_j}.
\]
The right index is positive and already constructed. The rule gives \(x_2=2\).

Inductively, every active earlier period constraint is also satisfied at this new term. For \(i\le j\), the two earlier indices \(n+1-T_j,\ n+1-T_i\) differ by a multiple of \(T_i\); iterating the already established \(T_i\)-equalities on the constructed prefix shows their \(x\)-values are congruent mod \(M_i\). The imposed new congruence mod \(M_j\) implies it mod \(M_i\) because \(M_i\mid M_j\). Thus for each \(i\), \(x_{a+T_i}\equiv x_a\bmod M_i\) for every \(a\ge1\), without discarding any initial segment. Every integer \(k\) divides some \(M_i\), proving exact periodicity modulo all \(k\).

Upward rounding gives \(x_{n+1}\ge2x_n\), so \(x_n\ge2^{n-1}\), and
\[
0\le \frac{x_{n+1}}{x_n}-r_n
<\frac{M_j}{x_n}\le 2^{1-n/2}.
\]
Thus the perturbed ratios are still uniformly bounded by \(7/2+\sqrt2<5\). Their one-step values and their successive products differ from \(r_n\) and \(r_nr_{n+1}\) by quantities tending to zero. Uniform distribution on the circle and its square is unaffected by a perturbation whose torus distance tends to zero: test any continuous periodic function, using uniform continuity, and then approximate boxes from above and below by continuous functions (their boundaries have measure zero). Since \(x_{n+2}/x_n=(x_{n+1}/x_n)(x_{n+2}/x_{n+1})\), the constructed integer sequence has exactly the sought joint property. It answers the first existence question and disproves the boxed modular assertion, even in its nontrivial-modulus reading.

## Portable exact prefix replay

The construction itself is the proof; the code below gives a deterministic exact rational implementation verifying the potential and periodicity on its generated prefix. It has no random number generator and no external dependencies.

```python
from fractions import Fraction as F
from itertools import product

def tests():
    h=1
    while True:
        intervals=[(F(i,2**h),F(i+1,2**h)) for i in range(2**h)]
        for I in intervals: yield I,None
        yield from product(intervals,repeat=2)
        h+=1

def frac(x): return x-(x.numerator//x.denominator)
def hit(I,x): return I[0]<=x<I[1]
def length(I): return I[1]-I[0]

def choose(r,fs,old):
    lo,hi=F(2),F(3)+1/r
    cuts={lo,hi}
    for I,J in fs:
        m,K=(1,I) if J is None else (r,J)
        # 2 <= s <= 3.5 and 2 <= r <= 3.5, so m*s <= 12.25.
        for k in range(14):
            for a in K:
                q=(k+a)/m
                if lo<q<hi: cuts.add(q)
    pieces=sorted(cuts)
    bestA,best,bestQ=None,None,None
    R=frac(r)
    for a,b in zip(pieces,pieces[1:]):
        s=(a+b)/2
        S,V=frac(s),frac(r*s)
        new=[v+(hit(I,S)-length(I) if J is None else
                hit(I,R)*(hit(J,V)-length(J)))
             for (I,J),v in zip(fs,old)]
        Q=sum(v*v/F(2**j) for j,v in enumerate(new,1))
        if bestQ is None or Q<bestQ: best,bestQ,bestA=s,Q,new
    return best,bestQ,bestA

def construct(N):
    r,x=F(2),[1]
    fs,old=[],[]
    Q=0
    gen=tests()
    j,M,T=0,1,1
    prev=[]
    for n in range(1,N):
        while 2*M*(j+1)*T<=n:
            j+=1
            M*=j
            T*=2*M
            prev.append((M,T))
        target=r*x[-1]
        c=-(-target.numerator//target.denominator)
        y=c+(x[n-T]-c)%M
        assert 0<=y-target<M and y>=2*x[-1]
        x.append(y)
        for m,t in prev: assert (x[-1]-x[n-t])%m==0
        fs.append(next(gen));old.append(0)
        r,newQ,old=choose(r,fs,old)
        assert newQ<=Q+1
        Q=newQ
    return x,Q

x,Q=construct(120)
print('first terms:',x[:10])
print('integer, periodicity, and greedy-potential checks passed')
```
