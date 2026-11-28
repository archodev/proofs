# Sun C4.9 opposite-end truncation of shifted differences

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S4).

**Verified scope:** Full four-variable identity in both prime residue classes, with the different opposite-end coefficient.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/155/embedded-01.py)

---

# Full proof of Zhi-Wei Sun Conjecture 4.9

**Exact target and scope.** [Sun, arXiv:2405.03626v8, Conjecture 4.9, equations (4.21)–(4.22)](https://arxiv.org/html/2405.03626v8#S4) concerns the determinant with entries x+χ(j−k+1)+χ(j)y+χ(k)z+χ(jk)w on 1≤j,k≤n=(p−1)/2, p>3. The derivation below proves both residue classes for all four parameters. The index change from C4.8 leaves the bare shifted kernel unchanged, but changes the χ(k) vector; the previously uncomputed coefficient is a genuine one-row displacement computation, not a consequence of the scalar family. We reuse the complementary transfer of C4.7 when convenient, and evaluate a different boundary. No exact earlier result surfaced.

## 1. Complementary transfer and the missing boundary

Write ρ=χ(−1)=(-1)^n, L=χ(2). Vectors v and η are respectively all ones and (χ(j)) on the current interval. Put S=[χ(j−k+1)] on 0,...,n, H=[χ(j−k+1)] on 0,...,n−1, and O=[χ(j−k+1)] on the target 1,...,n. Thus H and O are numerically the same, but their χ-coordinate vectors are different. Write d_H=det H, e_H=[x]det(H+xvv^T), and
  f_S=v^T adj(S) e_(n−1).
Here e_(n−1) uses the 0,...,n ordering in S.

On F_p let T=[χ(i−j+1)], J=vv^T. Quadratic character correlation gives TT^T=pI−J, Tv=T^Tv=0. The p-dimensional circulant with shift removed has nonzero eigenvalues ±τ, n of each sign, for τ=Σχ(j)ζ^j, τ²=ρp; the shift is a cyclic row permutation with determinant +1 fixing v. Thus det(T+xJ)=xp^(n+1) and its inverse is T^T/p+J/(xp²). Also η=T e_1 and Tη=ρ(p e_(-1)−v), by the same character correlation for the circular convolution. Sherman–Morrison, using η^T v=0, gives
  det(T+xJ+zvη^T)=x p^(n+1),
  (T+xJ+zvη^T)^(-1)=T^T/p+J/(xp²)−ρ z v(e_(-1)^T−v^T/p)/(xp).
In Jacobi's principal complementary-minor identity take I={1,...,n} and list the complement in cyclic order n+1,...,p−1,0. Translation gives S there, and e_(-1) sits at index n−1 (second to last). Transposing the inverse minor and extracting factors gives
  det(O+xvv^T+zvη^T)
  =x det(S+[(1+ρ z)/(xp)]vv^T−(ρ z/x)e_(n−1)v^T).
The determinant inside is affine in both coefficients jointly, because both updates have right vector v. The same complement calculation at I={0,...,n}, setting z=0, gives det(S+xvv^T)=e_H+p d_H x. Hence
  det(O+xvv^T+zvη^T)=d_H+e_H x+ρ(d_H−f_S)z.                 (1)
All identities extend to every x polynomially.

Take C=[χ(j−k)] on 0,...,n, D=det C, W=C^(-1), and δ=v^T W. The known Chapman–Vsemirnov result gives D≠0. Put q_k=χ(n+1−k) for 0≤k≤n, and define the row r=q^TW. In C replace row 0 by q^T, then cycle the first row to the end. The result is S. The row-replacement matrix E has first row r, other rows those of the identity, so det S=ρ D r_0; its inverse is E^(-1)=I−e_0(r−e_0^T)/r_0. Index n−1 in S was index n before cycling. Therefore
  f_S=ρ D(r_0 δ_n−r_n δ_0).                                (2)
Below we prove the new extrapolation identities
  r_n−r_0=n (p≡1 mod 4),   r_n=−n (p≡3 mod 4).               (3)

## 2. A one-row extension of Vsemirnov's factorization

Here is the full algebra behind (3), including the correction for the row just outside the interpolation interval. Let ζ=exp(2πi/p), x_i=ζ^(2i), and a_i=χ(i)ζ^i for i≥1, a_0=1. Define X=∏_{i=0}^n x_i, Δ=∏_{i=0}^n a_i, so X=Δ². Set
  g(Z)=∏_{i=0}^n(Z−x_i),  V_{ji}=x_i^j=x_j^i,
  D_V=diag(1/g'(x_i)),  G=diag(a_i),  b_i=x_i^(-1)−1.
Use the orientation C'=C^T=ρC. The [Vsemirnov factorization, Theorem 2 and Remark 1](https://www.impan.pl/shop/publication/transaction/download/product/82817) is C'=λ V D_V U D_V V with λ=ρLτ X. Its matrix K=GUG has off-diagonal entries
  K_{ij}=(a_j+ρ a_i)/(1+ρ a_i a_j),
and this formula also holds on the diagonal away from 0. At (0,0) the matrix K has entry 0; in the skew case take all diagonal entries 0. It is invertible as C' is. We recall and extend the double-sum calculation, rather than assuming the factorization valid past its natural range.

For i,j≥1 its U entries can be written
  U_{ij}=χ(i)(ζ^(-3i)−ζ^(-i))/(x_i^(-1)−x_j)
            +ρχ(j)(ζ^(-3j)−ζ^(-j))/(x_j^(-1)−x_i).
This comes by multiplying numerator and denominator of
  (χ(i)ζ^(-j−2i)+ρχ(j)ζ^(-2j−i))/(ζ^(-i−j)+ρχ(i)χ(j))
by ζ^(-i−j)−ρχ(i)χ(j). At the zero index, U_00=0, U_i0=χ(i)ζ^(-i), U_0i=ρχ(i)ζ^(-i). Let d_i=χ(i)(ζ^(-3i)−ζ^(-i))/g'(x_i) for i>0 and d_0=0.

For j≤n the partial fractions
  Z^j/g(Z)=Σ_{i=0}^n x_i^j/[g'(x_i)(Z−x_i)]
have no polynomial part; for power j=n+1 there is an extra constant 1 on the right when writing Z^(n+1)/g(Z). In the entry with exponents i,j of the double sum V D_V U D_V V, collect the first term of U by summing over its second node, and the second term by summing over its first node. Each is a partial fraction evaluated at the reciprocal of the fixed node. The missing index 0 agrees exactly with U_i0 or U_0i because
  (ζ^(-3i)−ζ^(-i))/(x_i^(-1)−1)=ζ^(-i).
The main sum from those two fractions is
  Σ_{k=1}^n [d_k/g(x_k^(-1))] (x_k^(i−j)+ρ x_k^(j−i)).
Indeed the classes x_0,...,x_n,x_1^(-1),...,x_n^(-1) exhaust the pth roots, and their product identity implies
  g'(x_k)g(x_k^(-1))=(-1)^(n+1)Xp x_k^(-n−2)(x_k−1).
To see this, write g(x_k^(-1)) as (-1)^(n+1)X x_k^(-n−1)(x_k−1)∏_{l=1}^n(x_k−x_l^(-1)), and apply the derivative of Z^p−1 at x_k. Thus d_k/g(x_k^(-1))=ρχ(k)/(pX), and the main sum is χ(j−i)/λ by the Gauss sum over paired ±k. This recovers C' for ordinary i,j≤n. If i=n+1 and j≤n, only the second partial fraction is affected, contributing the additional term −ρ Σ d_k x_k^j. Consequently for the true outside row q'^T=(χ(k−n−1))_k=ρq^T and the extended Vandermonde row v_*^T=(x_i^(n+1))_i we have
  q'^T=λ v_*^T D_V U D_V V+λρ d^T V.

Multiply this equality by W'=(C')^(-1) and note q'^T W'=r. Since d^TD_V^(-1)G=b^T, it gives
  r=v_*^T V^(-1)+ρ b^T K^(-1)G D_V^(-1)V^(-1).
The first row on the right lists the coefficients of the interpolation remainder Z^(n+1)−g(Z), by symmetry of V. The last and first coefficient columns of G D_V^(-1)V^(-1) are respectively (a_i)_i and (ρX/a_i)_i, by the leading and constant coefficients of the normalized Lagrange polynomials. Writing a=(a_i)_i, a^(-1) entrywise, and S_x=Σ x_i, we get the promised exact reduction
  r_n=S_x+ρ b^T K^(-1)a,         r_0=ρX+X b^T K^(-1)a^(-1).       (4)

## 3. Evaluate (4) in the skew and symmetric cases

**p≡3 mod 4.** Use k(z)=((z−a_i)/(1−za_i))_i and P(z)=∏(z−a_i)/(1−za_i). The [two-point Schur-Pfaffian identity, arXiv:2606.22548v2, Lemma 4.1](https://arxiv.org/html/2606.22548v2#S4) gives
  k(z)^T K^(-1) k(0)=−z(Δ P(z)−1).
At infinity k(z)=−a^(-1)−b/z+O(z^(-2)), while k(0)=−a. Let θ_1=Σ(a_i^(-1)−a_i)=−τ, and θ_2=Σ(a_i^(-2)−a_i²)=1−2S_x because the nodes and reciprocal nodes together count all pth roots and an extra copy of 1. Since n+1 is even,
  ΔP(z)=1+θ_1/z+(θ_1²+θ_2)/(2z²)+O(z^(-3)).
The coefficient of z^(-1) yields b^T K^(-1)a=−(θ_1²+θ_2)/2=n+S_x (using τ²=−p). By (4), r_n=−n.

**p≡1 mod 4.** The Cauchy kernel changes to k(z)=((z+a_i)/(1+za_i))_i. Define
  F(z)=k(z)^T K^(-1)(a−Xa^(-1)),
  q_0(z)=∏_{i=1}^n(z−a_i),   Q_0(z)=∏_{i=1}^n(1+za_i).
For i>0 we have F(a_i)=a_i−X/a_i because k(a_i)^T is the corresponding row of K. The node-1 coordinate of k(z) is constantly 1. In particular k(1)=v and k(−1)=2e_0−v; the zeroth row of K is v^T−e_0^T. Hence F(1)−F(−1)=2(1−X).

The rational function F has denominator Q_0 and numerator degree ≤n. Therefore
  zQ_0(z)F(z)−(z²−X)Q_0(z)=q_0(z)(−Δ z²+Bz+Δ)
for some B: the left vanishes at each a_i, i>0, its leading coefficient is −Δ, and its constant at z=0 is X, while q_0(0)=Δ since n is even. At z=±1 the term (−Δz+Δ/z) vanishes after dividing by zQ_0. The boundary difference thus forces
  B[q_0(1)/Q_0(1)−q_0(−1)/Q_0(−1)]=0.
The bracket is nonzero: otherwise q_0/Q_0 would represent a nonzero function in the span of the k_i(z) that vanishes at all a_i for i>0 and has zero boundary difference, giving a nonzero kernel vector of K. This span is the whole space of numerators of degree at most n over Q_0, because k_0=1 and the other k_i have distinct simple poles at −1/a_i with nonzero residues (the a_i²=x_i are distinct and x_i≠1 for i>0). Thus B=0, and
  F(z)=z−X/z+Δ[q_0(z)/Q_0(z)](−z+1/z).
Now q_0/Q_0=Δ^(-1)(1+A_1/z+A_2/z²+O(z^(-3))) with
  A_1=−Σ_{i>0}(a_i+a_i^(-1))=−τ,
  A_2=(A_1²+Σ_{i>0}(a_i^(-2)−a_i²))/2=n+1−S_x.
These follow by expanding the log of ∏(1−a_i/z)/(1+a_i^(-1)/z), using χ(−1)=1 in the Gauss sum and τ²=p. Since k(z)=a^(-1)−b/z+O(z^(-2)), comparison at z^(-1) gives b^TK^(-1)(a−Xa^(-1))=X−1+A_2. Equation (4) gives r_n−r_0=S_x−1+A_2=n. This proves both identities (3).

## 4. Exact constants and all four variables

For p≡1 mod 4 write A=a'_p,B=b'_p, P=pB−A,Q=B−A using Sun's normalizations. The prior [Yang–Zhang, arXiv:2605.19517v3, Theorem 1.1](https://arxiv.org/html/2605.19517v3) on C4.8(i) says d_H=LQ, e_H=P, and z_H=[z]det(H+zvη^T)=d_H−L. That H is invertible is explicit in their theorem's inverse package. In C, H is the minor deleting row 0 and column n. On C, its right η is ρ times row 0, so
  C+zvη^T=(I+ρ z v e_0^T)C.
Therefore the adjacent cofactor z_H is ρd_H−D(Wv)_n by multiplying the inverse entry (n,0) by the determinant with the cofactor sign ρ. Consequently D(Wv)_n=L, and symmetry plus simultaneous index reversal of C give δ_n=δ_0=L/D. Then (2) and (3) give f_S=−Ln. The plus-residue det S=e_H=P is nonzero: if A=pB then the norm A²−pB²=p(p−1)B² is not ±1 since 2B≠0 is integral.

For p≡3 mod 4 write s=(-1)^((h(−p)−1)/2). We need the signed old endpoint data W_{n,0}=L and γ_n=(Wv)_n=s. From [arXiv:2606.22548v2, equations (3.2), (5.3), (5.5)](https://arxiv.org/html/2606.22548v2#S5), in orientation C'=C^T, W'_{0n}=−Δ²τ/λ and (W'v)_n=−Δ g'(1)/λ, with λ=−LτX, X=Δ². Thus W_{n,0}=W'_{0n}=L. The phase of g'(1)=∏_{i=1}^n(1−ζ^(2i)) is (−i)^n ζ^(n(n+1)/2), and its modulus is √p from the reciprocal pairing of the pth roots excluding 1. Taking τ=i√p and Δ=ζ^(n(n+1)/2)∏_{i=1}^nχ(i) gives γ_n=L(−1)^((n−1)/2)∏_{i=1}^nχ(i). The Dirichlet formula Σ_{j=1}^{p−1}jχ(j)=−p h(−p), followed by replacing j by its doubled residue, gives Σ_{j=1}^nχ(j)=(2−L)h(−p). Hence γ_n=s: the ratio is L(−1)^(n−(3−L)h(−p)/2)=1, since n,h(−p) are odd. Skew-symmetry and reversal now yield δ_n=−s and δ_0=s. With D=1, the adjacent cofactor gives d_H=−L. The x-derivative cofactor in C+xvv^T is ρD[(v^TWv)W_{n0}−γ_n δ_0]=1, so e_H=1. Therefore det S=1=ρ D r_0, i.e. r_0=−1, and (2) and (3) give f_S=−s(n+1).

In O on 1,...,n, the first column is η because χ(j−1+1)=χ(j), and its first entry is χ(1)=1. The rank-two determinant lemma therefore yields
  d_H(1+y+w)+e_Hx+z_O z+(e_H−z_O)(xw−yz),
  z_O=ρ(d_H−f_S),
from (1). Its four inverse contractions are E/D,Z/D,1,1 in the correct order, as O^(-1)η is the first basis vector. In p≡1 the triple (d_H,e_H,z_O)=(LQ,P,LQ+Ln), so expansion is precisely (4.21):
  L n((y+1)z−wx)+P((w+1)x−yz)+LQ(w(1−x)+(y+1)(z+1)).
In p≡3 the triple is (−L,1,L−s(n+1)), giving (4.22):
  (w+1)x−yz+L((y+1)(z−1)−w(x+1))+s(n+1)(wx−(y+1)z).
This finishes the full conjecture.

## 5. Exact priority and finite replay

The latest relevant source is Sun v8. Targeted exact queries by source, problem and formula number, both intervals and Legendre shift, plus Halmos, MathDB, TruReTuring and Diderot, did not find an earlier proof. [Yang–Zhang 2605.19517v3](https://arxiv.org/html/2605.19517v3) cover the p≡1 0,...,n−1 placement of the χ-vectors, not 1,...,n. [Yang–Yang–Zhang 2606.22548v2](https://arxiv.org/html/2606.22548v2) address unshifted C3.4, furnishing the skew resolvent and endpoint data used here, not the necessary row extrapolation. [Yang–Zhang 2605.19502v3](https://arxiv.org/html/2605.19502v3), despite listing a “Conjecture 4.9,” proves congruences and permanents in a different Sun source; its section 7 displays the incompatible Cauchy/Cayley kernels. This is not an exact prior. The new component is (3), not transmission of the old scalar data.

The exact test below passed all 33 primes from 5 through 149, 16 for p≡1 and 17 for p≡3, checking each independent coefficient directly at the target matrix. It reconstructs A,B from separate old unshifted determinants and h(−p) by reduced binary quadratic forms.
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
    def ev(x,y,z,w):
        return det([[x+chi(j-k+1)+chi(j)*y+chi(k)*z+chi(j)*chi(k)*w
                     for k in range(1,n+1)] for j in range(1,n+1)])
    if p%4==1:
        C=[[chi(j-k) for k in range(n+1)]for j in range(n+1)]
        A=-det(C)
        B=L*det([r[:-1] for r in C[:-1]])
        P=p*B-A
        Qb=B-A
        for x,y,z,w in pts:
            assert ev(x,y,z,w)==L*n*((y+1)*z-w*x)+P*((w+1)*x-y*z)+L*Qb*(w*(1-x)+(y+1)*(z+1)),(p,x,y,z,w)
        hits1+=1
    else:
        h=h_imag(p)
        ss=(-1)**((h-1)//2)
        for x,y,z,w in pts:
            assert ev(x,y,z,w)==(w+1)*x-y*z+L*((y+1)*(z-1)-w*(x+1))+ss*(n+1)*(w*x-(y+1)*z),(p,x,y,z,w)
        hits3+=1
print(hits1,hits3,'primes through 149; all C4.9 coefficient checks passed')
```
