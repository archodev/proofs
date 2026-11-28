# Au Example X coefficient Hilbert series in all five parameters

**Primary source:** [Original problem](https://arxiv.org/html/2602.08721v4#S4).

**Verified scope:** Conjecture 4.5 using five free parameters, not just the known hyperplane and not numerical ζ(5).

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/128/embedded-01.py)

---

# Au Example X: full five-parameter coefficient Hilbert series

**Status: complete affirmative proof of Conjecture 4.5.** The exact conjecture is [Kam Cheong Au, arXiv:2602.08721v4, Example X](https://arxiv.org/html/2602.08721v4#S4.Ex10), in [§4](https://arxiv.org/html/2602.08721v4#S4). The cited paper's [§2.2](https://arxiv.org/html/2602.08721v4#S2.SS2) defines V_N(S) as the Q-span of the degree-N Taylor **coefficient sequences in n**. We prove its Hilbert series is 1/∏_{j=1}^5(1−t^j) for the full five-variable Zhao ζ(5) WZ summand. We do not make claims about numerical MZV dimensions or new evaluations.

## 1. Full-variable shift and symmetric kernel

Let s=n−1. Use the source's exact seed F(s,k)=Seed7(a+s+1/2,b−s,c+s+1/2,d+s+1/2,e+k+s+1/2), as printed in Example X. The definition of Seed7 is in [§2.1](https://arxiv.org/html/2602.08721v4#S2.SS1). Put
  θ=(a−b, a+e, c+e, d+e, 2a−b−c−d+e),   τ=(Σθ_i)/2=2a−b+2e.
This change is invertible; for example reconstruct e=τ−θ_1−θ_2, a=θ_2−e, b=a−θ_1, c=θ_3−e, d=θ_4−e.

Introduce the linear forms
  X_i=2n−1+θ_i,   Y_i=n+τ−2θ_i,   U_ij=n−1/2+τ−θ_i−θ_j,
  Z=5n−2+τ,   L=2k+3n−3/2+τ−θ_1.
By direct substitution and Gamma reflection the seed is, up to a single meromorphic parameter-only factor Ω,
  F(s,k)=Ω(θ)(−1)^(n−1)L K,
where
  K = Γ(X_1) ∏_{i>1}Γ(X_i+k) · Γ(Y_1+2k) ∏_{i>1}Γ(Y_i)
      / [Γ(Z+2k) ∏_{i>1}Γ(U_1i+1+k) ∏_{2≤i<j≤5}Γ(U_ij)].
To verify the only reflections, denote the first four seed arguments by A,B,D,E. In the printed denominator Γ(B) and Γ(−2A+B+2E) have negative s-slope; their reciprocals provide Γ(Y_2) and Γ(Y_4), respectively. The numerator Γ(−A+B+E+1/2) is reflected to reciprocal Γ(U_24). Each reflected sine supplies a fixed parameter factor times (−1)^s; the original phase (−1)^(A+E) has even integral s-shift. The unreflected second-to-fifth θ-shifts in Γ(X_i+k) come respectively from Γ(A+K_seed), Γ(D+K_seed), Γ(E+K_seed), Γ(2A−B−D−E+K_seed+1/2). The Γ(Y_i) with i=3,5 come from Γ(2A−B−2D+1), Γ(−2A+B+2D+2E), and Γ(Y_1+2k) from Γ(B+2K_seed). The remaining Gamma factors match the ten unordered pairs; those touching index 1 carry +1+k.

The critical point is that the apparent off-hyperplane dependence is an **index translation**. Set α=τ/5, ν=n+α, η_i=θ_i−2α, so Ση_i=0. Then identically
  X_i=2ν−1+η_i, Y_i=ν−2η_i, U_ij=ν−1/2−η_i−η_j,
  Z=5ν−2, L=2k+3ν−3/2−η_1.
This covers the full parameter space, not just τ=0. Equivalently, before any Gamma manipulation, subtracting α times (1,−1,1,1,1) from (a,b,c,d,e) compensates exactly by adding α to s in every Seed7 argument.

## 2. Identifying the exact omitted WZ mate

Write (r)_m=∏_{0≤j<m}(r+j). Define
  B_0=∏_{2≤i<j≤5} U_ij,         C=(X_1)_2∏_{i>1}Y_i,
  N=(Y_1+2k)∏_{i>1}(X_i+k)_2,   D=(Z+2k)_5∏_{i>1}(U_1i+1+k),
  q=(Y_1+2k)_2∏_{i>1}(X_i+k),   p=(Z+2k+3)_2∏_{i>1}(U_1i+1+k).
By the Gamma recurrence, the ratio of K at n+1 and at n is C N/(B_0 D). The analogous k-shift ratio is q/[(Z+2k)_2∏_{i>1}(U_1i+1+k)]. Consequently a solution V=V(n,θ;k) of the polynomial identity
  q V(k+1)−p V(k)=−(L+3) C N−L B_0 D                      (*)
gives the exact rational-certificate WZ mate
  G(s,k)=Ω(θ)(−1)^(n−1) K V/[B_0 (Z+2k)_3].
Indeed its k-difference is Ω(−1)^(n−1) K times the left side of (*) divided by B_0 D, and the n-difference of F gives the right side. This is valid with the nonzero boundary at k→∞; it does not assume that boundary vanishes. Rational mates for this fixed seed are unique: the difference of two is K times a rational function of k constant in k. If nonzero, K(k+1)/K(k) would be a ratio R(k+1)/R(k) with R rational over the parameter and n field. Such a ratio has total divisor multiplicity zero in each integer-shift orbit. At k=−X_2 there is a numerator zero in a shift orbit with no denominator roots, since the slopes in n of those roots are −1 and −5/2, while the slope of −X_2 is −2. Hence the polynomial construction identifies the source's WZ mate, not just another summand with the same sum.

For (*) a degree-seven polynomial V exists. Its k=0 value is symmetric in η_1,...,η_5. The following finite exact certificate establishes both facts and verifies the relation to the earlier restricted summand. Because all forms in (*) depend on (ν,η) as above, one can certify everything at τ=0 with ν indeterminate and then translate. The resulting symmetric P=128 V(0) is exactly the polynomial in [Shalev, arXiv:2610.34482, equation (2.5)](https://arxiv.org/html/2610.34482#S2); in particular, P(n;0)=n(2n−1)^5 p_0(n), with p_0 as in Au's Example X.

At k=0 the B_0 factor raises the six Γ(U_ij) among indices 2 through 5 to Γ(U_ij+1). The factor (Z)_3 raises Γ(Z) to Γ(5n+1+τ), and the four pairs containing index 1 already have the same +1. The actual G(s,0) is therefore proportional by a parameter-only factor to
  (−1)^n P(ν;η) ∏_i Γ(2n−1+θ_i)Γ(n+τ−2θ_i)
      /[Γ(5n+1+τ) ∏_{i<j}Γ(n+1/2+τ−θ_i−θ_j)].
Stripping the n-independent factors as prescribed in Example X means writing these Gamma factors as rising factorials times their base Gamma factors, and discarding the latter along with Ω. The resulting normalized source summand is
  S=32(−1)^n P(ν;η) ∏_i (1+θ_i)_{2n−2}(1+τ−2θ_i)_{n−1}
      /[(1+τ)_{5n} ∏_{i<j}(1/2+τ−θ_i−θ_j)_n].           (**)
The fixed scalar 32 is determined by the stated degree-zero term (ordinary duplication and multiplication give the base ratio a_n/[32 n^10(2n−1)^5]). An independent all-n normalization check is the displayed source degree-one coefficient. Vary α with η=0 (so θ_i=2α and τ=5α) and take −1/5 of the linear coefficient. The logarithmic contribution yields −3H_n+2H_{2n}+H_{5n}, plus endpoint terms; the polynomial derivative and the endpoint terms combine into p_1/n^10, where p_1=(9p_0−np_0′)/5. This is exactly the first coefficient expression in Example X. The specialization τ=0 of (**) likewise gives Shalev's exact finite product (2.6). No evaluated-sum identities are used to identify the terms.

## 3. All-degree rank

Since (**), including P(ν;η), is invariant under all permutations of the full θ_i, degree-N coefficient rank is at most the dimension of Q[θ_1,...,θ_5]^{S5}_N. To prove equality, normalize the lengths 2n−2 and n−1 in (**) to 2n and n, moving their finite end factors into a symmetric rational prefactor R(n;θ). After dividing by the parameter-independent hypergeometric factor, split (1+θ_i)_{2n} into lengths n with shifts θ_i/2 in residue colors 1/2 and 1, and (1+τ)_{5n} into lengths n with shift τ/5 in colors 1/5,2/5,3/5,4/5,1. Thus the result is R times a formal exponential with logarithm
  Σ_{γ,j≥1} (−1)^(j−1) H_{γ,j}(n) L_{γ,j}(θ)/j,
where H_{γ,j}(n)=Σ_{m=0}^{n−1}(m+γ)^(−j). For γ=1 the signed power sums have the form
  L_{1,j} = 2^(−j) p_j(θ)+Σ_i(τ−2θ_i)^j−(τ/5)^j
          = (2^(−j)+(−2)^j)p_j(θ)+ polynomial in lower p_i,  j≥2,
with L_{1,1}=9τ/5=9p_1(θ)/10. (Here p_j(θ)=Σ_i θ_i^j, distinct from Au's single-variable p_0(n),p_1(n).) Thus L_{1,1},...,L_{1,5} are free generators of the symmetric polynomial ring, by Newton identities and triangularity.

For completeness, all H_{γ,j} are algebraically independent over Q(n) as sequences (any finite set). A relation with minimal graded-lex leading monomial, leading coefficient one, is unchanged by n→n+1 and H_{γ,j}→H_{γ,j}+(n+γ)^(−j): subtracting would give a smaller relation. Its top homogeneous coefficients are rational 1-periodic functions, hence constant. Comparing the next homogeneous degree forces a nonzero constant linear combination of (n+γ)^(−j) to be a rational difference, using a nonzero coefficient of a derivative of the top part. Such a difference has total Laurent coefficient zero for every pole order on each integer-shift orbit. Distinct γ give disjoint orbits and j separate pole orders, contradiction. A formal rational equality here is an equality at all n≥1 because the Taylor-coefficient denominators are regular there.

For nonnegative m_1,...,m_5 with Σ j m_j=N, extract the formal harmonic monomial ∏ H_{1,j}^{m_j} from homogeneous degree N in (**) after normalization. Its coefficient is R(n;0)∏[ ((−1)^(j−1)L_{1,j}/j)^{m_j}/m_j! ], since the harmonic monomial has full parameter degree N before accounting for R, and R(n;0) is not the zero rational function. These polynomials span the entire symmetric degree-N component. Thus any nonzero functional on that component produces a nonzero coefficient sequence by algebraic independence, proving the matching lower bound. The Hilbert series is exactly ∏_{j=1}^5(1−t^j)^(−1).

## 4. Portable exact certificate

This Python/SymPy program certifies (*) at τ=0 and checks that V(0) has no dependence on the marked coordinate once expressed in the full elementary symmetric functions. It also checks Shalev's polynomial and the leading coefficient sequence normalization. It uses exact rational arithmetic, not numerical tests. Here x=η_1 and e_1,...,e_4 are elementary functions in the other four values, so e_1=−x.

```python
import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

R,n,x,e2,e3,e4,k=ring("n,x,e2,e3,e4,k",QQ)
e1=-x
X=2*n-1+x
Y=n-2*x
Z=5*n-2
L=2*k+3*n-S.Rational(3,2)-x
m=n-S.Rational(1,2)
v=2*n-1+k
A=lambda z:z**4+e1*z**3+e2*z**2+e3*z+e4
rise=lambda x,d:S.prod(x+j for j in range(d))
N=(Y+2*k)*A(v)*A(v+1)
D=rise(Z+2*k,5)*A(-m+x-1-k)
J=m*m-m*e1+e2
B=J**3-e2*J**2+(e1*e3-4*e4)*J+4*e2*e4-e3**2-e1**2*e4
C=16*rise(X,2)*A(-n/2)
q=rise(Y+2*k,2)*A(v)
p=rise(Z+2*k+3,2)*A(-m+x-1-k)
rhs=-(L+3)*C*N-L*B*D

# Strip successive leading powers. The k^(j+5) coefficient is 4(j−7).
col=[q*(k+1)**j-p*k**j for j in range(8)]
coeff=lambda P,j:R.from_dict({mon[:-1]+(0,):c for mon,c in P.items() if mon[-1]==j})
assert all(coeff(col[j],j+6)==0 and coeff(col[j],j+5)==4*(j-7) for j in range(8))
def reduce(P,degree):
    V=R.zero
    for j in range(degree,-1,-1):
        a=coeff(P,j+5)/(4*(j-7))
        P-=a*col[j]
        V+=a*k**j
    return V,P
V0,R0=reduce(rhs,5)
VH,RH=reduce(-col[7],6)
VH+=k**7
z,rem=divmod(-coeff(R0,4),coeff(RH,4))
assert not rem and not (R0+z*RH)
V=V0+z*VH
assert sum(coeff(V,j)*col[j] for j in range(8))==rhs
assert z==8*e2*n+8*e2*x-4*e2+8*e3+20*n**3+30*n**2*x-22*n**2+12*n*x**2-22*n*x+8*n-4*x**2+4*x-1

# Express e_i in terms of the full elementary f_i, with f_1=0. Then
# reduce by the characteristic polynomial of the marked value x.
T,n,x,f2,f3,f4,f5=ring("n,x,f2,f3,f4,f5",QQ)
E=[T.one]
for fi in (T.zero,f2,f3,f4):
    E.append(fi-x*E[-1])
sub=(n,x,E[2],E[3],E[4],T.zero)
expr=sum(c*S.prod(t**j for t,j in zip(sub,mon) if j)
         for mon,c in coeff(V,0).items())
den=x**5+f2*x**3-f3*x**2+f4*x-f5
for j in range(max(mon[1] for mon in expr),4,-1):
    aa=T.from_dict({mon[:1]+(0,)+mon[2:]:c for mon,c in expr.items() if mon[1]==j})
    expr-=aa*x**(j-5)*den
assert all(mon[1]==0 for mon in expr)

b=2868*n**4-3824*n**3+1881*n**2-395*n+30
c=483*n**2-245*n+30
u=924*n**3-968*n**2+319*n-29
w=111*n**2-73*n+10
d=5236*n**4-8376*n**3+4757*n**2-1119*n+88
q=5148*n**5-9260*n**4+6485*n**3-2255*n**2+405*n-32
p0=5532*n**4-5600*n**3+2275*n**2-425*n+30
P=(n*(2*n-1)**5*p0+8*f2*n*(2*n-1)**3*b+16*f2**2*n*(2*n-1)**3*c
   +16*f3*n**2*(2*n-1)**2*u+64*f2*f3*n**2*(2*n-1)**2*(69*n-11)
   -192*f3**2*n*(2*n-1)*w-16*f4*n*(2*n-1)*d
   +64*f2*f4*n*(2*n-1)*(59*n**2-37*n+8)+128*f3*f4*n*(37*n**2-19*n+4)
   +512*f4**2*n*(2*n-1)-32*f5*q-128*f2*f5*(113*n**3-131*n**2+53*n-8)
   -256*f3*f5*(42*n**2-21*n+4)-512*f4*f5*(3*n-2)-1024*f5**2)
assert 128*expr==P
assert (9*p0-n*p0.diff(n))/5==5532*n**4-6720*n**3+3185*n**2-680*n+54
print("Exact WZ recurrence, full symmetry via the index translation, and source normalization passed.")
```

The B expression in the program is the product over the six pairs from four values. To see this, pair each pair's factor with its complementary pair: the products are J−w_i, where w_i are the three pairings η_aη_b+η_cη_d. Their monic polynomial is w³−e_2 w²+(e_1 e_3−4e_4)w+4e_2 e_4−e_3²−e_1² e_4, by direct multiplication.

## 5. Priority

The November 9, 2026 v4 primary still lists Conjecture 4.5. The exact [MathDB entry 373056](https://mathdb.com/p/373056/rationality-conjecture-for-the-coefficient-dimension-series) had zero solutions on direct check. Searches of the exact arXiv ID, number, title, and relevant research-result catalogs found no earlier proof of the conjecture. [Shalev arXiv:2610.34482](https://arxiv.org/abs/2610.34482) proves evaluated identities and describes the symmetric summand only on the hyperplane Σθ_i=0; its published text expressly says the first-order identity likely requires Au's full five-parameter extension. It does not address Hilbert ranks. This proof credits its restricted polynomial, independently verifies that it is the exact WZ mate, extends it to the literal full family by an index shift, and proves the unrestricted all-degree ranks. [Au arXiv:2312.14051v4, Example X](https://arxiv.org/html/2312.14051v4#S4) establishes the zero-parameter Zhao evaluation only, not the dimensions.

The portable certificate was extracted verbatim from this note and executed successfully. Independently, computing the same residual and characteristic-polynomial reduction without imposing Σθ_i=0 also produced exact zero residual and a symmetric degree-0-in-k coefficient (296 terms in n and the five elementary symmetric functions); setting the first elementary symmetric function to zero reduced to Shalev's polynomial divided by 128.
