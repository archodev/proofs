# Adrianov’s elliptic-passport equality

**Result.** For every integer $n\ge0$, the number of connected dessins with the two ordered passports
$$
 (2^{2n+1}3;\;4^n3,2;\;4^n 5),qquad
 (2^{2n+1}3;\;4^n3,2;\;4^n 3,1^2)
$$
is the same. This is specifically Adrianov's 2022 clause (o), p. 177, in [On the number of dessins d'enfant with almost regular elliptic passports](https://keldysh.ru/dms/2022/dms-2022-52-adrianov.pdf). It does NOT answer the independently stronger [Bîsceanu MO518219](https://mathoverflow.net/questions/518219/can-adrianov-s-two-dessin-passports-be-matched-by-small-moves) requirement of an $O(\sqrt n)$ change in edge labels for a matched pair. This proof is mathematical with one exact finite linear-algebra certificate (below), not Lean-formalized. Priority search on the exact profiles, paper/title, author's later results, and MO518219 found no earlier proof of the equality; the latter source still calls it a conjecture. Engel's two earlier papers are essential prior general technology, not prior explicit evaluation of this clause. Treat the priority conclusion as bounded, not exhaustive.

## 1. Orbifold character brackets and exact low degree

Let $Q=e^{2\pi i\tau}$ and $x=Q^{1/4}$. The base elliptic orbifold has three ordered points of orders (2,4,4). Give a cover of degree (d) term (x^d) and weight (1/|\operatorname{Aut}|). Let ([\mu_2|\mu_4|\mu'_4]) denote the three lists of exceptions (the other cycles in each color all have length (2,4,4), respectively). We use connected series (C_D) and series (B_D) in which each connected component has an exception. The representation-theoretic sum for (B_D) is the sum over fixed 4-cores of fixed-core brackets of the product of the three central-character ratios (g_t), with constants depending on the core. This follows from the standard connection-coefficient formula and [Engel I](https://arxiv.org/html/1706.06738), Eq. (4), Propositions 4.10, 4.13, 4.20. Removing components without any exception is exactly the division by the empty-core denominator, since those components themselves carry the fully regular profiles. In particular the convention is weighted isomorphism classes of ordered passports, not labeled pairs.

For clarity, for a partition \(\lambda\) with (t)-core \(\kappa\), Engel I Eq. (4) gives the character ratio
$$
 g_t(\lambda;\mu)=
 \frac{t^{|\mu|/t}}{z_\mu}
 \sum_{\substack{\rho\vdash|\mu|\\\operatorname{core}_t\rho=\kappa}}
 \chi^\rho(\mu) \operatorname{sgn}_t(\rho)
 \prod_{r\bmod t}s^*_{\rho^{r/t}}(\lambda^{r/t}).
$$
Here (\operatorname{sgn}_t) is the rim-hook sign to the core, (z_\mu=\prod_j j^{m_j}m_j!), and (s^*_{(1)}(\nu)=|\nu|), (s^*_{\varnothing}=1). Thus if (|\mu|-|\kappa|=0) the ratio is constant, if the difference is (t) it is a linear form in the (t)-runner sizes, and if the maximum permitted core size is exceeded it is zero. In all profiles below no higher quotient degree occurs.

In all actual linear forms the sum of the runner coefficients is zero. The following small list gives exact certificates; entries are (rim signs; character values):
* (t=2,\ \kappa=(1),\ \mu=(3)): for shapes ((3),(1^3)), signs ((+,-)), characters ((1,1)).
* (t=4,\ \kappa=(1)): order the one-box 4-quotients by ((5),(3,2),(2,2,1),(1^5)), with rim signs ((+,-,+,-)). Character vectors for ((3,2),(5),(3,1,1)), respectively, are ((1,1,-1,-1),(1,0,0,1),(1,-1,-1,1)).
* (t=4,\ \kappa=\varnothing,\ \mu=(3,1)): the four 4-rim hooks ((4),(3,1),(2,1,1),(1^4)), signs ((+,-,+,-)), characters ((1,0,0,1)).
All these values follow directly by removing the listed cycle lengths with Murnaghan–Nakayama and can be reproduced with the character checker below. For the 2-runner linear form, on a fixed 4-core each 2-runner size is a constant plus twice the sum of its two same-parity 4-runner sizes. Indeed, moving a bead by four locations changes its 4-runner size by one and its 2-runner size by two, while preserving charges; start at the 4-core. Thus the zero-sum property persists among the four variables.

On any 4-core \(\eta\), the empty bracket is a holomorphic modular form on \(\Gamma(4)\) of weight (w_0=C_{-1}-C_0+\tfrac12\sum_r(C_{r-1}-C_r)^2) by [Engel II](https://arxiv.org/html/1809.07434), Proposition 7.15, where (C_r) counts occupied minus vacuum positions on the (r)-th runner of the integer abacus ({\eta_i-i}). In the cores below its values are
$$
\begin{array}{c|l}
w_0&\eta\\ \hline
0&\varnothing\\
1&(1),(2),(1,1)\\
2&(3),(1,1,1)\\
3&(2,1),(3,1,1)\\
4&(4,1),(2,1,1,1).
\end{array}
$$

**Exact specialized bracket bound.** A product of (k\le3) of the above zero-sum runner-size linear forms increases the mixed quasimodular weight by at most (k) beyond (w_0), not (2k). The generic theorem alone is not being used for this sharper bound. Here is the derivation. Under the fixed core the bosonic trace of [Engel II](https://arxiv.org/html/1809.07434#S7), Remark 7.12, Eq. (17), has operator \(\Psi_\eta R\), where \(\Psi_\eta=\exp(\sum_{m\ne0,r} M_r\alpha_m^{r/4}/m)\), \(M_r=C_{r-1}-C_r+\delta_{r0}-1/4\) and (R) is cyclic rotation of the four Fock factors. Weight each state further by (\exp(\sum_r t_r |\lambda^{r/4}|)) with (\sum_rt_r=0). In oscillator mode (m), set (S=\mathrm{diag}(s_r)), (s_r=Q^{m/4}e^{m t_r}). Represent (\alpha_{-m}^{r/4}) by multiplication by (z_r) and (\alpha_m^{r/4}) by (m\partial_{z_r}). Normal ordering the mode gives multiplication by (e^{a^Tz}) then translation by (b), up to a scalar independent of (t), where (a_r=-M_r/m), (b_r=M_r). If ((Pz)_r=z_{r+1}), the full deformed trace is the trace of
$$
 f(z)\longmapsto e^{a^TSz} f(PSz+Pb).
$$
The affine-composition trace identity is
$$
 \operatorname{tr}\{e^{u^Tz}f(Lz+v)\}=
 \frac{\exp(u^T(I-L)^{-1}v)}{\det(I-L)}.
$$
For example, obtain it by Gaussian Wick expansion of
(\pi^{-4}\int e^{-|z|^2+u^Tz+\bar z^T Lz+\bar z^Tv}\,dA(z))
in the normalized monomial basis. For sufficiently small (|s_r|) the diagonal-series interchange is justified by Gaussian domination: using the absolute values of all coefficients in the Bargmann pairing, sum the monomial kernels against the product Gaussian, whose integrand is bounded by an exponential of (-(1-\rho)|z|^2+O(|z|)) for (\rho<1). Equivalently the identity is formal in the small matrix entries, from the same Wick expansion; each coefficient of the (Q^{1/4}) product depends on finitely many modes after normalization. Translation to the fixed point ((I-L)^{-1}v), followed by a multiplication exponential conjugation, gives the same finite formula. Reverse rotation conventions reverse all cyclic intervals below and do not alter the weight inference.

Here ((PS)^4=Q^mI) and \(u^T(I-L)^{-1}v\) has terms (a_r M_{r+s}\prod_{j=0}^{s-1}s_{r+j}/(1-Q^m)) for (s=1,2,3,4). Determinants and all scalar normalizing factors cancel on dividing the inserted series by the uninserted fixed-core bracket. The resulting log is
$$
 -\sum_{m\ge1}\frac1m\sum_{r=0}^3\sum_{s=1}^3 M_rM_{r+s}
 \frac{Q^{ms/4}}{1-Q^m}
 \big(e^{m(t_r+\cdots+t_{r+s-1})}-1\big).
$$
The (s=4) term cancelled because (\sum t_r=0). A joint (k)-th derivative for zero-sum directions is therefore a linear combination of
(F_{k,s}=\sum_{m\ge1}m^{k-1} x^{ms}/(1-x^{4m}))
whose coefficients obey (A_{4-s}=(-1)^k A_s): complement the cyclic interval, starting at (r+s), and use (M_rM_{r+s}=M_{r+s}M_r). For odd (k=1,3), (F_{k,1}-F_{k,3}) is by geometric series the Eisenstein series whose positive-index coefficients are \(\sum_{d\mid n}\chi_{-4}(d)(n/d)^{k-1}\). At (k=1) it is the usual Jacobi two-squares theta series after adding a constant and rescaling; at (k=3) it is the standard (E_3(\chi_{-4},1)). These are weight (k) forms on $\Gamma_0(4)$ in (z=\tau/4), with nebentypus \(\chi_{-4}\); on \(\Gamma(4)\) in \(\tau\) their character is trivial, because (\gamma=(a,b;c,d)) conjugates to ((a,b/4;4c,d)) and (d\equiv1\pmod4). The weight-1 identification also follows directly from Jacobi's (r_2(n)=4\sum_{d\mid n}\chi_{-4}(d)). At (k=2), (F_{2,1}+F_{2,3}=L(x)-L(x^2)) and (F_{2,2}=L(x^2)-L(x^4)), where (L(y)=\sum_{n\ge1}\sigma_1(n)y^n). The differences are of mixed weight at most 2: for (k=1,2,4), (E_2(\tau/k)-(k)E_2(\tau)) is weight-2 modular on \(\Gamma(4)\) (the coefficient (k) cancels the standard (E_2) anomaly of the conjugated matrix). Cuspidal holomorphy here is standard for the character Eisenstein series and scaled (E_2) differences (also follows at rational cusps from their Fricke/quasi-transformation law). Exponentiating the logarithm proves the bound for products, since every mixed derivative is a sum of products of log derivatives whose orders sum to (k). Constant terms in the original linear forms only lower the bound.

## 2. Correct connected extraction

Write the main profiles as (T=[(3)|(3,2)|(5)]), (S=[(3)|(3,2)|(3,1,1)]). For both, 4-core size is (1) or (5). At core ((1)) the base weight is 1 and all at most three nonconstant factors have weight increase 1. The three possible 4-cores of size 5 are ((4,1),(3,1,1),(2,1,1,1)); the two outer ones have 2-core ((2,1)), so all factors are constant and (w_0=4), while ((3,1,1)) has 2-core ((1)), permitting only the one linear 2-factor atop (w_0=3). Thus both (B_T,B_S) have mixed weight at most 4.

Torus: on every component parity forces the unique odd exceptional cycle in each of the three colors to be present together or absent together. The exceptional 2-cycle in the second color cannot be on a different nonregular component, because with no odd exception it would give degree (2\bmod4) on that color and degree (0\bmod4) on the third. Thus (C_T=B_T).

Sphere: parity forces the exceptional 3-cycles of the first and second colors together. On a candidate component without them, let (c) mark the second-color 2-cycle, \(f\) mark the third-color 3-cycle, and (r\in\{0,1,2\}) be the number of third-color fixed points. Matching degrees gives (2c\equiv 3f+r\pmod4). The only nonempty choices are ((c,f,r)=(0,1,1),(1,0,2)); they cannot both occur, since the total number of fixed points is two. Therefore the only two disconnected splits after regular components are removed are
$$
 [\varnothing|\varnothing|(3,1)]\;\sqcup\;[(3)|(3,2)|(1)]
 quad\text{or}\quad
 [\varnothing|(2)|(1,1)]\;\sqcup\;[(3)|(3)|(3)].
$$
All four constituent profiles are individually connected after stripping regular components by the same parity check. Both products enter exactly once (distinct component profiles, and fixed points not labeled); one can see this directly because weighted combinatorial disjoint union of uniquely distinguishable types multiplies (1/|\operatorname{Aut}|). In the first pair, core \(\varnothing\) and core ((1)) give respective total weight bounds 1 and 3, by the zero-sum tables. In the second pair, cores of size 2 give weight 1 with no linear factors, and cores ((3),(2,1),(1^3)) give weight at most 3: first/last of base weight 2 can contribute one linear 2-runner factor, middle of weight 3 has none. Thus subtracting the two products proves mixed weight at most 4 for (C_S). (The full disconnected masses are not equal; transitivity handling is indispensable.)

Both connected series are actually integer counts. Any automorphism of a transitive permutation pair acts semiregularly, since fixing any letter forces it to fix that letter's whole orbit. It preserves the unique 2- and 3-cycles of the second color, so its order divides both 2 and 3. Hence the automorphism group is trivial.

## 3. Exact finite modular certificate

Let (X=\theta_2(\tau)^2), (Y=\theta_3(\tau)^2+\theta_4(\tau)^2), (Z=\theta_3(\tau)^2-\theta_4(\tau)^2). They have weight 1 on \(\Gamma(4)\), with T-eigenvalues (i,1,-1) respectively, and (YZ=X^2) by Jacobi's identity. Details: the standard square-theta slash transformations are ((\theta_2^2,\theta_3^2,\theta_4^2)|_1T=(i\theta_2^2,\theta_4^2,\theta_3^2)) and (|_1 S=-i(\theta_4^2,\theta_3^2,\theta_2^2)). The normal closure of (T^4) in (SL_2(\mathbb Z)) is \(\Gamma(4)\): the quotient modulo its center is bounded by the (2,3,4) spherical triangle group of order 24, so the quotient order is at most 48, and reduction onto (SL_2(\mathbb Z/4)) realizes 48 and kills the normal closure. These transformations prove modularity and cusp holomorphy. The index of projective \(\Gamma(4)\) is 24; the modular valence formula bounds order in (x) at infinity by (2k) for weight (k), valid for odd (k) as well by squaring. On the other hand, the (2k+1) functions (X^\epsilon Y^aZ^b), (\epsilon=0,1), (a+b+\epsilon=k), have distinct leading (x)-orders (\epsilon+2b). They form a basis by this valence bound.

By the standard quasimodular ring (M(\Gamma(4))[E_2]), the T-eigenvalue-(i) subspace in weight at most 4 is spanned by exactly these eight monomials, in the following order:
$$
 X;\;XY;\;XY^2;\;XY^3;\;XZ^2;\;XYZ^2;\;XE_2;\;XYE_2.
$$
The T-eigenvalue applies to both connected series because the only allowed degrees are (4n+5). For these eight functions the coefficient matrix at (x^1,x^5,\ldots,x^{29}) is
$$
\begin{pmatrix}
4&8&16&32&0&0&4&8\\
8&48&160&448&256&512&-88&-144\\
4&104&656&2720&512&3072&-476&-1624\\
8&112&1440&9408&1280&8704&-1048&-6608\\
8&144&2080&21056&2560&19456&-1912&-15984\\
0&256&3072&35840&3072&38912&-3072&-30464\\
12&248&5296&59616&5120&63488&-4308&-53704\\
8&240&7072&103104&6400&96768&-6040&-87120
\end{pmatrix}.
$$
Its exact determinant is (-4482558809911421042688). Thus agreement at these eight coefficients implies equality in the whole span. Degree 1 vanishes by the profiles; degrees 5 through 29 concern (n=0,\ldots,6) and both give (1,8,27,64,128,216,343), as already recorded by Adrianov and independently replayed with the explicit character code below. The equality follows for all (n). Independent extended finite replay through (n=12) gives
(1,8,27,64,128,216,343,528,729,1000,1379,1728,2197), not needed for the proof.

## 4. Independent exact finite replay

The following Python uses the beta-number rim-hook rule with the current positive partition length (all permitted removals fit this beta-number representation), Frobenius's connection coefficient, and marked-letter connected extraction. In the last step, the component containing an independently marked letter has size (e), supplying the factor (e/d); the remainder is unrestricted. No additional binomial factors on repeated conjugacy-cycle lengths arise: splitting the marked component and the rest determines those types, and labeled-to-orbit normalization via (1/d!) gives exactly the product of masses. To audit only what is needed set the final loop upper bound to 7 (or lower for quick checks).

```python
from functools import lru_cache
from math import factorial,prod
from fractions import Fraction
from collections import Counter
@lru_cache(None)
def parts(n,m=None):
 if n==0:return ((),)
 if m is None or m>n:m=n
 return tuple((i,)+p for i in range(m,0,-1) for p in parts(n-i,i))
@lru_cache(None)
def hookrim(l,k):
 L=len(l)
 B=[a+L-i-1 for i,a in enumerate(l)]
 seen=set(B)
 ans=[]
 for i,b in enumerate(B):
  c=b-k
  if c<0 or c in seen:continue
  j=i+1
  while j<L and B[j]>c:j+=1
  BB=B[:i]+B[i+1:j]+[c]+B[j:]
  new=[b-L+i+1 for i,b in enumerate(BB)]
  while new and new[-1]==0:new.pop()
  ans.append((tuple(new),(-1)**(j-i-1)))
 return tuple(ans)
@lru_cache(None)
def ch(l,u):
 if not u:return int(not l)
 if not l:return 0
 return sum(s*ch(a,u[1:]) for a,s in hookrim(l,u[0]))
@lru_cache(None)
def hp(l):
 return prod(v-i+sum(w>i for w in l[j+1:]) for j,v in enumerate(l) for i in range(v))
def z(t):
 c=Counter(t)
 return prod(t**k*factorial(k) for t,k in c.items())
def pack(d,A,B,C,F,R,five):
 if (d-3*A)<0 or (d-3*A)%2:return None
 if (d-3*B-2*C)<0 or (d-3*B-2*C)%4:return None
 m=5 if five else 3
 if (d-m*F-R)<0 or (d-m*F-R)%4:return None
 a=(3,)*A+(2,)*((d-3*A)//2)
 b=(4,)*((d-3*B-2*C)//4)+(3,)*B+(2,)*C
 c=tuple(sorted((4,)*((d-m*F-R)//4)+(m,)*F+(1,)*R,reverse=True))
 return a,b,c
@lru_cache(None)
def mass(d,A,B,C,F,R,five):
 P=pack(d,A,B,C,F,R,five)
 if P is None:return 0
 a,b,c=P
 if not d:return 1
 total=0
 for l in parts(d):
  v=ch(l,a)
  if not v:continue
  w=ch(l,b)
  if not w:continue
  u=ch(l,c)
  if u:total+=v*w*u*hp(l)
 return Fraction(total,z(a)*z(b)*z(c))
@lru_cache(None)
def conn(d,A,B,C,F,R,five):
 if not d:return 0
 if pack(d,A,B,C,F,R,five) is None:return 0
 T=mass(d,A,B,C,F,R,five)
 for e in range(1,d):
  for a in range(A+1):
   for b in range(B+1):
    for c in range(C+1):
     for f in range(F+1):
      for r in range(R+1):
       if pack(e,a,b,c,f,r,five) and pack(d-e,A-a,B-b,C-c,F-f,R-r,five):
        x=conn(e,a,b,c,f,r,five)
        if x:T-=Fraction(e,d)*x*mass(d-e,A-a,B-b,C-c,F-f,R-r,five)
 return T
for n in range(7):
 d=4*n+5
 T=conn(d,1,1,1,1,0,True)
 S=conn(d,1,1,1,1,2,False)
 print(n,d,T,S,T-S,len(parts(d)),ch.cache_info(),flush=True)
 if T!=S:break
```

## 5. Explicit enumeration and second replay

Solving the same eight-by-eight rational system gives the common generating function
$$
 C_T(\tau)=C_S(\tau)=\frac{X}{3072}\big((Y-2)Y^2+(7Y-2)Z^2+(8-4Y)E_2(\tau)\big).
$$
Here \(E_2=1-24\sum_{n\ge1}\sigma_1(n)Q^n\), and coefficients are read at \(x^{4n+5}\). It gives the same independent counts through \(n=12\). The first one is at \(x^5\), not at \(x^1\).

The theta/determinant replay requires Python and SymPy:

```python
from sympy import Matrix
M=30
def mul(a,b):
 return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(M)]
one=[1]+[0]*(M-1)
def power(a,n):
 b=one
 for i in range(n): b=mul(b,a)
 return b
u,v,w=[0]*M,[0]*M,[0]*M
for n in range(-M,M+1):
 if (e:=2*n*(n+1))<M: u[e]+=1
 if (e:=2*n*n)<M:
  v[e]+=1
  w[e]+=(-1 if n%2 else 1)
X=[0]+mul(u,u)[:-1]
v,w=mul(v,v),mul(w,w)
Y=[a+b for a,b in zip(v,w)]
Z=[a-b for a,b in zip(v,w)]
E2=one.copy()
for n in range(1,(M+3)//4):
 E2[4*n]=-24*sum(j for j in range(1,n+1) if n%j==0)
fs=([mul(X,power(Y,i)) for i in range(4)]
    +[mul(mul(X,power(Y,i)),power(Z,2)) for i in range(2)]
    +[mul(mul(X,power(Y,i)),E2) for i in range(2)])
A=Matrix([[f[4*n+1] for f in fs] for n in range(8)])
assert A.det()==-4482558809911421042688
counts=Matrix([0,1,8,27,64,128,216,343])
print(list(A.inv()*counts))
```
