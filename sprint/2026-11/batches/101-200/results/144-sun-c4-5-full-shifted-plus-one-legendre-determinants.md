# Sun C4.5 full shifted-plus-one Legendre determinants

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S4).

**Verified scope:** Both prime residue classes and all four variables in the full shifted-plus-one determinants.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/144/embedded-01.py)

---

# Full proof of Sun Conjecture 4.5 (both residues, all parameters)

**Target and status.** Zhi-Wei Sun, [arXiv:2405.03626v8, Conjecture 4.5, equations (4.13)–(4.14)](https://arxiv.org/html/2405.03626v8#S4), asks for the determinant with entries χ(j+k+1)+x+χ(j)y+χ(k)z+χ(jk)w, for 0≤j,k≤n=(p−1)/2 and every prime p>3. This is the full theorem, not the one-parameter scalar family already known to Chapman. The nonconstant vector is not an interior column.

Write χ for the Legendre symbol (χ(0)=0), ρ=χ(−1)=(-1)^n, S=[χ(j+k+1)]_{0≤j,k≤n}, u=[χ(j)]_{0≤j≤n}, and A_s=det S, E_s=[x]det(S+xJ), with J all ones. In terms of the known scalar data, we show that the desired determinant equals
  A_s(1+y+z+c w)+E_s x+(c E_s−A_s)(xw−yz),   c=ρ(1−p/2).             (1)
We first establish the two new inverse entries independent of the scalar evaluations.

## 1. Cyclotomic projection and the single corrected corner

Let ζ=exp(2πi/p), let R,N be the sets of roots ζ^j for j a nonzero quadratic residue/nonresidue, and put
  Q(Z)=∏_{α∈R}(Z−α),  P(Z)=∏_{α∈N}(Z−α),  A(Z)=(Z−1)Q(Z).
Let C={1}∪R be the node set and τ=Σ_{j∈F_p}χ(j)ζ^j. The Gauss-sum identities give τ≠0 and
  1+2Σ_{α∈R}α^s=τχ(s) if p does not divide s, and p otherwise.
In particular τ²=ρp, though that square identity is not needed for the inverse calculation. The products of the roots in R and N are each 1: multiplication of their indexes by any nonidentity quadratic residue permutes each list, forcing the sum of its indexes to vanish modulo p. Thus P(0)=ρ and A(0)=−ρ.

Let M=[α^j] with rows j=0,...,n and columns α∈C. In node coordinates let D be diagonal with D_1=1 and D_α=2α for α∈R, and put β_α=1/A'(α), a_α=1/α. Lagrange interpolation gives
  M^(-1)e_n=β,  M^(-1)e_0=ρ diag(a)β,
because the leading and constant coefficients of A(Z)/((Z−α)A'(α)) are β_α and −A(0)β_α/α respectively. Here e_j in the physical coordinates denotes the jth unit vector; in the node coordinates write e_* for the unit vector at node 1. In particular M e_* is the all-ones vector.

The indices j+k+1 run from 1 to p, and p occurs exactly at j=k=n. Consequently
  τ S = M B M^T,        B = D−p ββ^T.
The analogous formula for u has precisely the j=0 correction, so
  τ u = M q,           q = D a−pρ diag(a)β.

## 2. Three moments and the inverse entries

Let r_j=Σ_{α∈C} α^(−j) β_α²/D_α for j=0,1,2. The relation A(Z)P(Z)=Z^p−1 implies A'(α)P(α)=p/α at each node. Accordingly, for l=1,2,3, put
  b_l=pΣ_{α∈C}α^(−l)β_α²=Σ_{α∈C}α^(1−l) P(α) β_α.
In the partial fractions P(Z)/A(Z)=Σ_{α∈C}P(α)β_α/(Z−α), b_1 is the leading 1/Z coefficient, b_2 is minus the constant term at zero, and b_3 is minus the linear coefficient at zero. Thus b_1=1 and b_2=−P(0)/A(0)=1. Set
  L=Σ_{α∈C}α^(−1)=(1+ρτ)/2,   L'=Σ_{α∈N}α^(−1).
The logarithmic derivatives at zero of A and P are −L and −L', respectively. As P(0)/A(0)=−1, b_3=L−L'=1+ρτ. Accounting for D_1=1 rather than 2,
  p r_j = (b_{j+1}+p β_1²)/2.
In particular r_1=r_0 and pr_2=pr_0+ρτ/2.

Likewise the partial fractions of 1/A at zero give
  Σ β_α/α=−1/A(0)=ρ,   Σ β_α/α²=A'(0)/A(0)²=ρ L.
Therefore
  β^T D^(-1)q = ρ(1−p r_1)=ρ(1−p r_0),
  q^T D^(-1)q = ρτ−2p L+p² r_2.
Here the first term of the second line is a^T D a = 1+2Σ_R α^(−1)=ρτ.

Chapman's scalar evaluation below gives A_s≠0, so B is invertible and 1−p r_0≠0. Sherman–Morrison now yields
  B^(-1)q = D^(-1)q + pρ D^(-1)β.
At node 1 its coordinate is exactly 1, since the two β terms cancel there. Thus 1^T S^(-1)u=e_*^T B^(-1)q=1. For the quadratic form,
  τ u^T S^(-1)u = q^T B^(-1)q
    = ρτ−2p L +p² r_2 +p(1−p r_0)
    = ρτ−p(1+ρτ)+pρτ/2+p
    = ρτ(1−p/2).
This proves u^T S^(-1)u=c.

## 3. Exact expansion and source normalization

The remaining Gram entry 1^T S^(-1)1 is E_s/A_s by the rank-one determinant lemma. Therefore for columns V=[1,u], its Gram matrix is [[E_s/A_s,1],[1,c]]. The general matrix is S+V[[x,z],[y,w]]V^T. Its determinant by the rank-two lemma is A_s times the determinant of the corresponding 2×2 update, exactly (1).

For p≡1 mod 4, write Q_p=χ(2)2^n, where χ(2)=(-1)^(n/2), and let a_p,b_p be Sun's (1.1), ε_p^{h(p)}=a_p+b_p√p. Then [Sun Remark 4.5 and equation (1.3)](https://arxiv.org/html/2405.03626v8#S1), citing Chapman (2004), Corollary 3, give (A_s,E_s)=Q_p(−a_p,pb_p). The first is nonzero, since a unit of norm ±1 cannot have zero rational part in Q(√p) for prime p. Equation (1), with c=−(p−2)/2, becomes exactly
  Q_p [p b_p (x+((p−2)/2)(yz−wx))
       +a_p (w(x+(p−2)/2)−(y+1)(z+1))].
For p≡3 mod 4 the same scalar result is (A_s,E_s)=(2^n,0). With c=(p−2)/2, (1) becomes exactly
  2^n [w((p−2)/2−x)+(y+1)(z+1)].
Thus all four parameters and both residue classes are proved.

## 4. Priority and exact replay

The latest original version is v8 (July 28, 2024) and explicitly separates Conjecture 4.5 from the known scalar case in Remark 4.5. [Yang–Zhang arXiv:2605.19517v3](https://arxiv.org/abs/2605.19517v3) handle a shifted difference kernel χ(j−k+1) on a smaller interval, not this shifted sum. [Le Lan–Liu arXiv:2611.33667v1](https://arxiv.org/abs/2611.33667v1) and [the related independent AIRR certificate](https://airr.science/papers/ARR-2026-5PYF357CCN84DRP8/versions/v1/) address Conjecture 3.2(i), unshifted and smaller, not the current four-parameter determinant. [arXiv:2507.18589](https://arxiv.org/html/2507.18589) gives related cyclotomic interpolation for different scalar determinants, not the inverse entries above. Exact number/title/kernel/formula searches including Halmos, MathDB, TruReTuring and Diderot found no earlier proof of the exact target.

The following standalone exact-integer Bareiss replay checks every independent coefficient in (1) directly against the original matrix for all 33 primes from 5 through 149. A_s,E_s are independently obtained from the scalar matrix rather than from class-number formulas, isolating the novel coefficient package. It passed.

```python
from math import isqrt

def det(A):
    A=[r[:] for r in A]
    n=len(A)
    den=sgn=1
    for k in range(n-1):
        z=next((j for j in range(k,n) if A[j][k]),None)
        if z is None:return 0
        if z!=k:A[k],A[z]=A[z],A[k];sgn=-sgn
        v=A[k][k]
        for i in range(k+1,n):
            q=A[i][k]
            for j in range(k+1,n):
                num=A[i][j]*v-q*A[k][j]
                assert num%den==0
                A[i][j]=num//den
            A[i][k]=0
        den=v
    return sgn*A[-1][-1]

pts=[(0,1,0,0),(0,0,1,0),(0,0,0,1),(1,0,0,1),(0,1,1,0),(3,-2,4,5)]
count=0
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    rho=(-1)**n
    Q={i*i%p for i in range(1,p)}
    def chi(i):
        i%=p
        return (1 if i in Q else -1) if i else 0
    u=[chi(i) for i in range(n+1)]
    A=[[chi(j+k+1) for k in range(n+1)]for j in range(n+1)]
    def evaluate(x,y,z,w):
        return det([[a+x+u[j]*y+u[k]*z+u[j]*u[k]*w
            for k,a in enumerate(row)] for j,row in enumerate(A)])
    D=evaluate(0,0,0,0)
    E=evaluate(1,0,0,0)-D
    c2=rho*(2-p)
    for x,y,z,w in pts:
        assert 2*evaluate(x,y,z,w)==2*D*(1+y+z)+2*E*x+c2*D*w+(c2*E-2*D)*(x*w-y*z),(p,x,y,z,w)
    count+=1
print(count,'primes through 149; all exact coefficient checks passed')
```
