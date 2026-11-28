# Sun C4.4 truncated shifted-minus-one determinant

**Primary source:** [Original problem](https://arxiv.org/html/2405.03626v8#S4).

**Verified scope:** Full four-parameter p≡3 identity (4.11), distinct from the untruncated formulas.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/141/embedded-01.py)

---

# Full proof of Sun's truncated shift-minus-one determinant, Conjecture 4.4

**Complete, separate from Conjecture 4.3.** [Sun, arXiv:2405.03626v8, equation (4.11), Conjecture 4.4](https://arxiv.org/html/2405.03626v8#S4) asks for all primes p>3 with p≡3 mod 4 and all x,y,z,w, with matrix indices 0≤j,k≤(p−3)/2. Put n=(p−1)/2 (odd), h=χ(2), where χ is the Legendre symbol with χ(0)=0. The desired determinant is
  2^(n−2)[(p(2−h)/2−4)x+(p/2−2−h)(1+y+z+w)
               +(p(h−1)/2+2−h)(yz−wx)].
We prove this exactly.

## 1. Complementation

For S=[χ(i+j)] on F_p, S²=pI−J, S·1=0, and tr S=0. Here J is all ones; the off-diagonal quadratic character correlation is −1 (apply the bijection k↦(k+i)/(k+j) off the one pole), and the diagonal is p−1. Therefore det(S+XJ)=Xp(−p)^n and (S+XJ)^(-1)=S/p+J/(Xp²). Define
  L_2(X)=det[X+χ(i+j)]_{2≤i,j≤n+1},
  F(t)=det[t+χ(i+j)]_{−1≤i,j≤n−1}.
Negating indices in the complement of {2,...,n+1} gives {−1,0,1,...,n−1}, and simultaneous row/column permutation introduces no sign. As χ(−1)=−1 and the complementary size n+1 is even, Jacobi's principal complementary-minor identity yields
  L_2(X)=Xp(−p)^n p^(−n−1)F(−1/(pX))=−X F(−1/(pX)).
Reversing both axes of the original shifted size-n interval (j→n+1−j, mapping into {2,...,n+1}) introduces the factor χ(−1)^n=−1. Thus
  det[x+χ(j+k−1)]_{0≤j,k≤n−1}=−L_2(−x)=−x F(1/(px)).       (A)
These rational-parameter computations are initially on x≠0; the final identity is polynomial.

## 2. Evaluate the bordered Hankel determinant F

Let ζ=exp(2πi/p), τ=Σ_{r∈F_p}χ(r)ζ^r, and let R,N denote the sets of pth roots ζ^r indexed by nonzero quadratic residues/nonresidues. The usual Gauss identities τ²=−p, Σ_R α=(−1+τ)/2, Σ_N α=(−1−τ)/2 follow from χ(−1)=−1 and |τ|²=p by the same character correlation. Define
  Q(Z)=∏_{α∈R}(Z−α),   P(Z)=∏_{α∈N}(Z−α),   A(Z)=(Z−1)Q(Z).
Both R and N have product 1 (multiplication by a nontrivial residue permutes their indices, forcing the sum of indices to be zero in F_p). Since N consists of the reciprocals of R, Q(1) is purely imaginary: P(1)=(-1)^n Q(1)=-Q(1). Also Q(1)P(1)=p, so Q(1)²=−p.

Use the square Vandermonde-type M=[α^i] for −1≤i≤n−1 and nodes α∈{1}∪R. Let d=1+τt. For all i,j in this interval,
  τ[t+χ(i+j)] = [M diag(d,2,...,2) M^T]_{ij} − p·1_{i+j=0}.
This follows from 1+2Σ_R α^s=τχ(s) for all nonzero classes s modulo p, and equals p for s=0. No other multiple of p occurs in these sums. The correction is of rank 3, supported on rows and columns −1,0,1, with 3×3 reversal matrix E.

We also have det(M)²=τ^(n+1). For clarity a self-contained proof of the needed squared Vandermonde: D_R=∏_{α<β in R}(α−β)² is Galois invariant, since quadratic residues permute R and a nonresidue exchanges R with N=R^(−1), whose squared Vandermonde is the same using ∏α=1. Each nonzero cyclotomic difference has field norm p, so |D_R|^(p−1)=p^(n(n−1)) and |D_R|=p^((n−1)/2). Its sign is (−1)^((n−1)/2), by writing each chord square as (−αβ) times a positive real and again using ∏α=1. Thus D_R=(−p)^((n−1)/2). Augmenting by node 1 multiplies the squared Vandermonde by Q(1)²=−p, and shifting the exponent rows down by one multiplies by (∏α)^(−2)=1. The claim follows from τ²=−p.

For α a node, let
  f_r(Z)=Σ_{j=0}^r A_{r−j} Z^j,  0≤r≤2,
where A_j=[Z^j]A. The row α component of M^(-1)e_{r−1} is −f_r(1/α)/A'(α): it is α times the x^r coefficient in the Lagrange polynomial A(x)/((x−α)A'(α)). For α=1 this component is Q_r/Q(1), since Σ_{j=0}^r A_j=−Q_r. If G denotes the 3×3 matrix of the restricted inverse of M diag(d,2,...,2) M^T on indices −1,0,1, we thus have
  pG_{r,s}= (1/2) Σ_{j=0}^4 [Z^j](f_r f_s) b_j
                    −(1/d−1/2) Q_r Q_s,                           (B)
