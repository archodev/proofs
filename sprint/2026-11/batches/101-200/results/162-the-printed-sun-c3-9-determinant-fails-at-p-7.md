# The printed Sun C3.9 determinant fails at p=7

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S3).

**Verified scope:** Exact nontrivial counterexample −8 in place of 0 and corrected all-p≡3 identity as one bundle.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/162/embedded-01.py)

---

# Sun Conjecture 3.9: exact p=7 counterexample and corrected all-prime formula

**Resolution and scope.** [Zhi-Wei Sun, arXiv:2405.03626v8, Conjecture 3.9, equations (3.24)–(3.25)](https://arxiv.org/html/2405.03626v8#S3) concerns the mixed kernel χ(j+k)+χ(j−k), with update x+χ(j)y+χ(k)z+χ(jk)w, on 0≤j,k≤(p−3)/2. The p≡1 formula (3.24) holds (already claimed by Chen–Sun; see §5). The literal p≡3 formula (3.25) is false. For p=7 and x=y=w=0,z=1, the matrix and determinant are
  [[0,1,1],[2,2,−1],[2,1,2]],  determinant −8.
The printed right side is 0 for every choice of m_7. This counterexample needs no arithmetic lemma or computational assumption.

We also prove a corrected exact formula for every p≡3 mod4, p>3. Put n=(p−1)/2, h=h(−p), and
  S=Σ_{k=1}^n χ(k),   F=Σ_{k=1}^n χ(k)[χ(n−k)+χ(n+k)],
  m_p=(S+F)/2∈Z.                                             (A)
Then the true full polynomial is
  (−1)^((h+1)/2) p^((p−7)/4) [p x + 2m_p((y+2)z−wx)].         (B)
In particular, restricting to z=0 recovers the printed polynomial with exactly its envisaged m_p. All eight samples in Remark 3.7 agree with (A). This establishes the precise missing term, not merely the counterexample.

## 1. Setup, even character compression

Let v denote the all-ones column on the current interval, η_j=χ(j), n=(p−1)/2, and C the circular convolution with entries χ(i−j) on F_p. By the standard quadratic correlation, C^T=ρ C with ρ=χ(−1), C^2=ρ(pI−J_p), and C kills constants. Here J_p is all ones. The diagonal of CC^T is p−1; off-diagonal entries are −1 by the substitution (k+i)/(k+j) omitting its pole. For the even-coordinate domain indexed 0,...,n, the compressed convolution has rows
  T_{j0}=χ(j),   T_{jk}=χ(j−k)+χ(j+k) for k>0.
Let ω=(1,2,...,2)^T and D=diag(2,1,...,1); then right multiplication by D restores the literal mixed kernel M=T D, including the doubled first column. In particular (M e_0=2η). The C3.9 kernel H is the principal deletion of index n in M, on 0,...,n−1.

## 2. Check the p≡1 formula independently by one complement

Here C preserves even functions. The restriction T satisfies T²=pI−vω^T, Tv=0, and ω^TT=0. The nonconstant even Fourier basis is cos(2πkj/p), 1≤k≤n, with eigenvalues τχ(k) for τ=√p since χ is even; exactly n/2 have each sign. It follows that
  det(M+xvv^T)=det(T+(x/2)vω^T) det D=xp(−p)^(n/2)
             =L x p^(n/2+1),  L=χ(2).
For x≠0 the inverse is
  (M+xvv^T)^(-1)=D^(-1)T/p+ωω^T/(xp²),
from the square identity and D^(-1)v=ω/2. Its (n,n) entry is 1/p+4/(xp²), since χ(2n)=χ(−1)=1. Jacobi's complementary-minor identity gives det(H+xvv^T)=L p^(n/2−1)(p x+4).

Now H is symmetric, invertible, and η is half its first column and half its first row; η_0=0. Thus the contractions of H^(-1) with the two columns (v,η) form [[E/d,1/2],[1/2,0]], where d=det H and E=[x]det(H+xvv^T). Apply the rank-two determinant lemma with parameter matrix [[x,z],[y,w]]. The result is exactly
  L p^((p−5)/4) [p x −w x+(y+2)(z+2)],
which is (3.24).

## 3. The p≡3 lower block and two row cofactors

Now T is the compression of an even-to-odd map, with row 0 zero. Define A on 0,...,n by replacing row 0 of T by ω^T. With W=diag(ω) and diagonal G=diag(p,p/2,...,p/2), we have
  A W^(-1) A^T=G.
Indeed ω^TW^(-1)ω=p, and the cross terms with row 0 are zero because the character convolution annihilates constants. For positive j,k the inner product is half the full circular sum
  Σ_{r∈F_p} χ(j−r)[χ(k−r)+χ(k+r)].
This is p δ_{j,k} before dividing by two, by the standard same-sign correlation and the opposite-sign correlation ρ(p δ_{j,−k}−1), with ρ=−1 and (-k) outside the positive range. Thus A is invertible and A^(-1)=W^(-1)A^T G^(-1). Let B be A D with row 0 divided by two. Its row 0 is v^T, its other rows are the raw kernel, det B=det A and
  B^(-1)=A^T/p,
since D^(-1)W^(-1)=I/2 and division of row 0 cancels the remaining factor two there.

Define E=[x]det(H+xvv^T) and Z=[z]det(H+zvη^T). The matrix H has zero row 0; subtracting its perturbed row 0 from all other rows shows that E and Z are respectively the determinants formed by patching that row with v^T and with η^T. The first is the principal minor of B deleting n. Because (B^(-1))_{nn}=T_nn/p=χ(2n)/p=−1/p, it is
  E=−det A/p.
To get Z, apply the same deleted-n cofactor to B+t e_0η^T on the full index range, then read its linear coefficient. The determinant lemma and rank-one inverse formula yield
  Z=det A[(B^(-1))_{nn}(η^TB^(-1)e_0)
           −(B^(-1))_{n0}(η^TB^(-1)e_n)].
In terms of (A), the latter three contractions are 2S/p, 2/p, F/p. Hence
  Z=−2 det A (S+F)/p² = 2E(S+F)/p.                           (C)

For completeness, the full four variables reduce to E and Z without any inverse of H itself. Its first column is 2η and η_0=0. Put r=(yv+wη)/2 and u=xv+zη, now on the truncated range. The matrix is H(I+e_0 r^T)+v u^T. Factor out I+e_0 r^T on the right for generic y, using its determinant 1+y/2 and its inverse I−e_0r^T/(1+y/2). This leaves H plus a rank-one row-vector update with effective parameters x−x(y/2)/(1+y/2), z−x(w/2)/(1+y/2). The determinant of H+v(x' v^T+z'η^T) is E x'+Z z' by rank-one linearity and det H=0. Multiplication by 1+y/2 gives
  E x+Z[(1+y/2)z−wx/2]
identically as a polynomial, hence also at y=−2. This proves the sign and factor relationship among all three mixed coefficients.

## 4. Exact sign and integrality

From the weighted orthogonality in §3 and det W=2^n, we get |det A|=p^((n+1)/2). To compute the sign, write θ_j=2πj/p and use the even cosine basis with columns 1 and cos(kθ_j), 1≤k≤n, on j=0,...,n. Its determinant has sign (−1)^(n(n+1)/2): the x_j=cos θ_j are strictly decreasing, and cos(kθ_j)=T_k(x_j) for Chebyshev polynomials of positive leading coefficients. The image under A of this basis has a positive top-left entry p, no cross terms, and lower block
  √p sin(kθ_j) χ(k),     1≤j,k≤n,
because the full convolution maps cos to +√p χ(k) sin when τ=i√p and ρ=−1. The sine matrix determinant has sign (−1)^(n(n−1)/2), since sin(kθ_j)=sin θ_j U_(k−1)(x_j), each sin θ_j>0, and the second-kind Chebyshev leading coefficients are positive. Taking the sign ratio gives
  sign(det A)=(−1)^n ∏_{k=1}^n χ(k)=−∏_{k=1}^n χ(k).

[The Dirichlet half-excess formula, also quoted in Chen–Sun equation (1.9)](https://arxiv.org/html/2409.08213v4), gives S=(2−L)h. One can derive it directly from the weighted class-number formula Σ_{k=1}^{p−1}kχ(k)=−ph by substituting k↦[2k]_p and pairing upper and lower halves under negation. Since n is odd this also implies h odd. Now ∏χ(k)=(-1)^((n−(2−L)h)/2). If p≡7 mod8 then n≡3 mod4 and L=1; if p≡3 mod8 then n≡1 mod4 and L=−1. In either case sign(det A)=(-1)^((h−1)/2). Thus E=(−1)^((h+1)/2) p^((p−3)/4).

Finally S+F is even: for k<n in (A), the summand χ(k)(1+χ(n−k)+χ(n+k)) is odd, and there are n−1 even many such terms. At k=n the bracket is 1+0+χ(−1)=0. Hence m_p in (A) is integral. Substituting E and (C) into the polynomial of §3 gives exactly (B).

## 5. Priority and exact replay

[Chen–Sun arXiv:2409.08213v4](https://arxiv.org/html/2409.08213v4), final paragraph of §1 immediately before §2, explicitly credits a proof of C3.9 only for the p≡1 mod4 residue class. That branch is therefore prior, independent of our direct replay. Their main mixed determinant theorems are for the interval 1,...,n rather than 0,...,n−1 and do not treat m_p or the p≡3 equation (3.25). Targeted exact queries by arXiv, equation and conjecture numbers, p=7 counterexample, matrix and coefficient, including Halmos/MathDB/TruReTuring/Diderot, did not surface a prior counterexample or a corrected full p≡3 identity. The stated claim here concerns literal arXiv v8. Even if the author's intended calculation set z=0, that restriction was not in (3.25), and the complete corrected formula above also evaluates all terms.

The following exact Bareiss replay verifies the prior p≡1 and corrected p≡3 formulas for all independent coefficients for all 33 eligible primes through 149, all eight printed m_p sample values, and the literal p=7 refutation.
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

pts=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),
     (0,0,0,1),(1,0,0,1),(0,1,1,0),(2,-1,3,4)]
samples={7:2,11:1,19:-3,23:-1,31:3,43:1,47:0,59:8}
count=0
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    QR={i*i%p for i in range(1,p)}
    def chi(i):
        return (1 if i%p in QR else -1) if i%p else 0
    L=chi(2)
    def evaluate(x,y,z,w):
        return det([[x+chi(j+k)+chi(j-k)+chi(j)*y+chi(k)*z+chi(j*k)*w
                     for k in range(n)] for j in range(n)])
    if p%4==1:
        for x,y,z,w in pts:
            rhs=L*p**((p-5)//4)*(p*x-w*x+(y+2)*(z+2))
            assert evaluate(x,y,z,w)==rhs,(p,x,y,z,w)
    else:
        h=h_imag(p)
        S=sum(chi(j) for j in range(1,n+1))
        F=sum(chi(j)*(chi(n-j)+chi(n+j)) for j in range(1,n+1))
        assert S==(2-L)*h and (S+F)%2==0
        mp=(S+F)//2
        if p in samples: assert mp==samples[p]
        sign=(-1)**((h+1)//2)
        for x,y,z,w in pts:
            rhs=sign*p**((p-7)//4)*(p*x+2*mp*((y+2)*z-x*w))
            assert evaluate(x,y,z,w)==rhs,(p,x,y,z,w)
        if p==7: assert evaluate(0,0,1,0)==-8
    count+=1
print(count,'primes through 149; both exact formulas and all m_p samples passed')
```
