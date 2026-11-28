# Sun C4.7 and C4.8(ii) shifted-difference Legendre determinants

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S4).

**Verified scope:** Exact full C4.7 at both prime residues and the independently derived truncated C4.8(ii), one bundle; exclude already known C4.8(i).

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/149/embedded-01.py)

---

# Full proof of Sun Conjecture 4.7 and remaining C4.8(ii)

**Exact targets.** [Zhi-Wei Sun, arXiv:2405.03626v8 §4](https://arxiv.org/html/2405.03626v8#S4) gives C4.7 as equations (4.17)–(4.18), for both prime residues and all four variables on 0,...,n, where n=(p−1)/2 and p>3. The kernel is χ(j−k+1). We prove it in full. The same signed cofactor calculation proves the previously unresolved p≡3 residue clause (4.20) of the distinct n-by-n C4.8; its p≡1 clause (4.19) is already Yang–Zhang's theorem and is used as prior, not counted again. We use citations exactly at the scalar or inverse facts needed.

Use ρ=χ(−1)=(-1)^n, L=χ(2), and η=[χ(j)] and v=1 on the relevant index interval. Let S be the full (n+1)-square shifted kernel and H the n-square shifted kernel on 0,...,n−1. Put
  d_H=det H, e_H=[x] det(H+xvv^T), z_H=[z]det(H+z vη^T),
  f_H=[r]det(H+r e_last v^T)=v^T adj(H)e_last.                     (1)

## 1. Complementary transfer including the mixed border

Use the p-square circulant T=[χ(i−j+1)] on F_p. The standard quadratic-character correlation gives TT^T=pI−J, and T v=T^T v=0; here J=vv^T. In particular the diagonal correlation is p−1, and for distinct shifts it is −1 by substituting (k+i)/(k+j) away from its pole. Also det(T+xJ)=x p^(n+1): when the shift +1 is removed, the nonconstant Fourier eigenvalues are the Gauss sum τ times ±1, with n of each sign. Their product is (−τ²)^n=p^n because τ²=ρp and (−ρ)^n=1. Reinstating the cyclic row shift has determinant sign +1 and fixes v. Hence, for x≠0,
  (T+xJ)^(-1)=T^T/p+J/(xp²).
On F_p let η=T e_1. Its coordinates are χ(i). Direct convolution gives Tη=ρ(p e_(-1)−v): in the convolution variable k, χ(i+1−k)=ρ χ(k−i−1), and the standard correlation applies. Consequently η^T(T+xJ)^(-1)=ρ(e_(-1)^T−v^T/p). The perturbation z vη^T leaves the full determinant equal to x p^(n+1), since (T+xJ)^(-1)v=v/(xp) and η^T v=0. Its inverse is
  (T+xJ+zvη^T)^(-1)=T^T/p+J/(xp²)−ρ z v(e_(-1)^T−v^T/p)/(xp).

Use the principal complementary-minor identity at I={0,...,n}. The complement J_0={n+1,...,p−1}, after translating both axes, gives the matrix H for the untransposed circulant, and e_(-1) restricts to its last coordinate. Transpose the inverse minor to obtain
  det(S+x vv^T+z vη^T)
   =xp det(H+[(1+ρz)/(xp)]vv^T−[(ρz)/x]e_last v^T)
   =e_H+p d_H x+ρ(e_H−p f_H)z.                                  (2)
Both updates in the smaller determinant share the right factor v^T, so it is affine in their coefficients. The last identity extends to all x polynomially.

## 2. Adjacent cofactor toolkit for H

Take the unshifted parent C=[χ(j−k)]_{0≤j,k≤n}. Then H is C after deleting row 0 and column n, in their original order. Write D=det C, W=C^(-1), γ=Wv, δ=v^TW, a=v^TWv, and b=W_{n,0}. The known Chapman–Vsemirnov evaluations give D≠0. Cofactor calculus gives
  d_H=ρDb,
  e_H=ρD(ab−γ_n δ_0),
  z_H=ρ d_H−D γ_n,
  f_H=ρD(b δ_n−W_{nn} δ_0).                                     (3)
To verify, the cofactor sign is (-1)^n=ρ. Apply Sherman–Morrison and the rank-one determinant lemma to C+x vv^T for e_H and to C+r e_n v^T for f_H, multiplying each inverse entry (n,0) by det of its updated matrix. For z_H, the correct right vector on the parent is η^T=ρ e_0^T C, because C's row 0 is ρχ(k). So
  C+zvη^T=(I+ρz v e_0^T)C,
whose inverse (n,0) entry, times its determinant, equals D[(1+ρz)b−ρzγ_n]. The same cofactor sign gives the stated z_H. These derivations are polynomial identities.

## 3. Evaluate H data for p≡1

Write A=a'_p, B=b'_p, with A+B√p=ε_p^{(2−L)h(p)}, and put P=pB−A, Q=B−A. From [Yang–Zhang, arXiv:2605.19517v3, Theorem 1.1 / Proposition 2.1](https://arxiv.org/html/2605.19517v3), the exact p≡1 C4.8(i) gives
  (d_H,e_H,z_H)=(LQ,P,LQ−L).
Then (3) with ρ=1 immediately gives D γ_n=L. Since C is symmetric and commutes with simultaneous index reversal, so does W, hence δ_n=δ_0=γ_n. By [Liu–Sun–Wang, arXiv:2408.07034, Theorem 1.1(i) or (1.7)](https://arxiv.org/html/2408.07034), the unshifted n-square principal minor deleting n is L B, so DW_{nn}=LB. Finally D=−A by [Vsemirnov's theorem, also stated in Sun (1.7)](https://arxiv.org/html/2405.03626v8#S1). Thus D(b−W_{nn})=LQ−LB=−LA=L D, and f_H=Dγ_n(b−W_{nn})=1. This is the third parameter needed for the full-size complement, not a previously assumed full shifted identity.

## 4. Evaluate H data for p≡3, including exact signs

The unshifted parent now has D=1 by Vsemirnov, is skew-symmetric, and changes sign under simultaneous index reversal. Thus a=0, W_{nn}=0, γ_0=−γ_n, δ_0=γ_n and δ_n=−γ_n.

We need the signs b=L and γ_n=s, where s=(-1)^((h(−p)−1)/2). Use the exact inverse formulas of [Yaoran Yang, Gaishi Yang and Yutong Zhang, arXiv:2606.22548v2, equations (3.2), (5.3), (5.5)](https://arxiv.org/html/2606.22548v2#S5), which are an input from their result on a different conjecture C3.4. Their kernel C' has the opposite orientation χ(k−j); if W'=(C')^(-1), then W'=−W=W^T. With ζ=e^(2πi/p), τ=i√p, λ=−Lτ ζ^(−(p+1)/4), T_χ=∏_{i=1}^n χ(i), D_ζ=T_χ ζ^(n(n+1)/2), and K_ζ=∏_{i=1}^n(1−ζ^(2i)), those formulas give
  W'_{0,n}=−D_ζ² τ/λ,    (W'v)_n=−K_ζ D_ζ/λ.
Because n(n+1)+(p+1)/4=p(p+1)/4, a multiple of p, the first equals L, and indeed b=W_{n,0}=W'_{0,n}=L. For the second, 1−ζ^(2i)=−2i exp(2πii/p)sin(2π i/p) and all these sines are positive. The classes ±2i exhaust the nonzero residues, so |K_ζ|=√p and K_ζ=(-i)^n ζ^(n(n+1)/2)√p. Consequently
  γ_n=−(W'v)_n=L T_χ (-1)^((n−1)/2).

For completeness, evaluate this sign. The classical Dirichlet formula is Σ_{r=1}^{p−1}rχ(r)=−p h(−p) for p>3 (see [a primary class-number treatment](https://www.aimsciences.org/article/doi/10.3934/era.2021065?viewType=HTML)). Substituting r↦[2r]_p and using χ(−r)=−χ(r) shows E=Σ_{r=1}^n χ(r)=(2−L)h(−p): indeed the weighted sum equals L times twice itself plus LpE. Therefore T_χ=(-1)^((n−(2−L)h(−p))/2). The class number is odd since E is a sum of n odd many signs; the ratio of γ_n to s is L(-1)^(n−(3−L)h(−p)/2)=1 for L=1 as well as L=−1. This proves the signs, not only their squares. Now (3) gives
  (d_H,e_H,z_H,f_H)=(−L,1,L−s,Ls).

## 5. Finish both exact statements

For either interval, the left column η equals the internal column k=1 of the shifted kernel, so if M is the kernel, M^(-1)η=e_1. For any such invertible M, if (D_M,E_M,Z_M) are its constant, x and z determinant coefficients under the ranks one considered above, the 2×2 matrix determinant lemma yields
  det[M+x+yχ(j)+zχ(k)+wχ(jk)]
    = D_M(1+y+w)+E_M x+Z_M z+(E_M−Z_M)(xw−yz).                  (4)
Indeed the Gram matrix of [v,η] with M^(-1) is [[E_M/D_M,1],[Z_M/D_M,1]]; the update matrix in those columns is [[x,z],[y,w]]. For S, the nonzero determinant is P in p≡1 and 1 in p≡3 by (2). To see P≠0, if A=pB then the norm A²−pB²=p(p−1)B² could not be ±1 since 2B is a nonzero integer. For H in p≡3, its determinant −L is nonzero as well.

By (2), for S in p≡1 we have (D_M,E_M,Z_M)=(P,pLQ,P−p). Substitution in (4) gives exactly Sun (4.17):
  P[w(1−x)+(y+1)(z+1)] + p[wx−(y+1)z+LQ((1+w)x−yz)].
For p≡3 the triple is (1,−pL,pLs−1) and substitution gives exactly (4.18):
  1−pLx+w+y+(pLs−1)z+[pL(1+s)−1](yz−wx).
Finally for H in p≡3, (−L,1,L−s) gives (4.20) exactly:
  x−L(w+y−z+1)−sz+(1+s−L)(wx−yz).
This is the residue clause not covered by Yang–Zhang's prior C4.8(i), so the two together now settle C4.8; no new claim for (4.19).

## 6. Exact priority and replay

Current primary version is Sun v8. Searches by exact source, problem and formula numbers, kernel, class-number sign, and Halmos/MathDB/TruReTuring/Diderot did not find an earlier assertion or proof of full C4.7 or C4.8's p≡3 clause. The similarly numbered [Yang–Zhang arXiv:2605.19502](https://arxiv.org/abs/2605.19502) means Sun's distinct congruence/permanent problems in another source; neither this full determinant nor the truncated exact p≡3 formula is addressed. [arXiv:2605.19517v3](https://arxiv.org/html/2605.19517v3) proves only p≡1 on the truncated interval. [arXiv:2606.22548v2](https://arxiv.org/html/2606.22548v2) explicitly proves C3.4 only; its endpoint formulas are sharpened by the class-number phase calculation here and transferred to these other kernels. [Liu–Sun–Wang arXiv:2408.07034](https://arxiv.org/html/2408.07034) is the unshifted (C3.2(ii)) evaluation, not a shifted result.

Exact Bareiss replay passed all 33 eligible primes through 149 (16 in p≡1, 17 in p≡3), for all independent coefficients of C4.7 and fresh C4.8(ii). The p≡1 check extracts A and B from independent *unshifted* determinants, not from either target. The p≡3 check independently counts the imaginary class number by listing reduced forms.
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

hits1=hits3=0
pts=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),
     (0,0,0,1),(1,0,0,1),(0,1,1,0),(2,-1,3,4)]
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    Q={i*i%p for i in range(1,p)}
    def chi(i):
        return (1 if i%p in Q else -1) if i%p else 0
    L=chi(2)
    def ev(hi,x,y,z,w):
        return det([[x+chi(j-k+1)+chi(j)*y+chi(k)*z+chi(j)*chi(k)*w
                     for k in range(hi+1)] for j in range(hi+1)])
    if p%4==1:
        C=[[chi(j-k) for k in range(n+1)]for j in range(n+1)]
        A=-det(C)
        B=L*det([r[:-1] for r in C[:-1]])
        P=p*B-A
        Qb=B-A
        for x,y,z,w in pts:
            assert ev(n,x,y,z,w)==P*(w*(1-x)+(y+1)*(z+1))+p*(w*x-(y+1)*z+L*Qb*((1+w)*x-y*z)),(p,x,y,z,w)
        hits1+=1
    else:
        h=h_imag(p)
        ss=(-1)**((h-1)//2)
        for x,y,z,w in pts:
            assert ev(n,x,y,z,w)==1-p*L*x+w+y+(p*L*ss-1)*z+(p*L*(1+ss)-1)*(y*z-w*x),(p,x,y,z,w)
            assert ev(n-1,x,y,z,w)==x-L*(w+y-z+1)-ss*z+(1+ss-L)*(w*x-y*z),(p,x,y,z,w)
        hits3+=1
print(hits1,hits3,'primes through 149; all C4.7 and C4.8(ii) coefficient checks passed')
```
