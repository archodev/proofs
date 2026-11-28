# A Jacobi determinant counterexample at N=5469

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S5).

**Verified scope:** Refutes the remaining N≡9 mod 60, N>69 clause of C5.6(ii); exact determinant residue 2912 and Jacobi symbol −1 rather than 0.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/157/embedded-01.py)

---

# Exact counterexample to the remaining clause of Sun Conjecture 5.6(ii)

**Resolved by refutation.** [Zhi-Wei Sun, arXiv:2405.03626v8, Conjecture 5.6(ii) in §5](https://arxiv.org/html/2405.03626v8#S5) predicts Jacobi({5,5}_N/N)=0 for odd N≡9 mod 60 with N>69. Here {5,5}_N is the determinant of the matrix with entries Jacobi((j²+5jk+5k²)/N), restricted to 2≤j,k≤N−2. Take
  N=5469=3·1823=60·91+9.
Exact modular values are
  {5,5}_5469 ≡ 2 (mod 3),     {5,5}_5469 ≡ 1089=33² (mod 1823).
Thus the Jacobi symbol is (2/3)(1089/1823)=−1, not zero. The proof below reduces the order-5466 determinant to two local computations and a three-coordinate complementary minor, with a standalone integer Python replay.

## 1. Chinese remainder and the complementary minor

For any prime r let B_r=[χ_r(j²+5jk+5k²)] on all j,k∈F_r. The full N-square Jacobi matrix is simultaneously permuted by the CRT into B_3 ⊗ B_p where p=1823, prime by trial division. The three deleted indices 0,1,−1 correspond exactly to (0,0),(1,1),(2,p−1). In both fields F_3 and F_p the first factor is invertible, with
  B_3=[[0,−1,−1],[1,−1,1],[1,1,−1]],     det B_3=−4,
  4 B_3^(-1)=[[0,2,2],[−2,−1,1],[−2,1,−1]].
Let d,e be the diagonal and off-diagonal entries, respectively, of B_p^(-1) on the two indexes ±1; simultaneous sign reversal of B_p shows the two diagonal entries equal and two off-diagonal entries equal. In both fields its inverse entries from 0 to ±1 equal u, those back equal v, with uv=−1, and its (0,0) entry is zero, as shown below. Therefore the inverse matrix of the tensor product, restricted to the three deleted indices, is
  (1/4) [[0,2u,2u],[−2v,−d,e],[−2v,e,−d]],
whose determinant is −uv(d+e)/8=(d+e)/8. The principal complementary-minor formula thus gives
  {5,5}_N = (−4)^p (det B_p)^3 (d+e)/8                       (1)
in whichever field both factors are invertible.

## 2. Calculation modulo 3

Take the primitive root g=5 modulo p, verified by checking all p−1 powers distinct, and set m=p−1=1822, so m≡1 in F_3. Write L=χ_p(5)=−1. On nonzero indices the matrix B_p is the circulant with function f(t)=χ_p(1+5t+5t²), t=k/j. Its row and column sum is zero. This follows either by the standard quadratic-character sum (leading coefficient 5 gives full sum −L=1, and f(0)=1), or by the exact finite sum in the replay.

The decomposition into the index 0, the constant vector on nonzero indexes, and the zero-sum subspace of the nonzero indexes is valid as m≠0 in F_3. On the first two components the matrix is [[0,Lm],[1,0]], of determinant −Lm=1 in F_3. Its inverse gives (0,0)=0, u=1/m=1 and v=1/(Lm)=−1 at the entries between index 0 and any nonzero index. On the zero-sum subspace invert the circulant. Equivalently invert
  F(Z)=Σ_{j=0}^{m−1}(f(g^j)+1/m)Z^j
in F_3[Z]/(Z^m−1), then subtract the projection J/m. If G is the inverse polynomial, the entries d=G_0−1/m and e=G_(m/2)−1/m follow because ±1 are separated by exponent m/2 and both offsets are insensitive to the direction of the convolution. Euclidean inversion yields G_0=2 and G_(m/2)=1, hence (d,e)=(1,0) and d+e=1. The replay verifies the resulting inverse polynomial by a separate cyclic-convolution multiplication, so invertibility is certified. The circulant determinant is Res(Z^m−1,F)=2, via the exact Euclidean resultant; the scalar two-dimensional block has determinant 1, so det B_p=2 in F_3. Independent bit-packed Gaussian elimination directly on the original 1823-square B_p modulo 3 also gave determinant 2 and inverse restricted to {0,1,−1} equal to [[0,1,1],[2,1,0],[2,0,1]]. Substitution in (1) gives {5,5}_N=2 in F_3.

## 3. Calculation modulo 1823

Write h=(p−1)/2=911, and set (X²+5X+5)^h=Σ_{j=0}^{p−1}a_jX^j in F_p[X]. Euler's criterion (including zeros) gives B_p=V diag(a_j) R V^T, where V_{kj}=k^j for k,j=0,...,p−1 (k^0=1), and R reverses coordinates j↦p−1−j. The Vandermonde V is nonsingular, and the replay gives all a_j nonzero: it checks the short recurrence from (X²+5X+5)F'=h(2X+5)F against direct repeated polynomial multiplication. Thus B_p is invertible.

The columns of V^(-1) are the coefficients of the Lagrange polynomials ℓ_s(X)=1−(X−s)^(p−1). At s=0,1,−1 these are
  ℓ_0=1−X^(p−1),  ℓ_1=−Σ_{j=1}^{p−1}X^j,
  ℓ_(-1)=−Σ_{j=1}^{p−1}(-1)^j X^j.
Because a_0=χ_p(5)=−1 and a_(p−1)=1, the inverse V^(-T) R diag(1/a_j) V^(-1) has (0,0)=0, u=−1 and v=1. Its two entries d,e at ±1 satisfy
  d+e=2 Σ_{2≤j≤p−3, j even} 1/a_j = 2·1662 ≡1501 (mod 1823).
Everything here is a calculation in F_p; the exterior excluded coefficients j=0,p−1 contribute zero to d+e because one Lagrange vector is evaluated at ±1. The full determinant is det(R)·(∏_{j=1}^{p−1}j!)²·∏_j a_j =697 (mod 1823), since det(R)=(-1)^h. The complementary determinant is 1501/8=1327 modulo 1823, and (1) gives exactly 1089.

## 4. Scope and priority

Sun reports tests for odd N<2000; 5469 is outside that range. [Li–Yan, arXiv:2608.08509, Theorem 1.1(f) and Remark 1.2](https://arxiv.org/html/2608.08509) settle the original clauses N≡11,19 mod20, which this example does not touch. Their paper and [published version DOI 10.1016/j.ffa.2026.102946](https://www.sciencedirect.com/science/article/pii/S1071579726001577) explicitly mark their C5.6(ii) scope as partial. Exact source, residue clause, matrix, and witness queries (including catalog names) did not find a prior proof or counterexample for the remaining branch. No claim is made that 5469 is the smallest counterexample.

The finite result does not require any asymptotic or genericity conjecture. The replay uses only Python's standard library and exact integer modular arithmetic. Expected output:
  3 local determinant 2 inverse complement 2 truncated determinant 2
  1823 local determinant 697 inverse complement 1327 truncated determinant 1089
  Jacobi symbol -1 values [2, 1089] mod 3 and 1823

```python
from math import isqrt
p=1823
N=3*p
assert p>3 and all(p%d for d in range(2,isqrt(p)+1))
assert N%60==9 and N>69
m=p-1
half=m//2
squares={j*j%p for j in range(1,p)}
def chi(j):
    j%=p
    return 0 if not j else 1 if j in squares else -1
assert chi(5)==-1

# A dense polynomial modulo 3 is stored by increasing power.
def trim(a):
    while a and not a[-1]: a.pop()
    return a
def div(a,b):
    a=a[:]
    if len(a)<len(b): return [],a
    q=[0]*(len(a)-len(b)+1)
    for i in range(len(q)-1,-1,-1):
        t=a[i+len(b)-1]*b[-1]%3
        if t:
            q[i]=t
            for j,v in enumerate(b): a[i+j]=(a[i+j]-t*v)%3
    return trim(q),trim(a)
def minus_product(a,b,c):
    r=a+[0]*max(0,len(b)+len(c)-1-len(a))
    for i,u in enumerate(b):
        if u:
            for j,v in enumerate(c): r[i+j]=(r[i+j]-u*v)%3
    return trim(r)
def inverse_mod(a,b):
    r,s,t,u=b,a,[],[1]
    while s:
        q,rem=div(r,s)
        r,s,t,u=s,rem,u,minus_product(t,q,u)
    assert len(r)==1
    return [(x*r[0])%3 for x in t]+[0]*(len(b)-1-len(t))
def resultant(a,b):
    value=1
    while len(b)>1:
        _,r=div(a,b)
        if not r: return 0
        da,db,dr=len(a)-1,len(b)-1,len(r)-1
        value=value*pow(2,da*db,3)*pow(b[-1],da-dr,3)%3
        a,b=b,r
    return value*pow(b[0],len(a)-1,3)%3

# Full B_p modulo 3: the zero-coordinate and constant component
# have block [[0, -m],[1,0]]. The mean-zero multiplicative
# circulant is inverted using f+J/m, whose constant eigenvalue is 1.
g=5
powers=[pow(g,j,p) for j in range(m)]
assert len(set(powers))==m
assert sum(chi(1+5*j+5*j*j) for j in powers)==0
assert m%3==1
F=trim([(chi(1+5*j+5*j*j)+1)%3 for j in powers])
M=[2]+[0]*(m-1)+[1]
G=inverse_mod(F,M)
# Check the full inverse certificate by independent cyclic convolution.
check=[0]*m
for j,u in enumerate(F):
    if u:
        for k,v in enumerate(G): check[(j+k)%m]=(check[(j+k)%m]+u*v)%3
assert check==[1]+[0]*(m-1)
diag3=(G[0]-1)%3
off3=(G[half]-1)%3
sum3=(diag3+off3)%3
det_B3=resultant(M,F)  # the scalar 2x2 block has det m=1 mod 3
assert sum3==1 and det_B3

# Full B_p modulo p: monomial coefficient antidiagonal.
a=[chi(5)%p]
for j in range(m):
    am=a[j-1] if j else 0
    a.append((5*(half-j)*a[j]+(2*half-j+1)*am)*pow(5*(j+1),-1,p)%p)
assert all(a) and a[-1]==1
# Independently replay the coefficients by m/2 direct quadratic products.
cs=[1]
for _ in range(half):
    new=[0]*(len(cs)+2)
    for j,x in enumerate(cs):
        new[j]=(new[j]+5*x)%p
        new[j+1]=(new[j+1]+5*x)%p
        new[j+2]=(new[j+2]+x)%p
    cs=new
assert cs==a
sum_recip=sum(pow(a[j],-1,p) for j in range(2,m,2))%p
assert sum_recip==1662
sump=(2*sum_recip)%p
vand,fac=1,1
for j in range(1,p):
    fac=fac*j%p
    vand=vand*fac%p
det_Bp=((-1)**half)*vand*vand%p
for x in a: det_Bp=det_Bp*x%p
assert det_Bp

# 4 A_3^{-1}=[[0,2,2],[-2,-1,1],[-2,1,-1]].
# The deleted CRT triple adjugate of A_3 otimes B_p has
# det = (diag+offdiag)/8 in both fields.
vals=[]
for ell,detB,ds in [(3,det_B3,sum3),(p,det_Bp,sump)]:
    full=pow(-4,p,ell)*pow(detB,3,ell)%ell
    cmp=ds*pow(8,-1,ell)%ell
    val=full*cmp%ell
    assert val
    vals.append(val)
    print(ell,'local determinant',detB,'inverse complement',cmp,'truncated determinant',val)
symbol=1
for ell,x in zip((3,p),vals):
    symbol *= 1 if pow(x,(ell-1)//2,ell)==1 else -1
print('Jacobi symbol',symbol,'values',vals,'mod 3 and',p)
```

An independent direct Gaussian elimination modulo 1823 on the original local 1823-square matrix additionally returned determinant 697 and inverse submatrix on {0,1,−1} equal to [[0,1822,1822],[1,921,580],[1,580,921]]. Here 921+580=1501, agreeing with the separate polynomial coefficient method above.