where b_j=p Σ_{α∈{1}∪R} α^(−j)/A'(α)². The last term uses Q(1)²=−p and corrects the node-1 weight.

It remains to get five well-defined moments. Since A(Z)P(Z)=Z^p−1, for every node A'(α)P(α)=p/α, so b_j=Σ α^(1−j)P(α)/A'(α). Partial fractions of P/A express this as the Z^(−2), Z^(−1) coefficients at infinity (j=0,1), and minus the Z^(j−2) coefficient at zero (j=2,3,4). Write u=(−1+τ)/2, v=(−1−τ)/2 and u_2=(−1+hτ)/2, v_2=(−1−hτ)/2; the latter are the sums of squared roots in the two sets. Inversion of the nodes gives
  (Q_0,Q_1,Q_2)=(−1,v,−(v²−v_2)/2),
  (P_0,P_1,P_2)=(−1,u,−(u²−u_2)/2).
Then the five moments are
  (b_0,b_1,b_2,b_3,b_4)=(1+τ,1,1,1−τ,τ²/2−hτ/2−τ+1).
In detail b_0=1+Σ_R α−Σ_N α=1+τ and b_1=1 from leading terms. For j≥2, divide the above low coefficients by A_0=1, A_1=u, A_2=v−Q_2. The resulting coefficients of P/A are −1, τ−1, and −τ²/2+hτ/2+τ−1. These give b_2,b_3,b_4.

The matrix determinant lemma for the rank-three correction and det(M)²=τ^(n+1) now yield
  F(t)=2^n d det(I_3−p E G).
Substitute (B), d=1+τt, τ²=−p and simplify the 3×3 determinant to obtain
  F(t)/2^n = 1 − p(2−h)/8 − p(p−4−2h)t/8.                       (C)
The short exact replay below checks the last algebra identically, without numeric assumptions.

## 3. Finish all four parameters

By (A) and (C), for S0=[χ(j+k−1)]_{0≤j,k≤n−1},
  det(S0+xJ)=D+Ex,
  D=2^(n−2)(p/2−2−h),  E=2^(n−2)(p(2−h)/2−4).
The reuse of E for the scalar E here is separate from the 3×3 reversal matrix in §2. D≠0 since p is odd. Let u=(χ(j))_{j=0}^{n−1}. It is precisely column 1 of S0, so for columns V=[1,u], the Gram matrix V^T S0^(-1)V is [[E/D,1],[1,1]]. By multiplicativity of χ and the rank-2 determinant lemma, the general determinant equals
  D(1+y+z+w)+Ex+(E−D)(xw−yz).
Inserting D,E proves exactly the source's formula, including sign and both values of h.

## 4. Exact algebra replay

```python
import sympy as S
T,h,d,z,t=S.symbols("T h d z t")
p=-T*T
u,v=(-1+T)/2,(-1-T)/2
u2,v2=(-1+h*T)/2,(-1-h*T)/2
Q=[-1,v,-(v*v-v2)/2]
P=[-1,u,-(u*u-u2)/2]
A=[-Q[0],Q[0]-Q[1],Q[1]-Q[2]]
poly=lambda coeff:sum(c*z**j for j,c in enumerate(coeff))
R=S.series(poly(P)/poly(A),z,0,3).removeO().expand()
b=[1+T,1,-R.coeff(z,0),-R.coeff(z,1),-R.coeff(z,2)]
assert b==[1+T,1,1,1-T,T*T/2-T*h/2-T+1]
f=[sum(A[i-j]*z**j for j in range(i+1)) for i in range(3)]
pG=S.Matrix(3,3,lambda i,j:S.expand(
    sum(S.expand(f[i]*f[j]).coeff(z,k)*b[k]/2 for k in range(5))
    -(1/d-S.Rational(1,2))*Q[i]*Q[j]))
E=S.Matrix([[0,0,1],[0,1,0],[1,0,0]])
value=S.cancel(d*(S.eye(3)-E*pG).det()).subs(d,1+T*t)
assert S.expand(value-(1-p*(2-h)/8-p*(p-4-2*h)*t/8))==0
```

## 5. Priority and related targets

The latest Sun version v8 states the above as Conjecture 4.4. Exact searches by number, arXiv ID, kernel, and wording, including MathDB, Halmos, and TruReTuring, found no earlier exact result for (4.11). Le Lan–Liu [arXiv:2611.33667v1](https://arxiv.org/abs/2611.33667) handle the unshifted size-n family in a different conjecture; their Vandermonde method is related, but does not evaluate the size-(n+1) interval −1,...,n−1 nor its rank-three correction. This proof is independent of any external evaluated H. The distinct Conjecture 3.4 is already solved by [Yaoran Yang, Gaishi Yang and Yutong Zhang, arXiv:2606.22548v2](https://arxiv.org/abs/2606.22548), first submitted June 21 and revised September 8, 2026, using a skew Toeplitz Pfaffian method; it must not be counted. Full Conjecture 4.3 is handled separately in the companion campaign proof.

The exact SymPy replay above was extracted verbatim from this note and ran successfully (exit 0).
