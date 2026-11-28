# Sun C3.3 second truncation of unshifted Legendre determinants

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S3).

**Verified scope:** Exact four-variable second-truncation identities, including the new p≡1 double-endpoint complement; credit the known p≡3 scalar clause.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/160/embedded-01.py)

---

# Full proof of Sun Conjecture 3.3, unshifted second truncation

**Exact result.** [Zhi-Wei Sun, arXiv:2405.03626v8, Conjecture 3.3, equation (3.7)](https://arxiv.org/html/2405.03626v8#S3) asks for the four-parameter determinant of x+χ(j−k)+χ(j)y+χ(k)z+χ(jk)w, with 0≤j,k≤(p−5)/2, for all primes p≥5. We prove both residue formulas. The p≡3 base determinant is explicitly in prior work on C3.4; its extension is the same quick rank-two reduction used for both clauses. The p≡1 calculation is a two-endpoint complementary-minor corollary of prior exact data from three different intervals, not another full evaluation of any of those inputs.

Let n=(p−1)/2, ρ=χ(−1)=(-1)^n, L=χ(2), let C=[χ(j−k)] on 0,...,n, and let C_0=[χ(j−k)] on 0,...,n−2, the target kernel. Put d=det C_0, E=[x]det(C_0+xvv^T) for v the all-ones vector. The scalar determinant remains identical if one uses the translate C[1,...,n−1], which is the principal submatrix of C deleting both endpoints 0,n. This choice of translate is useful because the inverse corner involves only the extreme entries.

## 1. The p≡1 complementary minor

Set A=a'_p and B=b'_p, i.e. A+B√p=ε_p^((2−L)h(p)) in Sun's normalization. Let D=det C, W=C^(-1), α=v^TWv. The following are prior:
* [Vsemirnov and Wang–Wu–Ni as recorded in Sun (1.7)](https://arxiv.org/html/2405.03626v8#S1) give det(C+xvv^T)=−A+LpBx, so D=−A and Dα=LpB.
* [Liu–Sun–Wang, arXiv:2408.07034, Theorem 1.1(i)/(1.7)](https://arxiv.org/html/2408.07034) give det C[0,...,n−1]=LB; hence D W_{nn}=LB.
* [Yang–Zhang, arXiv:2605.19517v3, Theorem 1.1](https://arxiv.org/html/2605.19517v3) for C4.8(i) give d_H=L(B−A) and z_H=L(B−A−1), upon restricting their four-parameter shifted n-square determinant to the constant and z terms.

For clarity, H=[χ(j−k+1)]_{0≤j,k≤n−1} is C after deleting row 0, column n. The sign of this cofactor is (-1)^n=1. Thus D W_{n0}=d_H=L(B−A). The z update on H is induced by C+z vη^T where η_k=χ(k) on the parent; here η^T is row 0 of C by χ(−1)=1. Then C+zvη^T=(I+zv e_0^T)C. Its adjugate entry (n,0) is D[(1+z)W_{n0}−z(Wv)_n] by the rank-one inverse identity, so
  z_H=d_H−D(Wv)_n.  Therefore D(Wv)_n=L.
C is symmetric and invariant under simultaneous index reversal, so its inverse has equal endpoint diagonals t=W_{00}=W_{nn}=LB/D, equal off-diagonals b=W_{0n}=W_{n0}=L(B−A)/D, and equal endpoint coordinates γ=(Wv)_0=(Wv)_n=L/D.

Use the principal complementary-minor identity on C+xvv^T and the endpoint block {0,n}. Its inverse on that block is
  [[t,b],[b,t]]−x γ²/(1+xα) [[1,1],[1,1]].
Multiplying its determinant by D(1+xα) gives the exact affine polynomial
  det(C_0+xvv^T)=D(t²−b²)+x[αD(t²−b²)−2Dγ²(t−b)].
The constant is D(t²−b²)=A−2B. Since t−b=LA/D=−L, the coefficient is
  E=(-LpB/A)(A−2B)−2L/A=L(2A−pB).
The last equality uses A²−pB²=−1; [Vsemirnov 2013, equation (4.9) and preceding text](https://www.impan.pl/shop/publication/transaction/download/product/82817) records the norm −1 and (2−L) is odd. The expressions initially use the generic invertible parameter and extend as polynomials. The basic D≠0 follows as a unit of norm ±1 in Q(√p) cannot have zero rational part.

For p≥13 in this residue class, A−2B is nonzero: equality would force (p−4)B²=1, contrary to 2B being a nonzero integer and p−4≥9. The exceptional p=5 is handled directly below.

## 2. The p≡3 scalar branch and its exact priority

[Yaoran Yang, Gaishi Yang and Yutong Zhang, arXiv:2606.22548v2, Proposition 2.2 Step 2](https://arxiv.org/html/2606.22548v2#S2) explicitly prove d=1 for the same size 0,...,n−2. Their kernel uses χ(k−j), but ρ=−1 and n−1 is even, so transposition/sign does not change the determinant. This is already the Chapman scalar conjecture cited in Sun Remark 3.3, and must not be credited as new. Their main four-parameter-free theorem C3.4 instead uses a further deletion 0,...,n−3 and a nonzero rank-one x coefficient by a different formula; it is not the full C3.3 statement.

Skew-symmetry of C_0 in even size gives det(C_0+xvv^T)=det(C_0−xvv^T), by transposing and pulling a factor −1 out of every row. Since the polynomial is affine, E=0. Thus the entire scalar x family in this branch is elementary from the prior constant.

## 3. Common four-variable reduction

Now use the literal 0,...,n−2 indexing of C_0, so η_j=χ(j) is exactly its first column and ρη^T its first row. In either invertible branch we have C_0^(-1)η=e_0, η^T C_0^(-1)=ρe_0^T, and η_0=0. Therefore the Gram matrix for columns [v,η] against C_0^(-1) is [[E/d,1],[ρ,0]]. By the rank-two determinant lemma with parameter matrix [[x,z],[y,w]], the full determinant is
  d[(1+y)(1+ρz)−ρ xw]+Ex.
This gives precisely
  L(2A−pB)x+(A−2B)[(1+y)(1+z)−wx]     if p≡1 mod4,
  wx+(1+y)(1−z)                       if p≡3 mod4.
For p=5 there is a single index 0, so the determinant is x. The parameters A=2,B=1 and L=−1 give x on the stated right as well (the unit is ((1+√5)/2)^3 and the real class number is 1; equivalently the tiny C and its principal minor give A,B by the known scalar formulas). This includes every prime in the problem.

## 4. Priority screen and independent finite check

Sun v8 remains the current original arXiv version. Exact source, problem number, range and coefficient searches including Halmos, MathDB, TruReTuring and Diderot did not find an earlier exact proof of the full two-residue (3.7). [Chapman's 2004 Corollary 3](https://www.impan.pl/shop/publication/transaction/download/product/83684) evaluates Hankel scalar families and is not the target; the p≡3 Chapman conjectural scalar deletion is indeed explicitly solved in the C3.4 paper as noted above. [Le Lan–Liu arXiv:2611.33667](https://arxiv.org/html/2611.33667v1) proves C3.2(i), an unshifted sum on the larger interval 0,...,n−1, and restates the p≡1 difference scalar of C3.2(ii) for that larger interval. Neither gives the p≡1 second-truncation expression here. [Yang–Zhang arXiv:2605.19517v3](https://arxiv.org/html/2605.19517v3) treats an adjacent rather than principal n-square minor, used intentionally as input.

The following exact Bareiss replay compares all independent coefficients against the original matrix in both residue classes for all 33 primes 5 through 149; it reconstructs A,B from unshifted larger known determinants, not from the target. The p≡3 branch is exact literature plus the direct uniform rank-two implication; the p≡1 complementary inference is the new part.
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

pts=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),
     (1,0,0,1),(0,1,1,0),(2,-1,3,4)]
count=0
for p in range(5,150):
    if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
    n=(p-1)//2
    QR={i*i%p for i in range(1,p)}
    def chi(i):
        return (1 if i%p in QR else -1) if i%p else 0
    L=chi(2)
    def evaluate(x,y,z,w):
        return det([[x+chi(j-k)+chi(j)*y+chi(k)*z+chi(j*k)*w
                     for k in range(n-1)] for j in range(n-1)])
    if p%4==1:
        C=[[chi(j-k) for k in range(n+1)]for j in range(n+1)]
        A=-det(C)
        B=L*det([r[:-1] for r in C[:-1]])
        assert A*A-p*B*B==-1
        for x,y,z,w in pts:
            assert evaluate(x,y,z,w)==L*(2*A-p*B)*x+(A-2*B)*((1+y)*(1+z)-w*x),(p,x,y,z,w)
    else:
        for x,y,z,w in pts:
            assert evaluate(x,y,z,w)==w*x+(1+y)*(1-z),(p,x,y,z,w)
    count+=1
print(count,'primes through 149; all C3.3 exact checks passed')
```
