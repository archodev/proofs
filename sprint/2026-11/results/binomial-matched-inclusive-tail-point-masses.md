# Binomial point masses at matched inclusive-tail quantiles

## Primary question and exact result

[MO342070, Strange inequality relating Binomial pmf and cdf](https://mathoverflow.net/questions/342070/strange-inequality-relating-binomial-pmf-and-cdf), posted by user113925 on Sept. 20, 2019. For 1≤k≤n/2 let p_b (“big”) and p_s (“small”) be the unique parameters satisfying

    P(Bin(n,p_b)≤k) = δ = P(Bin(n,p_s)≥k).

The question asks whether the point mass at k−1, and also at k, is no larger at p_b than at p_s, at least for 0<δ<1/3 and possibly through δ=1/2. Those comparisons are **true up to δ=1/2**, and in fact the exact sign switches at a single explicit tail-crossing level for each n,k.

Let L(p)=P(Bin(n,p)≤k), U(p)=P(Bin(n,p)≥k), and M(p)=P(Bin(n,p)=k). Let p_* solve L(p_*)=U(p_*), and set δ_*=L(p_*)=U(p_*). This exists uniquely and

    δ_* = (1+M(p_*))/2 > 1/2.

For every 0<δ<1, and every integer j with 0≤j≤k, the sign of
P(Bin(n,p_s)=j)−P(Bin(n,p_b)=j) is the sign of δ_*−δ, except that for n=2k and j=k the two masses coincide for all δ. At δ=δ_* the parameters themselves agree. Thus δ_* is the exact largest interval endpoint for the two inequalities jointly. Moreover 1/2 is the sharp *universal* endpoint even if k<n/2 is required.

The nondegenerate original domain is k≥1: for k=0 the inclusive upper tail is identically 1, so the stipulated matching does not exist at any small positive δ. If desired the endpoints δ=0,1 follow directly from parameters (p_s,p_b)=(0,1) and (1,0); the sign description above is stated for the open interval to exclude zero masses at both endpoints.

## 1. Matched point mass: an exact comparison of tail profiles

Put m=n−k≥k, p_0=k/n, and a(p)=p/(1−p). For 0<t<M(p_0), let p(t)<p_0<q(t) be the two solutions of M(z)=t. They exist uniquely since M(z)=C(n,k)z^k(1−z)^m is strictly increasing then strictly decreasing. We first show

    a(p(t)) a(q(t)) ≤ (k/m)^2,                            (1)

strictly if k<m. Use log odds v, so up to an additive constant the log mass is h(v)=kv−n log(1+exp(v)), maximized at v_0=log(k/m)≤0. Its second derivative is

    h''(v) = −n / [4 cosh(v/2)^2].

For each d>0, |v_0+d|≤|v_0−d|, with strict inequality if v_0<0. Hence h''(v_0+d)≤h''(v_0−d). Integrate twice, using h'(v_0)=0, to obtain h(v_0+d)≤h(v_0−d), strictly if v_0<0. The right-side log-odds offset at the same submaximal mass is therefore no greater than the left-side offset (on the right h is strictly decreasing). This says log a(p)+log a(q)≤2v_0 and proves (1).

Define G(t)=L(q(t))−U(p(t)). The binomial differentiation formulas (differentiate the finite sums and telescope) are

    U'(z)=k M(z)/z,       L'(z)=−m M(z)/(1−z),
    M'(z)=M(z)(k−nz)/[z(1−z)].

Using M(p)=M(q)=t, we get

    G'(t)=m q/(nq−k) − k(1−p)/(k−np).

The denominators are positive; after putting over a common denominator the numerator is

    k²(1−p−q)−n(m−k)pq
       = pq [k²/(a(p)a(q))−m²] ≥ 0

by (1). This holds strictly if k<m and t is in the open mass range. As t→0, p→0 and q→1, so U(p) and L(q) both tend to zero. Consequently

    L(q(t)) ≥ U(p(t)),                                   (2)

strictly for k<m, including the continuous upper endpoint t=M(p_0) where p=q=p_0. In particular L(p_0)≥U(p_0), strictly if k<m. Whenever M(p)=M(q), L(z)+U(z)=1+M(z) also gives L(p)−U(q)=L(q)−U(p), so the same sign in (2) holds for this other difference.

## 2. Transfer to matched tails and optimality of the endpoint

L strictly decreases from 1 to 0 and U strictly increases from 0 to 1 on [0,1]. Therefore there is a unique p_* with L=U. The parameters p_b,p_s are ordered in the direction p_b>p_s if δ<δ_* and p_b<p_s if δ>δ_*. Indeed compare each to p_* using monotonicity. In the symmetric case n=2k, binomial reflection gives L(1−p)=U(p), so p_b=1−p_s and the two masses at k equal for every δ.

Assume now k<m. By strict (2) at p_0, p_*>p_0 and U(p_0)<δ_*<L(p_0). Compare masses at k in three regimes.

1. For δ≤U(p_0), p_s≤p_0≤p_b. At the right-branch parameter q whose mass matches p_s, (2) gives L(q)>U(p_s)=δ (including the limiting case q=p_s=p_0). Thus p_b>q; its mass is strictly smaller than that at p_s because M is decreasing on this branch.
2. For δ≥L(p_0), p_b≤p_0≤p_s. At the right-branch parameter q whose mass matches p_b, the alternate form of (2) gives U(q)<L(p_b)=δ. Thus p_s>q and has strictly smaller mass than p_b.
3. For U(p_0)<δ<L(p_0), both parameters exceed p_0, so the comparison of the masses follows from the ordering of the parameters, with equality exactly at δ=δ_*.

This proves the sign statement for j=k. For any 0≤j<k, the ratio of the mass at j to that at k at parameter p is

    [C(n,j)/C(n,k)] a(p)^(−(k−j)),

a strictly decreasing positive function of p. On either side of δ_*, its ordering agrees with the just-proved comparison for mass at k. Thus all lower point masses have the same strict sign, including when the k masses tie identically in the symmetric case. This proves both original comparisons at every δ≤1/2 without having to assume any unproved positioning of p_s relative to the mode k/n.

For universal sharpness use odd n=2k+1 and k→∞, so k<n/2. Stirling's formula, applied to C(n,k)(k/n)^k(1−k/n)^(n−k), gives M(p_0)=O(n^(−1/2)) along these choices. Then δ_*=(1+M(p_*))/2≤(1+M(p_0))/2→1/2. Any fixed δ>1/2 therefore eventually lies beyond δ_* in this family, reversing *both* proposed comparisons. For even n=2k, the exact threshold for j<k is (1+C(2k,k)2^(−2k))/2 by symmetry, giving another sharpness family for the first inequality.

## Priority

The direct canonical page retrieved Nov. 28, 2026 shows no answers or comments, and the author's activity shows zero answers for this question. Exact title/ID, related matched binomial-tail/point-mass, public tracker (including LeftToSolve), crosspost, and whole private project searches gave no prior exact argument for these comparisons or the sharp endpoint. This is a bounded novelty check, not a guarantee; the elementary differentiation and log-odds calculus themselves are standard.

## Exact replay

This standard-library code isolates parameters using 34-bit dyadic brackets with exact integer polynomial signs, then bounds point masses on each bracket by endpoint values and the possible maximum at j/n, all with exact rational arithmetic. It spot-checks the analytic sign classification on two rational δ meshes for every n≤20 and 1≤k≤n/2. Symmetric equal-mass rows are analytic, not inferred from roundoff.

```python
from fractions import Fraction as F
from math import comb

D=1<<34
def dyadic_root(n, coeff, target):
    # coeff[j] multiplies p**j(1-p)**(n-j), monotone increasing.
    H=target.numerator*D**n
    def sgn(a):
        v=sum(c*a**j*(D-a)**(n-j) for j,c in enumerate(coeff) if c)
        return target.denominator*v-H
    l,h=0,D
    while h-l>1:
        t=(l+h)//2
        f=sgn(t)
        if f==0:
            return F(t,D),F(t,D)
        if f<0:l=t
        if f>0:h=t
    return F(l,D),F(h,D)

def pmf_interval(n,k,J):
    def M(x):
        return comb(n,k)*x**k*(1-x)**(n-k)
    l,h=J
    a,b=M(l),M(h)
    u=F(k,n)
    return min(a,b), M(u) if l<=u<=h else max(a,b)

tests=0
for n in range(2,21):
    for k in range(1,n//2+1):
        for delta in sorted({F(j,28) for j in range(1,28)}|
                            {F(j,19) for j in range(1,19)}):
            ps=dyadic_root(n,[comb(n,j) if j>=k else 0 for j in range(n+1)],delta)
            pb=dyadic_root(n,[comb(n,j) if j>k else 0 for j in range(n+1)],1-delta)
            if pb[0]>ps[1]: sign=1
            elif ps[0]>pb[1]: sign=-1
            else:
                assert ps==pb and ps[0]==ps[1]
                sign=0
            if delta<=F(1,2):
                assert sign==1
            for j in range(k+1):
                if sign==0 or (2*k==n and j==k):
                    continue
                sb=pmf_interval(n,j,ps)
                bb=pmf_interval(n,j,pb)
                if sign==1:
                    assert bb[1]<sb[0],(n,k,delta,j,ps,pb)
                if sign==-1:
                    assert sb[1]<bb[0],(n,k,delta,j,ps,pb)
                tests+=1

print(tests,"strict point-mass comparisons certified by rational intervals")
```
