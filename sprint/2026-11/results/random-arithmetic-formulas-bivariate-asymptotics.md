# Random arithmetic formulas: exponential mean value and a normal complexity law

## Source and exact solved scopes

[MO281138, Random arithmetic formulas](https://mathoverflow.net/questions/281138/random-arithmetic-formulas), posted Sept. 14, 2017 by user40023, asks four separate questions about uniformly random ordered binary formulas with leaves 1 and operations + and ×, where × may not have an operand of value 1. Distinct parenthesizations and orders are distinguished, as in [Gnang–Radziwiłł–Sanna, Counting Arithmetic Formulas](https://arxiv.org/abs/1406.1704). Let V_c be the value of a uniform formula with c leaves; let C_n be the leaf count of a uniform formula of value n. Here:
1. The **full sharp mean of V_c** is explicit: with r=(√2−1)/2 and s=(3/√5−1)/2,

       E V_c ∼ 2√(s√5/(r√2)) (r/s)^c,

   with rate about 1.2124242 and amplitude 2.2839558.
2. The **full fixed-value complexity asymptotics** are E C_n=µn+O(1), Var C_n=σ²n+O(1), with explicit positive-series characterizations and 0<µ<1, σ²>0.
3. The **full fixed-value distribution question** follows: (C_n−µn)/√n has a nondegenerate Gaussian limit and a uniform lattice local limit.
4. The **fixed-complexity normalization question is not claimed solved**. Two rigorous added constraints are that the maximum atom of V_c is O(c^(−1/2)), and normalizing by its true mean gives convergence to 0 in probability, exponentially apart from a polynomial factor. No nondegenerate affine or multiplicative normalizing sequence for V_c is identified.

## 1. Fixed-complexity mean: two algebraic generating functions

Write A(z)=Σ_T z^complexity(T), B(z)=Σ_T value(T) z^complexity(T). Only the singleton leaf has value 1. Decomposing at the root, addition uses both children without restriction, while multiplication uses two nonleaf children:

    A = z + A² + (A−z)²,
    B = z + 2AB + (B−z)².

In the latter equation two additive summands each contribute one factor of A and one of B, and multiplication contributes the product of their values. Thus

    A=(1+2z−√(1−4z−4z²))/4,
    B=(1+2z−2A−√D(z))/2,
    D(z)=(1+2z−2A)²−4z(1+z).

All branches are those with A(0)=B(0)=0. Put u=4z(1+z). In the analytic disk of A,

    D(z)=1/2 + (1+2z)√(1−u)/2 − u.

Any zero of D must satisfy 1−u²=(2u−1)², so u∈{0,4/5}. The zero u=0 does not occur at z=0 and the other preimage z=−1 is outside the disk. The positive preimage of 4/5 is s=(3/√5−1)/2<r, where D(s)=0 directly, and the negative preimage lies outside the disk. Thus each series has just its designated positive simple square-root singularity on its convergence circle. At r the discriminant of A has derivative −4√2; at s we have D'(s)=−4√5, either by the expression above or by differentiating 1/2+√(1−u²)/2−u on the positive line where that expression is valid. The coefficient asymptotics are therefore

    [z^c]A ∼ √(r√2)/(4√π) r^(−c) c^(−3/2),
    [z^c]B ∼ √(s√5)/(2√π) s^(−c) c^(−3/2).

Their ratio is the first claimed result. The square-root transfer used here is also justified directly in §2.

## 2. Fixed value: leaf marking and uniform coefficient transfer

For each n let f_n(w)=Σ_(T:value=n) w^complexity(T) and F(z,w)=Σ_(n≥1) f_n(w)z^n. The root decomposition this time gives

    F(z,w)=G(z,w)+F(z,w)^2,
    G(z,w)=wz + Σ_(i,j≥2) f_i(w)f_j(w) z^(ij).

At w=1 the decomposition and resulting square-root count are the unmarked framework proved by Gnang–Radziwiłł–Sanna; the leaf mark is essential for the statistics here.

A formula's complexity is at most its value, by induction: addition preserves the inequality and x*y≥x+y for integers x,y≥2 at a multiplication node. Also the number of formulas with c leaves is at most 8^(c−1), by counting plane binary shapes (Catalan at most 4^(c−1)) and at most two choices for each internal node. Therefore f_n(w) is a polynomial of degree at most n with |f_n(w)|≤(8M)^n up to an absolute factor for M=max(1,|w|). Since i+j≤ij/2+2 for i,j≥2, the double sum defining G converges absolutely and uniformly on compact sets with |z|<1/√(8M). The number of ordered pairs for each product is at most that product, so it causes no convergence difficulty. In particular G is jointly holomorphic on |z|<R_0, |w−1|<ε with R_0>1/4.

The function 1−4G(z,1) has a unique positive simple zero τ in (0,1/4): G is strictly increasing there, G(0,1)=0 and G(1/4,1)>1/4 by its z^4 contribution. Positivity rules out zeros of smaller modulus; at |z|=τ equality in the triangle inequality, including the nonzero z term, forces z=τ for any zero. Choose R∈(τ,R_0) enclosing no other zero. Rouché and the holomorphic implicit function theorem give a unique simple zero τ(w) in |z|≤R for all complex w sufficiently near 1, analytic in w, with τ(1)=τ. There is a jointly holomorphic factorization

    1−4G(z,w)=(1−z/τ(w))K(z,w),

where K is nowhere zero in a slightly smaller polydisk, K(0,w)=1 and K(τ,1)=4τ G_z(τ,1)>0. Thus K has the branch of an analytic square root that equals 1 at z=0, and
F=(1−√(1−z/τ(w))√K(z,w))/2. This is the same branch as the formal series.

Uniformly for w near 1,

    [z^n]F(z,w) = D(w) τ(w)^(−n) n^(−3/2)(1+O(1/n)),
    D(w)=√K(τ(w),w)/(4√π).

For direct transfer, put z=τ(w)v and expand √K(τ(w)v,w) at v=1 as constant plus (1−v) times a function analytic uniformly on a disk |v|<1+η. Coefficients of (1−v)^(1/2) equal −1/(2√π)n^(−3/2)(1+O(1/n)) by the binomial formula and Stirling. The analytic remainder multiplies (1−v)^(3/2) and its convolution contributes O(n^(−5/2)) uniformly, since its own coefficients decay geometrically. This also verifies the transfer used in §1.

## 3. Exact constants, CLT, and local limit

Under the fixed-value uniform law, write L(t)=log(τ(1)/τ(e^t)). The moment generating function from §2 is

    E exp(t C_n)= [D(e^t)/D(1)] exp(n L(t))(1+O(1/n))

uniformly on a fixed complex neighborhood of 0. Analytic logs and Cauchy estimates give E C_n=nL'(0)+O(1) and Var C_n=nL''(0)+O(1). To give the constants explicitly, let random (N_0,C_0) have law
P(N_0=j,C_0=l)=4 τ^j [z^j w^l]G(z,w);
it is normalized and has all moments finite. Its atoms represent either a single leaf or a multiplication-root formula. The identity G(τ(e^t),e^t)=1/4 says E exp(C_0 t−N_0 L(t))=1. Differentiating twice gives

    µ=L'(0)=E C_0/E N_0,
    σ²=L''(0)=E[(C_0−µN_0)^2]/E N_0.

Both are positive and µ<1: C_0≤N_0, the leaf contributes (1,1), and the product (1+1) × ((1+1)+1) contributes (6,5). These two differing ratios also give σ²>0. Indicative series truncations give τ≈.2453047575, µ≈.9950030519, σ²≈.0071479152; the exact characterizations, not those decimals, are the theorem. At t=i x/√n the analytic expansion gives the Gaussian characteristic-function limit after centering, hence the asserted CLT.

For uniform lattice local convergence, the same atoms ensure no hidden period: on |z|=τ with w=e^(it), a zero of 1−4G would force equality in the triangle inequality and phase 0 for every supported monomial. The two atoms (1,1) and (6,5) force arg(z)+t=0 and 6 arg(z)+5t=0 modulo 2π; thus arg(z)=t=0 modulo 2π. The same positivity uniformly rules out zeros inside |z|<τ. For t bounded away from 0 on [−π,π], compactness gives a uniform slightly larger disk with no zeros, and Cauchy estimates give exponential decay of the normalized coefficient [z^n]F(z,e^(it))/[z^n]F(z,1). For small real t, the bounded analytic prefactor and Re L(it)=−σ²t²/2+O(|t|³) give an integrable Gaussian upper bound when t=x/√n. In Fourier inversion rescale t by √n; dominated convergence of the centered integrands in L¹, with the outer arcs exponentially small, gives

    sup_l |√n P(C_n=l)
             − (2πσ²)^(−1/2) exp[−(l−µn)²/(2σ²n)]| → 0.

The error is uniform in l because the remaining Fourier phase always has modulus one. This resolves the requested fixed-value distribution and gives its sharp lattice behavior.

## 4. Fixed-complexity distribution: rigorous partial constraints only

### 4a. Vanishing maximum atom

Choose the one 5-leaf unlabelled plane binary shape with a 2-leaf cherry on the left and a fixed 3-leaf bracketing on the right. There are exactly two legal labels at its root, giving values 5 and 6, while both subtrees are forced to use addition. Let M_c be the number of occurrences of this exact fringe shape. Its occurrences are disjoint (they have the same fixed size). In A(z) mark each occurrence by w: the same recurrence becomes
A(z,w)=z+A²+(A−z)²+2(w−1)z^5,
because there are two marked root variants, and neither proper subtree already contains the motif. The discriminant is 1−4z−4z²−16(w−1)z^5. Its unique nearby simple dominant zero has negative derivative at w=1. By the same uniform transfer/analytic differentiation as above, E M_c is a positive constant times c plus O(1), and Var M_c=O(c). Thus with probability 1−O(1/c), M_c is at least a positive constant times c.

Condition on the shape and on every other operator. Each of the M_c marked root labels is independently fair (given the shape, every legal labelling has equal weight), and changing any one of them from + to × increases the root value strictly, since all subexpressions are positive. Equal output values therefore form antichains in the Boolean cube of these choices. A random maximal chain can meet an antichain only once, implying its size is at most the middle binomial coefficient; so its probability under the fair labels is O(M_c^(−1/2)). Including the exceptional shapes gives sup_v P(V_c=v)=O(c^(−1/2)). This is anti-concentration, not by itself a conventional scaling limit.

### 4b. Normalizing by the true mean degenerates

Let z₀=189/1000, with √(rs)<z₀<r. The half-moment sum B_(1/2)(z₀)=Σ_T √value(T) z₀^complexity(T) is finite, as the following simple certificate shows. Let A_h and B_h be the count and half-moment at z₀ over trees of height at most h, with A_0=B_0=z₀ and A_h↑A(z₀). At addition, the loss from bounding √(x+y) by √x+√y is at least c₀=2−√2 for two leaves, c₁=1+√2−√3 for one leaf, and c₂=2√2−2 for two nonleaves. These follow by monotonicity of √x+√y−√(x+y) in each variable and positivity of values. Thus for u≥z₀ set

    H(u)=c₀ z₀²+2c₁ z₀ (u−z₀)+c₂(u−z₀)².

At the multiplication root the half-moment factors. It follows that
B_(h+1)≤z₀+2 A_h B_h+(B_h−z₀)²−H(A_h).
This expression is nondecreasing in B_h≥z₀, and at B_h replaced by b=17/40 is nondecreasing in A_h≤A(z₀)<b, because H'(u)≤2u. The exact rational bounds .26500 < A(z₀)<.26501 and c_j≥(.585,.682,.828) (verified below) give
z₀+2 A(z₀)b+(b−z₀)²−H(A(z₀))<b.
Induction yields B_h≤b and the full half-moment sum is finite by monotone convergence.

Dividing the nonnegative coefficient bound B_(1/2)(z₀) z₀^(−c) by the number of trees, and using §1, gives
P(V_c≥ε E V_c)=O(ε^(−1/2) c^(3/2) (√(rs)/z₀)^c).
This tends to zero for every ε>0. It disproves mean-normalized nondegeneracy, not the possibility of another scaling or of a limit law for a suitable transform of V_c.

## Priority and replay

The canonical question and official Stack Exchange answers API supplied no answers; accessible comments discuss prohibiting multiplication by 1 and whether distributions could approach continuous limits, not the above estimates. Whole private project, exact title and ID, mathematical search and LeftToSolve disclosed no prior for the solved questions. The [2015 published counting paper](https://doi.org/10.1016/j.ejc.2015.01.007) proves the unmarked value count and fixed-number-of-multiplications counts; those are credited and not claimed new. The coefficient and local-limit mechanisms are analytic/combinatorial tools applied here to the separate leaf statistic. This is a bounded priority check.

Standard-library Python exact replay checks the two fixed-complexity moments through c=18 and all 324 joint value/complexity coefficients through n,c≤18 via independent decompositions by value and by complexity. It also checks the exact half-moment supersolution inequalities. No numerical root finding is used in the proofs.

```python
from collections import Counter
from fractions import Fraction as F

N=18
hist=[Counter() for _ in range(N+1)]
hist[1][1]=1
A=[0]*(N+1); B=A.copy()
A[1]=B[1]=1
for n in range(2,N+1):
    for l in range(1,n):
        r=n-l
        A[n]+=A[l]*A[r]+(l>1 and r>1)*A[l]*A[r]
        B[n]+=A[l]*B[r]+B[l]*A[r]+(l>1 and r>1)*B[l]*B[r]
        for x,nx in hist[l].items():
            for y,ny in hist[r].items():
                hist[n][x+y]+=nx*ny
                if x>1 and y>1:
                    hist[n][x*y]+=nx*ny
    assert A[n]==sum(hist[n].values())
    assert B[n]==sum(v*c for v,c in hist[n].items())

M=[Counter() for _ in range(N+1)]
M[1][1]=1
for n in range(2,N+1):
    for l in range(1,n):
        for x,c in M[l].items():
            for y,d in M[n-l].items():
                M[n][x+y]+=c*d
    for l in range(2,n):
        if n%l:
            continue
        for x,c in M[l].items():
            for y,d in M[n//l].items():
                M[n][x+y]+=c*d
for c in range(1,N+1):
    for n in range(1,N+1):
        assert M[n][c]==hist[c][n]

# Rational certificate for the fractional-moment bound.
z=F(189,1000); a,b=F(53,200),F(26501,100000); y=F(17,40)
disc=1-4*z-4*z*z
assert 0<1+2*z-4*b
assert (1+2*z-4*b)**2 < disc < (1+2*z-4*a)**2
assert (F(141421,100000))**2<2<(F(141422,100000))**2
assert 3<(F(173206,100000))**2
loss=F(585,1000)*z*z+2*F(682,1000)*z*(a-z)+F(828,1000)*(a-z)**2
assert z+2*b*y+(y-z)**2-loss<y
assert F(1416,1000)**2>2 and 5*F(1342,1000)**2>9
assert F(208,1000)*F(171,1000)<z*z

print("18 complexity moments and 324 bivariate coefficients replayed exactly;")
print("rational half-moment certificate checks")
```
