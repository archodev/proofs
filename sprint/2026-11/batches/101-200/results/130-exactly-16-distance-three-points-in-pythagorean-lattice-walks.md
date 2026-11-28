# Exactly 16 distance-three points in Pythagorean lattice walks

**Primary source:** [Original problem](https://arxiv.org/html/2605.20831v2).

**Verified scope:** Willemson C1: the three indicated symmetry orbits give all 16 exceptions; every other nonzero point has infinitely many two-hop walks.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/130/embedded-01.py)

---

# The Pythagorean walk distance-three conjecture

Complete constructive proof, 2026-11-28. Source Jan Willemson, [Pythagorean walks on Z², arXiv:2605.20831v2](https://arxiv.org/html/2605.20831), concluding Conjecture 1. Vertices are integer lattice points. An edge requires integer Euclidean length with both coordinates changed, so horizontal and vertical moves are forbidden. The distance-three vertices from the origin are exactly the coordinate sign changes and swaps of (1,0),(2,0),(2,1), as conjectured. In fact every other nonzero target has **infinitely many** different two-edge walks, even targets that are already one edge away.

Priority checked exact source v2, author follow-up, Gazette and title/arXiv searches, targeted MathDB, Diderot, Crab Research, aiXiv, TruReTuring and GitHub/Pell searches. The author already proved diameter three, the three exclusions, axis coverage and the ray (n,2n) for n≥2, credit as below. No prior proof found for the universal conjecture. [MathDB tag page](https://mathdb.com/database?tag=pythagorean-triples) lists the exact question (#374826) open with no comments or answers visible in that listing; its individual page was not accessible by retrieval on this pass. The author's public follow-up explicitly still reports the full conjecture as open. A standard Pell theorem is used, not a novelty claim.

## 1. Pell extension lemma

Let v=(g,h)∈Z² be nonzero and D=g²+h². Write Jv=(−h,g). Suppose some lattice point P₀ has integral distances r₀=|P₀| and s₀=|P₀−v|; its segments may be horizontal or vertical, i.e. not yet valid edges. Put k=r₀−s₀, L₀=r₀+s₀, V₀=2 det(v,P₀), and M=D−k². If M is positive and nonsquare, then there are infinitely many lattice points P with both distances integral and neither segment horizontal or vertical.

For any point with distances r,s, let L=r+s and k=r−s. Then v·(2P−v)=r²−s²=kL, and det(v,2P−v)=V=2 det(v,P). The squared norm of 2P−v is also 2r²+2s²−D=L²+k²−D. Resolving this vector in the basis (v,Jv) gives the exact equation
V²−M L²=−MD.                         (1)
Conversely reconstruct
P=(D v+kL v+V Jv)/(2D).               (2)
Indeed |2P−v|²=((kL)²+V²)/D=L²−M by (1), and v·(2P−v)=kL by (2). Thus 4|P|²=(L+k)² and 4|P−v|²=(L−k)². If (V,L)≡(V₀,L₀) (mod 2D), (2) yields an integer lattice point and L has the same parity as k. If L>|k|, the two positive integer lengths are (L+k)/2,(L−k)/2.

By the classical Pell theorem, for positive nonsquare M there exist positive integers A,B with A²−M B²=1. Multiplication by A+B√M acts on (V,L) by integer matrix [[A,MB],[B,A]] with determinant 1. Its reduction modulo 2D is invertible, and the finite group of invertible matrices modulo 2D ensures some positive power is identity there. Write U>1 for that powered unit and iterate
V_n+L_n√M=(V₀+L₀√M)U^n.
The common negative norm and L₀>0 imply V₀+L₀√M>0 and V₀−L₀√M<0; conjugation replaces U by U⁻¹. Thus L_n grows to infinity, giving infinitely many distinct lattice points by (2), with admissible integer lengths for all sufficiently large n. Distinctness also follows from their unbounded sum of distances.

Exclude the four coordinate lines through the foci. On a coordinate line through 0, write P=t e with e a standard unit coordinate vector and fix the sign of t. Using |P−v|=|t|−k and squaring gives
M+2(k·sign(t)−v·e)t=0.
Since M>0, there is at most one solution on each sign, including none when the linear coefficient is zero; t=0 cannot solve it. The two lines through v are handled by translating by −v and interchanging foci (new difference −k and new base −v). Thus only finitely many of the constructed points could yield a forbidden step. This argument also applies to an axis target or k=0.

## 2. Constructing nonsquare Pell parameters

Sign changes and swapping coordinates are graph automorphisms. Begin with g,h>0. The rectangular corner P₀=(g,0) has integer distances g,h, so M=2gh. If this is nonsquare the lemma immediately applies.

Otherwise, a positive integer scaling of a valid walk is valid (and preserves distinct intermediates). Divide by gcd(g,h) and treat primitive (g,h) first. For coprime positive g,h, 2gh can be a square only when, up to swapping, h=p² is odd, g=2q², and gcd(p,q)=1. This is immediate by comparing valuations at each odd prime and at 2.

The replacement seed is simple. For any positive divisor d of h² with d<h and e=h²/d having the same parity as d, let a=(e−d)/2>0 and c=(e+d)/2. Then a²+h²=c². The point P₀=(g+a,0) has lengths g+a and c, so k=g−d and
M=h²+2gd−d²>0.                       (3)
Choose d as follows:
- If p>1, take d=ℓ for an odd prime ℓ dividing p. Both d,e are odd, ℓ<h, and (3) has ℓ-adic valuation exactly 1 because h² and d² are divisible by ℓ², while 2g is coprime to ℓ. Thus M is nonsquare.
- If p=1, swap so g=1,h=2q². If q has odd prime divisor ℓ, take d=2ℓ. Then d<h, e is even, and M again has ℓ-adic valuation exactly 1.
- If p=1,q=2^j with j≥1, retain g=1,h=2q² and take d=4. Here d<h, e is even, and M=h²−8 has 2-adic valuation exactly 3.
- The only primitive target not covered is (1,2). For its positive multiples (g,h)=(n,2n) with n≥2, apply (3) directly with d=2, e=2n². Then M=4(n²+n−1) is nonsquare because n²<n²+n−1<(n+1)². This independently recovers the author's Theorem 5 and gives infinitely many walks. The unscaled case n=1 is genuinely exceptional.

All non-axis targets outside the stated exceptions now follow either by direct construction or scaling a primitive target.

## 3. Axes and negative exceptions

Axis coverage was already proved in Willemson's Theorem 4. For completeness and the infinitude refinement: by symmetry consider v=(n,0), n≥3. For odd n use the Pythagorean leg pairs
((2n−1)(n+1)/2, n(n²−1)), and ((2n+1)(n−1)/2, n(n²−1)).
They arise by Euclid parameters (n,n−1) and (n+1,n), with positive scales (n+1)/2 and (n−1)/2. The horizontal coordinates differ by n, giving a legitimate two-edge walk. Their hypotenuses are n³−(n−1)/2 and n³−(n+1)/2, so k=1 and M=n²−1 is nonsquare. For n=4 use (9,12) and (5,12), whose lengths are 15 and 13, so k=2, M=12. Every remaining n≥3 is a power-of-two multiple of an odd n≥3 or of 4; scaling gives the axis claim including infinitude.

The three exclusions were previously known in Willemson's Theorems 1 and 2. Short independent verification: none is a graph neighbor. For (1,0) a valid two-hop intermediary is off-axis, so strict reverse triangle inequality gives |k|<1 and k=0; equal lengths demand x=1/2, impossible in the lattice. For (2,0), strict reverse triangle gives |k|<2 and r,s have the same parity as their squared distances have the same parity, hence k=0. Equal lengths demand x=1, where |P|²=y²+1 is strictly between y² and (|y|+1)² for nonzero integer y. For (2,1), |k|≤√5 and r,s have opposite parity, so k=±1. Now D=5,M=4, and (1) yields (L−V/2)(L+V/2)=5. Both factors are positive because L>0 and (V/2)²=L²−5. Thus L=3 and r,s are 1 and 2, neither possible for a non-axis integer segment. For instance 1² and 2² are not sums of two nonzero integer squares.

The universal three-step bound follows from Willemson's exact identity
(g,h)=(3g+4h)(3,4)−(3g+4h)(4,3)+(g+h)(4,−3).
Use the nonzero terms as successive steps. Thus the exclusions are all at distance exactly three, and their distinct sign changes and swaps give exactly sixteen vertices.

## 4. Small reproducible example of the new method

Target v=(1,8) comes from primitive p=1,q=2 and uses d=4,e=16,a=6,c=10. Start with the invalid axis point P₀=(7,0), where (r,s)=(7,10), D=65, k=−3, M=56, (V,L)=(−112,17). The norm-one unit 15+2√56 acts twice to give (V,L)=(6832,913). Although the particular second power is not needed to fix every residue class modulo 130, its action on this seed gives an integral reconstruction, P=(−441,−112). Direct arithmetic checks |P|=455 and |P−(1,8)|=458; neither step is axis-aligned. The general proof uses a guaranteed modulus-preserving power rather than relying on this convenient orbit coincidence.

## 5. Exact construction replay (nonessential to the proof)

The following Python standard-library audit generated and independently checked both squared lengths and both coordinate changes for all 431 nonexceptional targets in the sector 0≤h≤g≤28. The largest generated length used 16,491 bits, reflecting that this easy guaranteed construction is not meant to minimize distances. The code follows the congruence orbit of the seed, not the full matrix, which is equally valid. It also checks the small explicit (1,8) demonstration independently.

```python
from math import gcd,isqrt

def is_square(x):
    return isqrt(x)**2 == x

def fundamental(M):
    assert not is_square(M)
    r=isqrt(M)
    m,d,a=0,1,r
    p,q,pp,qq=1,0,0,1
    while True:
        p,pp=a*p+pp,p
        q,qq=a*q+qq,q
        if p*p-M*q*q==1: return p,q
        m=d*a-m
        d=(M-m*m)//d
        a=(r+m)//d

def mul(M,x,y):
    return (x[0]*y[0]+M*x[1]*y[1],x[0]*y[1]+x[1]*y[0])

def power(M,u,n):
    x=(1,0)
    while n:
        if n&1: x=mul(M,x,u)
        u=mul(M,u,u)
        n>>=1
    return x

def pell_walk(g,h,x,y):
    r,s=isqrt(x*x+y*y),isqrt((x-g)**2+(y-h)**2)
    assert x*x+y*y==r*r and (x-g)**2+(y-h)**2==s*s
    k,L,V=r-s,r+s,2*(g*y-h*x)
    D=g*g+h*h
    m=2*D
    M=D-k*k
    assert M>0 and not is_square(M)
    assert V*V-M*L*L==-M*D
    a,b=fundamental(M)
    v0,l0=V%m,L%m
    v1,l1=v0,l0
    count=0
    while True:
        v1,l1=(v1*a+l1*b*M)%m,(v1*b+l1*a)%m
        count+=1
        if (v1,l1)==(v0,l0): break
    u=power(M,(a,b),count)
    for _ in range(9):
        V,L=mul(M,(V,L),u)
        nx,ny=D*g+k*L*g-V*h,D*h+k*L*h+V*g
        assert nx%m==0 and ny%m==0 and (L+k)%2==0
        X,Y=nx//m,ny//m
        r,s=(L+k)//2,(L-k)//2
        assert r>0 and s>0
        assert X*X+Y*Y==r*r and (X-g)**2+(Y-h)**2==s*s
        if X not in (0,g) and Y not in (0,h):
            return X,Y,r,s
    raise AssertionError((g,h,x,y))

def odd_prime(n):
    return next((i for i in range(3,n+1,2) if n%i==0),None)

def target(g,h):
    if g==0: return None
    if h==0:
        if g<3: return None
        n=g
        while n%2==0 and n!=4: n//=2
        scale=g//n
        if n==4: X,Y=9,12
        else: X,Y=(2*n-1)*(n+1)//2,n*(n*n-1)
        return pell_walk(g,h,scale*X,scale*Y)
    if not is_square(2*g*h): return pell_walk(g,h,g,0)
    scale=gcd(g,h)
    g,h=g//scale,h//scale
    swap=False
    if h%2==0: g,h=h,g; swap=True
    p,q=isqrt(h),isqrt(g//2)
    assert p*p==h and 2*q*q==g
    if p>1:
       d=odd_prime(p)
    else:
       g,h=h,g
       swap=not swap
       if q==1:
           if scale==1: return None
           g,h=g*scale,h*scale
           scale=1
           d=2
       else:
           ell=odd_prime(q)
           d=2*ell if ell else 4
    start=g+(h*h//d-d)//2
    X,Y,r,s=pell_walk(g,h,start,0)
    if swap:X,Y=Y,X
    return scale*X,scale*Y,scale*r,scale*s

def main(n):
    count=0
    maximum_bits=0
    for g in range(n+1):
        for h in range(g+1):
            w=target(g,h)
            if not w:
                assert (g,h) in [(0,0),(1,0),(2,0),(2,1)]
                continue
            count+=1
            x,y,r,s=w
            assert x not in (0,g) and y not in (0,h)
            assert x*x+y*y==r*r and (x-g)**2+(y-h)**2==s*s
            maximum_bits=max(maximum_bits,r.bit_length(),s.bit_length())
    print('certified two-hop outputs',count,'max length bits',maximum_bits)
    x,y,r,s=-441,-112,455,458
    assert x*x+y*y==r*r and (x-1)**2+(y-8)**2==s*s
    print('explicit example',(x,y),(r,s))
if __name__=='__main__': main(28)
```
