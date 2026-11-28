# Au Example III coefficient-sequence Hilbert series

**Primary source:** [Original problem](https://arxiv.org/html/2602.08721v4#S3).

**Verified scope:** Conjecture 3.5/1.3: all five parameters yield Hilbert series product over degrees 1–5; concerns coefficient sequences, not numerical multiple zeta values.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/118/embedded-01.py)

---

# Kam Cheong Au, Example III Wilf–Zeilberger coefficient Hilbert series

**Complete affirmative proof, 2026-11-28.** [arXiv:2602.08721v4](https://arxiv.org/html/2602.08721v4#S3), Conjecture 3.5 of Example III, also highlighted as Conjecture 1.3 in §1.4 in the current Nov. 9 version; same Example III Conjecture 3.5 in v1. The author is Kam Cheong Au. Per §2.2, \(V_d(S)\) is the \(\mathbb Q\)-span of the degree-d parameter Taylor coefficient functions of the **summand as a sequence in positive n**, not a dimension of the evaluated real sums. We prove exactly \(\sum_d\dim_\mathbb Q V_d(S)t^d=\prod_{j=1}^5(1-t^j)^{-1}\). No assumption about MZV independence is made.

## 1. The exact S5-invariant form of the source summand

Use independent coordinates
$$
 (x_1,x_2,x_3,x_4,x_5)=(e,a-b+e,a-c+e,a-d+e,a-b-c-d+2e),\qquad
 T=\sum_{i=1}^{5}x_i,\quad y_{ij}=T/2-x_i-x_j .
$$
This is a rational invertible linear change, so it preserves coefficient spans in every degree. For example \(a=T/2-x_1-x_5,\ b=T/2-x_2-x_5\), and analogously \(c,d\); \(e=x_1\). Direct substitution shows that the ten numerator parameter shifts of the source Example III are precisely all ten \(y_{ij}\), while the five denominator shifts are the \(x_i\). In these coordinates the exact summand is
$$
 S(x;n)=(-1)^{n-1}P(x;n)
 \frac{\prod_{i<j}(1+y_{ij})_{n-1}}{\prod_i(1+x_i)_{2n}} .
$$
Its omitted polynomial has the following simple symmetric description. Put \(B_i=2n+x_i\) and \(E_j=e_j(B_1,\dots,B_5)\), where \(e_j\) is elementary symmetric. Then
$$
\begin{aligned}
P={}&E_1^7/128-E_1^5E_2/16+E_1^4E_3/8
 +E_1^3E_2^2/8-E_1^3E_4/8-E_1^2E_2E_3/2-E_1^2E_5/4\\
&+E_1E_2E_4/2+E_1E_3^2/2-E_1E_5/2+E_2E_5-E_3E_4+E_5 .
\end{aligned}
$$
In particular \(P(0;n)=n^5(205n^2-160n+32)\not\equiv0\). To avoid reliance on a hidden datasheet, here is an explicit WZ verification identifying this polynomial with the original exact summand.

The precise generating WZ seed is \(\textsf{Dougall5F4}(a-e-s,b-e-s,c-e-s,d-e-s,1+k+e+2s)\), with the author taking \(G(s,0)\), \(s=n-1\); this is explicit in the cited [Au, arXiv:2212.02986 Example VI](https://arxiv.org/html/2212.02986#S4) and the formula defining Dougall5F4 is in the current §2.1. Set \(z=x_5\), and for fixed \(s\ge0\) put
$$
\begin{gathered}
 D=1+2s+z,\quad L=2+3s+T/2-z,\quad B_i=2+2s+x_i\ (i\le4),\quad w=D+1,\\
 h=k+(L+1)/2,\quad c_i=B_i-(L+1)/2,\quad b(h)=\prod_{i=1}^4(h+c_i),\\
 C=\frac{\prod_{i<j\le4}(1+s+y_{ij})}{D(D+1)},\qquad E'_j=e_j(c_1,c_2,c_3,c_4).
\end{gathered}
$$
Normalize the seed by its parameter-only factor, obtaining \(F(s,k)=(2h-1)K(s,k)\) with
$$
 K(s,k)=(-1)^s\frac{
 \prod_{i\le4}(1+y_{i5})_{s+k}\prod_{i<j\le4}(1+y_{ij})_s
 }{(1+z)_{2s}\prod_{i\le4}(1+x_i)_{2s+k+1}}.
$$
To check the normalization directly, the four shifted Gamma numerators involving k have arguments \(1+s+k+y_{i5}\); the other three Gamma numerators have arguments \(1+s+y_{1i}\), \(i=2,3,4\) after appropriate ordering. The three reciprocal Gamma factors \(\Gamma(b-e-s)^{-1},\Gamma(c-e-s)^{-1},\Gamma(d-e-s)^{-1}\) contribute \((-1)^s\) times the remaining three \(1+s+y_{ij}\) factors, using \(\Gamma(u-s)^{-1}=(-1)^s(1-u)_s/\Gamma(u)\). The denominator Gamma arguments are \(2+2s+k+x_i\) for \(i\le4\) and \(1+2s+x_5\). In particular \(F(0,k)\) is literally the RHS summand in Example III.

The relations \(E'_1=w\) and \(c_i+c_j=1+s+y_{pq}\) for \(\{p,q\}=\{1,2,3,4\}\setminus\{i,j\}\) give
$$
 C=\frac{E'_1 E'_2 E'_3-(E'_3)^2-(E'_1)^2 E'_4}{D(D+1)};
$$
the numerator is the elementary four-variable identity for \(\prod_{i<j}(c_i+c_j)\). Define
$$
 U(u)=\frac{u^2}{D}+\frac{D+1}{D}u+\frac{E'_2}{D}-\frac{E'_3}{D(D+1)} .
$$
Direct coefficient comparison now gives
$$
 U(h-1)-(2h-1)=U(-h),\qquad
 U(-h)b(h)-U(h)b(-h)=2Ch .
$$
For the latter, the \(h^5,h^3\) coefficients vanish by the displayed choice of \(U\), and the \(h\) coefficient follows from the four-variable identity. The ratios are \(K(s,k+1)/K(s,k)=b(-h)/b(h)\) and \(K(s+1,k)/K(s,k)=-Cb(-h)/(b(h)b(h+1))\). Therefore
$$
 G(s,k)=K(s,k)\left(U(h-1)-\frac{2Ch}{b(h)}\right)
$$
satisfies \(G(s,k+1)-G(s,k)=F(s+1,k)-F(s,k)\) exactly by the two polynomial identities. For fixed s, \(K(s,k)=O(k^{-4-4s-2\Re(z)})\) as \(k\to\infty\), and the multiplier is \(O(k^2)\), so \(G(s,k)\to0\) near the origin. The source uses this same vanishing \(k\)-boundary (current §3, covering Example III); for the fixed normalized \(F\), any two WZ mates with this boundary coincide since their difference is independent of k. Equivalently a rational-certificate uniqueness argument can use generic unbalanced shift orbits in the k-ratio of K. Thus this is the source's \(G(n-1,0)\), not just a summand with the same total sum.

Setting \(n=s+1,\ h_0=(L+1)/2\), multiplication by the missing denominator factors gives
$$
 P(x;n)=\big(w(h_0-1)^2+w^2(h_0-1)+wE'_2-E'_3\big)\prod_{i\le4}B_i
      -2h_0\prod_{i<j\le4}(c_i+c_j).
$$
Here \(h_0=(\sum_i B_i/2-B_5)/2\) with \(B_5=w\), and \(c_i=B_i-h_0\). Expansion yields the fully symmetric expression above. A short exact replay of both elementary polynomial expansions appears below.

## 2. Harmonic sequences are algebraically independent in the required model

For every finite \(d\), the functions
$$
 A_j(n)=H_{n-1}^{(j)},\qquad D_j(n)=H_{2n}^{(j)},\qquad 1\le j\le d
$$
are algebraically independent over \(\mathbb Q(n)\) as sequences (even up to eventual equality). Their increments under \(n\mapsto n+1\) are \(n^{-j}\) and \((2n+1)^{-j}+(2n+2)^{-j}\). A rational difference \(g(n+1)-g(n)\) has zero sum of pole coefficients of each order within each additive-integer orbit: each pole of g contributes equal and opposite coefficients at translated positions in the same orbit. Thus no nonzero constant linear combination of these increments is a rational difference. Indeed, the half-integer orbit first forces each coefficient of the D increments to be zero, independently for each pole order j; the integer orbit then forces each coefficient of the A increments to be zero.

Here is the algebraic independence argument in full, so no difference-algebra theorem is needed. If there is a nonzero eventual polynomial relation, choose one \(M(n,\mathbf Z)\) with least leading monomial in a graded lexicographic order on all the formal harmonic symbols \(\mathbf Z\), dividing by its rational leading coefficient to make it monic. Shifting n by 1 and replacing Z by Z plus its increment preserves the relation and preserves this monic leading term. Subtracting \(M\), minimality implies an identity of rational polynomials \(M(n+1,\mathbf Z+\mathbf r(n))=M(n,\mathbf Z)\). Its largest total-degree part \(M_D\) must have rational coefficients fixed by \(n\mapsto n+1\), hence constant (no finite poles by periodicity, and a periodic polynomial is constant). Also \(D>0\), since a nonzero rational function cannot vanish on all large integers. In degree \(D-1\) the identity says that the coefficientwise rational difference of \(M_{D-1}\) equals \(-\sum_j r_j(n)\partial_j M_D\). In characteristic zero the gradient of the nonconstant homogeneous polynomial \(M_D\) is nonzero, so some coefficient produces a nonzero constant combination of increments that is a rational difference, a contradiction.

## 3. Sharp coefficient dimension in every degree

Divide the summand by the nonzero sequence \((-1)^{n-1}((n-1)!)^{10}/((2n)!)^5\), which is an invertible linear operation on all coefficient sequences. By taking logs of the remaining rising-factorial product, its formal expansion through degree d is the corresponding truncation of
$$
 P(x;n)
 \exp\left(\sum_{j=1}^d\frac{(-1)^{j-1}}j
   \left[A_j(n)\sum_{i<l}y_{il}^{\,j}-D_j(n)\,p_j(x)\right]\right),
 \qquad p_j(x)=\sum_i x_i^j .
$$
In particular it is symmetric in \(x\), so the dimension is at most the dimension of the homogeneous symmetric polynomials of degree d. More precisely, the span of Taylor coefficient functions is the image of the map from the dual of the degree-d symmetric polynomials to sequences, applying the functional to the degree-d summand. This map is injective. For any nonzero functional, choose a power-sum monomial \(p_1^{m_1}\cdots p_5^{m_5}\) on which it is nonzero, with \(\sum jm_j=d\); these monomials form a basis since Newton's identities give the first five power sums as free generators over \(\mathbb Q\). In the formal harmonic-ring expansion, the coefficient of the pure \(D_1^{m_1}\cdots D_5^{m_5}\) term is exactly
$$
 P(0;n)\prod_{j=1}^5 \frac{((-1)^j/j)^{m_j}}{m_j!}
 \ p_1(x)^{m_1}\cdots p_5(x)^{m_5}.
$$
There can be no contribution from a nonconstant part of \(P\) or an \(A_j\), since this harmonic monomial already uses full parameter degree d. Therefore the functional gives a nonzero polynomial in the formal harmonics over \(\mathbb Q(n)\), which stays nonzero as a sequence by §2. This proves equal dimensions in every degree (d=0 is immediate) and the claimed Hilbert series.

## Exact expansion replay and priority

The following SymPy code uses symbolic rational equality only; no fitting or sample assumptions:

```python
from itertools import combinations
from sympy import symbols, prod, Rational, Poly, expand

def e(X,k):
    return sum(prod(c) for c in combinations(X,k))

c=symbols("c0:4")
A,E,F,G=[e(c,k) for k in range(1,5)]
assert expand(prod(c[i]+c[j] for i,j in combinations(range(4),2))-
              (A*E*F-F**2-A**2*G))==0

B=symbols("B0:5")
w=B[-1]
h=(sum(B)/2-w)/2
c=[b-h for b in B[:-1]]
P=(w*(h-1)**2+w**2*(h-1)+w*e(c,2)-e(c,3))*prod(B[:-1])\
   -2*h*prod(c[i]+c[j] for i,j in combinations(range(4),2))
a,b,c,d,f=[e(B,k) for k in range(1,6)]
Ps=a**7/128-a**5*b/16+a**4*c/8+a**3*b**2/8-a**3*d/8-a**2*b*c/2\
   -a**2*f/4+a*b*d/2+a*c**2/2-a*f/2+b*f-c*d+f
assert Poly(P-Ps,*B,domain="QQ").is_zero
n=symbols("n")
assert expand(P.subs(dict.fromkeys(B,2*n))-n**5*(205*n**2-160*n+32))==0

```


Priority screen: source latest [arXiv v4 November 9](https://arxiv.org/html/2602.08721v4#S3) still poses the literal C3.5. Original parametrized sum is older (Au 2212.02986 Example VI, citing [Chu–Zhang Theorem 31](https://doi.org/10.1090/S0025-5718-2013-02701-9)), not the Hilbert dimension claim. [Noam Shalev, arXiv:2610.34482](https://arxiv.org/abs/2610.34482) proves a symmetric hyperplane specialization for the separate Zhao zeta(5) Example X, and is explicitly cited for that restricted symmetry in the November author revision; no solution to this exact Example III question there. The MathDB page mentioning a zeta(5) seed and the same denominator is likewise a distinct source conjecture. Targeted exact searches on the arXiv identifier, authors and Example III Hilbert statement, including prior solution registries and publication metadata, did not find an earlier exact all-degree result. This is one conjecture (the C1.3 headline and C3.5 rigorous statement are the same), not a claim about the Hilbert dimension of the numeric MZV image, and not a claim about Example X.
