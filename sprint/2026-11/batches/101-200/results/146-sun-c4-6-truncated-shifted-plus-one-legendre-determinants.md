# Sun C4.6 truncated shifted-plus-one Legendre determinants

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S4).

**Verified scope:** Both prime residues and the explicit positivity/integrality of n_p; equations (4.15)–(4.16).

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/146/embedded-01.py)

---

# Full proof of Sun Conjecture 4.6, shifted Legendre determinant on 1,...,n

**Exact target and result.** [Zhi-Wei Sun, arXiv:2405.03626v8, Conjecture 4.6, equations (4.15) and (4.16)](https://arxiv.org/html/2405.03626v8#S4). For every prime p>3, set n=(p−1)/2, χ the Legendre symbol, and take the kernel χ(j+k+1) with j,k=1,...,n. We prove the full source identity for p≡1 mod 4 (variables x,y,z), and for p≡3 mod 4 (variables x,y,z,w). The conjectured positive integer has the explicit formula
  n_p = p(p−1)b_p/4 − (p−3)a_p/2 − 1,                             (A)
where a_p+b_p√p=ε_p^{h(p)} has exactly Sun's normalization. This is genuinely the deleted-first-index determinant; the complete full-index C4.5 and the older one-parameter Chapman evaluation do not supply its bordered inverse entries.

## 1. Parent matrix and moment identities

Let ρ=χ(−1)=(-1)^n and S=[χ(j+k+1)]_{0≤j,k≤n}. Use the full-size columns v=1, u=(χ(j))_{j=0}^n, e=e_0. Let D_s=det S and α=v^T S^(-1)v. By [Chapman's Corollary 3 in Sun equations (1.3) and Remark 4.5](https://arxiv.org/html/2405.03626v8#S1), det(S+xvv^T)=K(pb_p x−a_p) for p≡1, where K=χ(2)2^n, and equals 2^n for p≡3. Thus S is always invertible and (D_s,α) is respectively (−Ka_p,−pb_p/a_p) or (2^n,0). For p≡1, a_p≠0 since a norm ±1 unit cannot have zero rational part.

For completeness, the cyclotomic data used below are as follows. Write ζ=exp(2πi/p), τ=Σχ(j)ζ^j, and let R,N be the sets of roots ζ^j associated with nonzero quadratic residues and nonresidues. Then τ²=ρp with τ=√p for p≡1, and τ=i√p for p≡3. Also 1+2Σ_R λ^k=τχ(k) except at multiples of p, where the sum is p. Put Q(Z)=∏_R(Z−λ), P(Z)=∏_N(Z−λ), A(Z)=(Z−1)Q(Z), and C={1}∪R. Each set R,N has product 1 (multiply the residue indices by a nonidentity quadratic residue and compare their sums), so A(0)=−ρ and P(0)=ρ.

Let M=[λ^j]_{0≤j≤n,λ∈C}, D be diagonal with D_1=1, D_λ=2λ otherwise, β_λ=1/A'(λ), a_λ=1/λ, and γ=ρ diag(a)β. Lagrange interpolation gives M^(-1)e_n=β and M^(-1)e=γ by reading the leading and constant coefficients of A(Z)/((Z−λ)A'(λ)); M^(-1)v=e_* is the unit vector at node 1. The only frequency multiple of p in j+k+1 is j=k=n, and the only one in j is j=0. Hence
  τ S = M B M^T,       B=D−pββ^T,
  τ u = M q,           q=D a−pγ.

Define r_j=Σ_{λ∈C}λ^(−j)β_λ²/D_λ for j=0,1,2 and set R_0=pr_0. From A(Z)P(Z)=Z^p−1, the partial fractions P/A give
  pΣ_{λ∈C} λ^(−l)β_λ² = 1, 1, 1+ρτ   for l=1,2,3 respectively.
Indeed it equals Σ λ^(1−l)P(λ)β_λ. This is the leading term at infinity for l=1, and the negative constant and linear coefficients at 0 for l=2,3. The constant quotient is −1, and its linear coefficient is −1−ρτ by logarithmic differentiation and Σ_R λ^(-1)−Σ_N λ^(-1)=ρτ. Accounting for the weight D_1 gives
  r_1=r_0,   pr_2=R_0+ρτ/2,   R_0=(1+pβ_1²)/2.
Also the partial fractions of 1/A at zero yield
  Σ β_λ/λ=ρ,   Σ β_λ/λ²=ρ L,   L=(1+ρτ)/2.

## 2. Full Gram matrix and the new border entries

Sherman–Morrison applies to B since S is invertible, so R_0≠1. In particular
  B^(-1)=D^(-1)+p D^(-1)ββ^T D^(-1)/(1−R_0).
We give the entire needed package:
  G=[v,u,e]^T S^(-1)[v,u,e]
   = [[α,1,s],[1,c,t],[s,t,d]],
  α=τ R_0/(1−R_0),   c=ρ(1−p/2),
  s=τρβ_1/(1−R_0),    t=1/2,    d=1/2+α/p.                     (B)
Here are direct checks. We have β^T D^(-1)q=ρ(1−R_0) and q^T D^(-1)q=ρτ−2pL+p²r_2. Thus B^(-1)q=D^(-1)q+pρ D^(-1)β has node-1 coordinate 1. This proves v^T S^(-1)u=1 and gives
  τ u^T S^(-1)u=q^T B^(-1)q=ρτ−2pL+p²r_2+p(1−R_0)=ρτ(1−p/2).
Also
  α=τ e_*^T B^(-1)e_*=τ(1+pβ_1²/(1−R_0))=τ R_0/(1−R_0).
The new mixed corner is s=τ e_*^T B^(-1)γ=τρβ_1(1+pr_1/(1−R_0)). Next,
  t=γ^T B^(-1)q = L−pr_2+pr_1=1/2.
Finally
  d=τ γ^T B^(-1)γ=τ(r_2+p r_1²/(1−R_0))
   =(τ/p)(R_0/(1−R_0)+ρτ/2)=α/p+1/2,
where the last step uses τ²=ρp.

To pass to the truncated determinant, add a further variable U times ee^T to the full 0,...,n matrix. The coefficient of U is the principal cofactor deleting index 0, i.e. the exact conjectured determinant. Apply the rank-three determinant lemma with update matrix diag([[x,z],[y,w]],U). The coefficient of U, divided by D_s, is
  d + (dα−s²)x + (d−st)(y+z) + (dc−t²)w + (det G)(xw−yz).      (C)
This is immediate by linear expansion in the rows of I+diag([[x,z],[y,w]],U)G: take row 3 from the update, then choose zero, one or two of the other update rows. Thus it remains valid even if the truncated matrix or a Gram subblock is singular.

## 3. Normalize in each residue class and prove (A)

**p≡1 mod 4.** Abbreviate a=a_p, b=b_p. By [Sun §1, the Dirichlet product immediately after its class-number formula](https://arxiv.org/html/2405.03626v8#S1), Q(1)=√p/η, where η=ε_p^{h(p)}=a+bτ>1. Since β_1=1/Q(1), τβ_1=η, so R_0=(1+η²)/2. Equating the two values of α gives
  τ(1+η²)/(1−η²)=−pb/a.
Cross multiplication using τ²=p gives (a−bτ)η=−1, proving a²−pb²=−1 without needing a separate norm theorem. In particular a=(η−η^(−1))/2>0 and b=(η+η^(−1))/(2√p)>0. Now (B) gives s=2η/(1−η²)=−1/a, d=1/2−b/a, and c=(2−p)/2.

With D_s=−Ka and w=0, the constant, y,z, and x coefficients of (C) after multiplication by D_s are respectively
  K(b−a/2),  K(b−a/2−1/2),  K(pb/2−a).
The needed last coefficient follows by expanding the 3×3 determinant:
  a det G = −a/2 + b(p²−p+4)/4 −1 − (p−2)(pb²−1)/(2a)
          = −a(p−1)/2 + b(p²−p+4)/4 −1
          = n_p+b−a.
Hence the coefficient of yz is K(n_p+b−a), giving exactly (4.15):
  (K/2)[(pb−2a)x+2(n_p+b−a)yz+(2b−a−1)(y+z+1)+1].
Equation (C) also gives the unasked w extension if wanted.

To prove n_p is an integer, write A_0=2a,B_0=2b, integers of the same parity because a+b√p is an algebraic integer and p≡1 mod 4. If p=4k+1, then n_p+1=[p k B_0−(2k−1)A_0]/2. If A_0,B_0 are even this is integral, and if they are odd the equation A_0²−pB_0²=−4 gives p≡5 mod 8, so k is odd and it is again integral. For positivity, b≥1/2 and a<√p b. As 2√p<p for p≥5,
  n_p > b[p(p−1)−2√p(p−3)]/4 −1 > bp/2−1 ≥ p/4−1 >0.
This completes every aspect of (4.15).

**p≡3 mod 4.** Now α=0 and R_0=0. Since Q(1)P(1)=p and P(1)=−Q(1) (reciprocal sets R,N with odd cardinality), |Q(1)|=√p. Let k be the sum of the least positive residue representatives in R, divided by p; it is an integer as above. The classical Dirichlet formula h(−p)=−p^(-1)Σ_{r=1}^{p−1}rχ(r) gives h(−p)=n−2k (see [this primary class-number treatment](https://www.aimsciences.org/article/doi/10.3934/era.2021065?viewType=HTML)). Each factor 1−ζ^r has phase −i exp(π i r/p) since sin(π r/p)>0, so
  Q(1)=(-i)^n (-1)^k √p = i√p (-1)^((n+1)/2+k)=τ (-1)^((h(−p)+1)/2).
Then s=−τ/Q(1)=(-1)^((h(−p)−1)/2). With c=(p−2)/2, d=t=1/2, and α=0, we have det G=s−(p−1)/2. Multiplying (C) by D_s=2^n gives exactly (4.16):
  2^(n−1)[(1−s)(y+z+2(yz−wx))+(p−3)(yz−wx+w/2)−2x+1].

## 4. Exact priority and replay

The promising titled [A Proof of a Conjecture of Zhi-Wei Sun on a Truncated Legendre-Symbol Determinant, arXiv:2606.22548v2](https://arxiv.org/html/2606.22548v2) is Sun Conjecture 3.4, a different kernel χ(j−k), range, parameters, and only p≡3. [Yang–Zhang arXiv:2605.19517v3](https://arxiv.org/abs/2605.19517v3) prove a shifted-difference result C4.8(i), not C4.6. [Le Lan–Liu arXiv:2611.33667v1](https://arxiv.org/abs/2611.33667v1) is the unshifted C3.2(i). Exact wording, source, kernel, coefficient/example n_p searches and Halmos/MathDB/TruReTuring/Diderot searches found no exact earlier result for either C4.6 clause. The older Chapman scalar determinant is used explicitly as input, without being counted as new.

Standalone exact replay passed all 33 primes 5 through 149 (16 in p≡1; 17 in p≡3), testing every independent coefficient. In p≡1, a,b come from the separate known full scalar identity; it also checks the seven n_p samples of Remark 4.6. In p≡3, h(−p) is computed independently by reduced primitive positive definite forms.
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

from fractions import Fraction as F

def h_imag(p):
    h=0
    for a in range(1,isqrt(p//3)+1):
        for b in range(-a,a+1):
            if (b*b+p)%(4*a): continue
            c=(b*b+p)//(4*a)
            if c<a or ((abs(b)==a or a==c) and b<0): continue
            h+=1
    return h

checks1=checks3=0
known={5:1,13:11,17:39,29:68,37:230,41:1441,53:256}
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    Q={i*i%p for i in range(1,p)}
    def chi(i):
        return (1 if i%p in Q else -1) if i%p else 0
    u=[chi(i) for i in range(n+1)]
    A=[[chi(j+k+1) for k in range(n+1)]for j in range(n+1)]
    def evaluate(x,y,z,w,truncate=True):
        lo=int(truncate)
        return det([[A[j][k]+x+u[j]*y+u[k]*z+u[j]*u[k]*w
            for k in range(lo,n+1)] for j in range(lo,n+1)])
    pts=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),
         (0,0,0,1),(0,1,1,0),(1,0,0,1),(3,-2,4,5)]
    if p%4==1:
        D=evaluate(0,0,0,0,False)
        E=evaluate(1,0,0,0,False)-D
        K=chi(2)*2**n
        a,b=F(-D,K),F(E,p*K)
        assert a>0 and b>0 and a*a-p*b*b==-1
        d=F(p*(p-1),4)*b-F(p-3,2)*a-1
        assert d>0 and d.denominator==1
        if p in known: assert d==known[p]
        for x,y,z,w in pts:
            w=0
            assert evaluate(x,y,z,w)==F(K,2)*((p*b-2*a)*x+
               2*(d+b-a)*y*z+(2*b-a-1)*(y+z+1)+1),(p,x,y,z)
        checks1+=1
    else:
        h=h_imag(p)
        assert h%2==1
        s=(-1)**((h-1)//2)
        for x,y,z,w in pts:
            assert evaluate(x,y,z,w)==2**(n-1)*((1-s)*(y+z+2*(y*z-w*x))+
              (p-3)*(y*z-w*x+F(w,2))-2*x+1),(p,x,y,z,w)
        checks3+=1
print(checks1,checks3,'primes through 149; all exact checks passed')
```
