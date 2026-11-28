# Random Dirichlet parameters: explicit moments, densities, and sharp face tails

**Primary:** Did, [MO55147, “On random Dirichlet distributions”](https://mathoverflow.net/questions/55147/on-random-dirichlet-distributions), 2011. With \(d\ge2\), \(a_i,b_i>0\), \(U\sim\operatorname{Dir}(a)\), and \(X\mid U\sim\operatorname{Dir}(b_iU_i:i\in[d])\), the post asks for explicit densities in nontrivial cases or reasonably explicit mixed integer moments. It gives only the \(d=2,a=b=(1,1)\) logistic-Cauchy example. The formulas below answer both routes, with no restriction on the positive parameters for moments or the convergent density expansion. They also determine sharp multivariate face tails and show that the model parameters are identifiable.

**Priority screen.** The live official Stack Exchange API confirmed zero answers and zero comments (independent parent check). the raw string 55147 appeared only as digits inside unrelated notes. Exact title/URL, Left To Solve, and searches for hierarchical/mixed Dirichlet random parameters and Lauricella moments found relevant standard ingredients but no matching full formulas. [Teh–Jordan–Beal–Blei, Hierarchical Dirichlet Processes (2006)](https://www.cs.columbia.edu/~blei/papers/TehJordanBealBlei2006a.pdf) explicitly contains the finite common-scale hierarchy, its urn combinatorics are prior, and that specialization is not asserted to be new. [Lakhani, The Scaled Dirichlet Distribution (2026), definition 1 and lemma 1](https://arxiv.org/html/2611.25136v1) derives established Lauricella formulas for \(W_i=b_iU_i/(\sum_j b_jU_j)\), which is the conditional mean of this question's \(X_i\), not the second Dirichlet draw. Accordingly it overlaps at the first moment but does not give the following all-degree second-level moments, density or face formulas. This is a bounded priority screen, not a claim of an exhaustive search.

## 1. All integer moments: finite Lauricella sum

Set \(A=\sum_i a_i\), \(B=\sum_i b_iU_i\), \(\beta=\max_i b_i\), and \(\beta_-=\min_i b_i>0\). Write \((v)_r=v(v+1)\cdots(v+r-1)\) for a rising factorial and \(\left[{n\atop k}\right]\) for an unsigned Stirling number of the first kind, i.e. \((v)_n=\sum_k\left[{n\atop k}\right]v^k\).

For a nonnegative integer vector \(n=(n_i)\), use \(N=\sum_i n_i\). If \(N=0\) the moment \(M_n=1\). Otherwise, for each \(0\le k_i\le n_i\) put \(K=\sum_i k_i\), \(\alpha_i=a_i+k_i\), and
\[
w_k=\frac{\prod_i \left[{n_i\atop k_i}\right]\,b_i^{k_i}(a_i)_{k_i}}{(A)_K}.
\]
Choose \(h\) with \(b_h=\beta\). Then
\[
\boxed{
 M_n=\frac1{(N-1)!}\sum_{0\le k_i\le n_i} w_k
 \sum_{j=0}^{N-1}\frac{(-1)^j\binom{N-1}{j}}{\beta+j}
 F_D^{(d-1)}\!\left(1;(\alpha_i)_{i\ne h};A+K;
            \left(\frac{\beta-b_i}{\beta+j}\right)_{i\ne h}\right). }\tag{1}
\]
One may retain variables of value 0 (including tied maxima) or omit them. For d=2 this is the Gauss hypergeometric function, for d=3 the Appell \(F_1\), and for common b all the special-function factors are 1, leaving the simpler \(M_n=\sum_k w_k/(b)_N\).

Proof. Conditional Dirichlet integration gives the mixed moment \(\prod_i(b_iU_i)_{n_i}/(B)_N\). Expanding the numerator and absorbing \(\prod U_i^{k_i}\) against the density changes its parameters from a to \(\alpha=a+k\) and multiplies by \(\prod(a_i)_{k_i}/(A)_K\). Use the partial fraction identity
\[
\frac{1}{(B)_N}=\frac1{(N-1)!}\sum_{j=0}^{N-1}
              \frac{(-1)^j\binom{N-1}{j}}{B+j},
\]
whose coefficients are the residues at −j (or integrate \(s^{B-1}(1-s)^{N-1}\)). For a tilted Dirichlet vector, set \(z_i=(\beta-b_i)/(\beta+j)\) and expand
\[
\frac1{B+j}=\frac1{\beta+j}\sum_{\ell\ge0}\left(\sum_{i\ne h}z_i U_i\right)^\ell .
\]
All \(z_i\in[0,1)\), and the series is uniformly absolutely convergent. Multinomial expansion and \(\mathbb E_\alpha[U^p]=\prod(\alpha_i)_{p_i}/(|\alpha|)_{|p|}\) give exactly
\[
F_D^{(r)}(s;c_1,\ldots,c_r;t;z)
=\sum_{p_i\ge0}\frac{(s)_{|p|}}{(t)_{|p|}}
                 \prod_{i=1}^r\frac{(c_i)_{p_i}z_i^{p_i}}{p_i!},
\]
with \(s=1\). This proves (1) and states explicitly the sole special function used.

If the question's “integer” exponents are literally allowed to be negative, any \(n_i<0\) gives \(M_n=+\infty\). Indeed \(\Pr(b_iU_i\le -n_i)>0\). For any such U, in the conditional Dirichlet integral one can let \(x_i\downarrow0\) while confining the ratios of every other coordinate to a compact set in the relative interior of the opposite face. The remaining factors are then bounded away from zero, and the exponent at \(x_i\) is at most −1. Thus the conditional integral diverges, and Tonelli applies to the nonnegative integrand. This works even if other exponents are positive. The nonnegative mixed moments uniquely specify the law because polynomials are uniformly dense in continuous functions of the compact closed simplex.

## 2. Nonnegative computational expansion with certified truncation

The finite formula (1) may exhibit cancellation. Let \(q_i=1-b_i/\beta\in[0,1)\), \(q=\max_i q_i<1\), and \(Y=\sum_i q_iU_i=1-B/\beta\). Define the complete homogeneous coefficients \(h_\ell\) by
\[
\sum_{\ell\ge0}h_\ell t^\ell=\prod_{j=0}^{N-1}(1-c_j t)^{-1},
\qquad c_j=\beta/(\beta+j).
\]
Then
\[
M_n=\frac1{(\beta)_N}\sum_k w_k\sum_{\ell\ge0} h_\ell
   \frac{\ell!}{(A+K)_\ell}
   \sum_{|p|=\ell}\prod_i\frac{(\alpha_i)_{p_i}q_i^{p_i}}{p_i!}. \tag{2}
\]
In fact \(1/(B)_N=(\beta)_N^{-1}\sum_{\ell}h_\ell Y^\ell\) and the inner sum computes tilted \(\mathbb E Y^\ell\). Everything is nonnegative. If \(q<\rho<1\), truncating after \(\ell=L\) leaves absolute error at most
\[
(q/\rho)^{L+1}(1-\rho)^{-N}.
\]
Indeed \(\sum_{\ell>L} h_\ell Y^\ell\le(q/\rho)^{L+1}\sum_\ell h_\ell \rho^\ell\le(q/\rho)^{L+1}(1-\rho)^{-N}\) pointwise, and the outside prefactor \(\sum_k w_k/(\beta)_N\le M_n\le1\). For q=0 only \(\ell=0\) is needed. Rational parameters permit exact rational partial sums and bounds. For example \(a=(1,1),b=(1,2)\) gives \(E X_1=2\log2-1\), which also follows by one-variable integration.

## 3. Explicit densities

### Simple finite-function families in d=2

First take \(b_1=b_2=1\) with arbitrary \(a_1,a_2>0\). For \(x=X_1\) write \(\ell=\log(x/(1-x))\). Euler's reflection identity gives
\[
\boxed{f_{X_1}(x)=\frac1{\pi x}\operatorname{Im}
 {}_1F_1(a_1;a_1+a_2;\ell+i\pi),\quad0<x<1.}\tag{3}
\]
Indeed the conditional kernel is \(x^{-1}e^{\ell u}\sin(\pi u)/\pi\), and taking its expectation over \(U_1\sim\operatorname{Beta}(a_1,a_2)\) gives (3), using the ordinary exponential series and beta moments to define \({}_1F_1\). If \(a_1,a_2\) are positive integers, replace \({}_1F_1(a_1;a_1+a_2;z)\) by the elementary finite derivative expression
\[
\frac1{\mathrm B(a_1,a_2)}D^{a_1-1}(1-D)^{a_2-1}\frac{e^z-1}{z},
\qquad D=d/dz.
\]
Integration of \(u^{a_1-1}(1-u)^{a_2-1}e^{zu}\) differentiating under the integral proves this expression, with a removable singularity at \(z=0\). The primary's \(a_1=a_2=1\) value follows as \(1/[x(1-x)(\pi^2+\ell^2)]\).

A further finite special-function family is \(b_1=b_2=p\in\mathbb Z_{>0}\), \(a_1,a_2\in\mathbb Z_{>0}\). Substitute \(v=pU_1\); Euler reflection and gamma recurrence give
\[
f_{X_1}(x)
=\frac{(p-1)!(1-x)^{p-1}}{\pi x\,p^{a_1+a_2-1}\mathrm B(a_1,a_2)}
 \int_0^p e^{\ell v}\sin(\pi v)
            \frac{v^{a_1-1}(p-v)^{a_2-1}}{\prod_{j=1}^{p-1}(j-v)}\,dv .
\]
All the apparent singularities cancel. Partial fractions of the rational function have a polynomial part (integrated by finite derivatives of \((e^{pz}-1)/z\) at \(z=\ell+i\pi\)) and terms \(C_j/(j-v)\). The corresponding latter integrals equal
\[
(-1)^{j+1}e^{\ell j}\operatorname{Im}
 \{E((p-j)(\ell+i\pi))-E(-j(\ell+i\pi))\},\qquad
 E(z)=\sum_{r\ge1}z^r/(r\,r!).
\]
This follows by shifting \(v\mapsto v-j\) and integrating the imaginary part of \((e^{zv}-1)/v\). Thus each case has a finite elementary/exponential-integral expression, with no new integration required.

### Convergent series for all positive parameters and interior x

For arbitrary parameters, define coefficients by
\[
\Gamma(\beta(1-y))=\sum_{\ell\ge0}g_\ell y^\ell,\qquad
\frac{\exp(b_i v\log x_i)}{\Gamma(b_i v)}=\sum_{r\ge0}h_{i,r}v^r,
\]
where \(g_\ell=(-\beta)^\ell\Gamma^{(\ell)}(\beta)/\ell!\). The second is an entire power series in v (values at gamma poles use the zero of reciprocal gamma). For \(x_i>0,\sum x_i=1\), the density with respect to the usual \(d-1\) free coordinates is
\[
\boxed{
f_X(x)=\left(\prod_i x_i^{-1}\right)
 \sum_{\ell\ge0}g_\ell\sum_{|m|=\ell}
 \frac{\ell!}{\prod m_i!}\prod_i q_i^{m_i}
 \sum_{r_i\ge0}\left(\prod_i h_{i,r_i}\right)
    \frac{\prod_i(a_i)_{m_i+r_i}}{(A)_{\ell+|r|}}.
}\tag{4}
\]
To see this, start from the conditional density written as \(\prod x_i^{-1}\) times \(\Gamma(\beta(1-Y))\prod_i \exp(b_iU_i\log x_i)/\Gamma(b_iU_i)\), expand all factors, and take the usual Dirichlet monomial moments. Absolute convergence and termwise expectation follow because \(\Gamma(\beta(1-y))\) is analytic on \(|y|<1\), \(0\le Y\le q<1\), and each entire factor converges absolutely uniformly for \(|v|\le1\). The same argument gives locally uniform convergence in x in the open simplex, with geometric degree tails by choosing a Cauchy circle of radius in \((q,1)\) for the first factor and radius \(>1\) for the entire ones. No conditional integration survives in (4).

## 4. Exact logarithmic face asymptotics

For any nonempty proper subset \(J\subsetneq[d]\), let \(C=[d]\setminus J\) and \(A_C=\sum_{i\in C}a_i\). If \(t_i\to\infty\) independently for \(i\in J\) (no comparable-growth condition is needed), then
\[
\boxed{\Pr(X_i\le e^{-t_i}\text{ for all }i\in J)
 \sim \frac{\Gamma(A)}{\Gamma(A_C)}\prod_{i\in J}(b_it_i)^{-a_i}.}\tag{5}
\]
Let \(x_i\downarrow0\) for \(i\in J\). With \(Y_i=X_i/(1-\sum_{j\in J}X_j)\) for \(i\in C\), the joint density of \((X_J,Y_C)\) at \((x_J,y_C)\) for fixed relative-interior \(y_C\) satisfies
\[
f_{X_J,Y_C}(x_J,y_C)
 \sim f_{a_C,b_C}(y_C)\frac{\Gamma(A)}{\Gamma(A_C)}
    \prod_{i\in J}\frac{a_i}
         {b_i^{a_i}x_i[\log(1/x_i)]^{a_i+1}}. \tag{6}
\]
Here \(f_{a_C,b_C}\) is the density of the same model restricted to the parameter sub-vectors on C. When \(|C|=1\), the Y coordinate is absent and its density factor is interpreted as 1.

Proof of (5). Let \(\beta_i=b_iU_i\), \(B_C=\sum_{i\in C}\beta_i\). Conditional on U, aggregate the remaining mass into the single C cell. On \(x_i\le e^{-t_i}\), the factor \((1-\sum_{i\in J}x_i)^{B_C-1}\) in this aggregated Dirichlet density is \(1+O(\sum_{i\in J}e^{-t_i})\) uniformly in U, because \(-1\le B_C-1\le \beta-1\). Direct integration of the other factors gives the conditional probability
\[
(1+o(1))\frac{\Gamma(B)}{\Gamma(B_C)\prod_{i\in J}\Gamma(1+\beta_i)}
               e^{-\sum_{i\in J} b_i t_i U_i}.
\]
The gamma prefactor is a continuous bounded function on the closed U simplex, using \(1/\Gamma(0)=0\) and \(B\ge\beta_->0\). It equals 1 on the face \(U_J=0\). Given \(U_J=u\) with \(r=\sum_{i\in J}u_i\), the remaining coordinates are \((1-r)V\) with \(V\sim\operatorname{Dir}(a_i:i\in C)\) independent of u. Thus after averaging over V the prefactor is still bounded and continuous with value 1 at \(u=0\). The density in u is \(\Gamma(A)/[\Gamma(A_C)\prod_{i\in J}\Gamma(a_i)]\) times \((1-r)^{A_C-1}\prod u_i^{a_i-1}\). Applying the Laplace lemma below with \(\lambda_i=b_i t_i\) gives (5).

Proof of (6). Conditional coordinates \((x_J,y_C)\) insert the factor \((1-\sum x_J)^{B_C-1}\) by the Jacobian, again \(1+o(1)\) uniformly in U. Factoring \(\prod_{i\in J}x_i^{-1} b_i u_i e^{-b_i u_i\log(1/x_i)}\) out of the remaining kernel leaves
\[
H(u,V)=\Gamma(B)
     \prod_{i\in J}\frac1{\Gamma(1+b_i u_i)}
     \prod_{i\in C}\frac{y_i^{\beta_i-1}}{\Gamma(\beta_i)}.
\]
It is bounded continuous in \((u,V)\) on the corresponding closed simplexes for fixed \(y_C\) in the relative interior. At \(u=0\), its expectation over V is precisely \(f_{a_C,b_C}(y_C)>0\) (or 1 for a singleton C). Apply the same Laplace lemma with powers \(a_i+1\) instead of \(a_i\); \(\Gamma(a_i+1)/\Gamma(a_i)=a_i\) gives (6). This reasoning also gives uniformity for \(y_C\) in compact subsets of its relative interior, which is all that is asserted here.

**Laplace lemma.** Let \(c>0,\alpha_i>0\); integrate a bounded \(G(u)\) continuous at 0 against \((1-\sum u_i)^{c-1}\prod_i u_i^{\alpha_i-1} e^{-\lambda_i u_i}\) on the open simplex \(\sum u_i<1\). Multiplication by \(\prod_i\lambda_i^{\alpha_i}\) makes the integral tend to \(G(0)\prod_i\Gamma(\alpha_i)\) as every \(\lambda_i\to\infty\). On \(\sum u\le1/2\), scale each coordinate separately and apply dominated convergence with the integrable product of gamma kernels; the prefactor is bounded there. The complementary region is covered by regions \(u_i\ge \delta=1/(2|J|)\). On each such region, bound \(u_i^{\alpha_i-1}\) by a constant and \(e^{-\lambda_i u_i}\le e^{-\lambda_i\delta}\); integrating in \(u_i\) contributes at most \(1/c\) from the simplex-boundary factor. Then extend the other coordinate integrals to their positive orthant. After rescaling the bound is \(O(\lambda_i^{\alpha_i}e^{-\lambda_i\delta})\). This controls even arbitrarily unequal rates.

Taking singleton J in (5) identifies all parameters: the logarithmic tail exponent in marginal i is \(a_i\), and its leading constant is \(\Gamma(A)/[\Gamma(A-a_i)b_i^{a_i}]\), so all \(b_i\) become determined after recovering the a vector. These log tails also exclude equality to any ordinary Dirichlet law with positive fixed parameters.

## 5. Reproducible checks

Exact-rational common-b moments are checked against an independent local-repeat versus fresh-base predictive dynamic program. Unequal-b d=2 moments are checked by high-precision conditional beta quadrature and also with exact rational partial sums using (2) and its proved tail estimate. Special density (3) is checked by quadrature; the asymptotic statements themselves use the analytic lemmas above.

```python
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, prod
import mpmath as mp

def rising(x,n): return prod(x+j for j in range(n))
@lru_cache(None)
def stir(n):
    if not n: return (1,)
    r=stir(n-1)
    return ((n-1)*r[0],)+tuple(r[i-1]+(n-1)*r[i] for i in range(1,n))+(1,)

def common(a,b,n):
    N=sum(n); A=sum(a)
    return sum(prod(Q(stir(ni)[k])*b**k*rising(ai,k)
                    for ai,ni,k in zip(a,n,ks))/rising(A,sum(ks))
               for ks in product(*(range(ni+1) for ni in n)))/rising(b,N)

def predictive(a,b,n):
    '''Independent exact recursion by local-repeat versus fresh-base draws.'''
    A=sum(a); K=len(a); states={(0,)*K:Q(1)}
    seen=[0]*K; j=0
    for i,ni in enumerate(n):
        for _ in range(ni):
            new=defaultdict(Q)
            for k,p in states.items():
                new[k]+=p*seen[i]/(b+j)
                ell=list(k); ell[i]+=1
                new[tuple(ell)]+=p*b/(b+j)*(a[i]+k[i])/(A+sum(k))
            seen[i]+=1; j+=1; states=new
    return sum(states.values())

def rational_series_2d(a,b,n,L):
    '''Terms through z^L of the positive denominator expansion.'''
    N=sum(n); A=sum(a); bs=max(b); q=1-min(b)/bs
    if N==0: return Q(1)
    small=b.index(min(b))
    cs=[bs/(bs+j) for j in range(N)]
    h=[Q(1)]+[Q(0)]*L
    for c in cs:
        for ell in range(1,L+1):
            h[ell]+=c*h[ell-1]
    out=Q(0)
    for ks in product(*(range(ni+1) for ni in n)):
        al=tuple(ai+k for ai,k in zip(a,ks))
        w=prod(Q(stir(ni)[k])*bi**k*rising(ai,k)
               for ni,k,bi,ai in zip(n,ks,b,a))/rising(A,sum(ks))
        out+=w*sum(h[ell]*q**ell*rising(al[small],ell)/rising(sum(al),ell)
                   for ell in range(L+1))
    return out/rising(bs,N)

def to_mp(q): return mp.mpf(q.numerator)/q.denominator

def mixed2(a,b,n):
    A=sum(a); N=sum(n); bs=max(b); sm=b.index(min(b))
    if N==0: return mp.mpf(1)
    S=mp.mpf(0)
    for k in product(*(range(ni+1) for ni in n)):
        al=[to_mp(ai)+ki for ai,ki in zip(a,k)]
        w=prod(stir(ni)[ki]*to_mp(bi)**ki*rising(to_mp(ai),ki)
               for ni,ki,bi,ai in zip(n,k,b,a))/rising(to_mp(A),sum(k))
        S+=w*sum((-1)**j*mp.binomial(N-1,j)/to_mp(bs+j)
                 *mp.hyp2f1(1,al[sm],sum(al),to_mp((bs-min(b))/(bs+j)))
                 for j in range(N))
    return S/factorial(N-1)

if __name__=='__main__':
    ct=0
    for a,b in [((Q(1),Q(1)),Q(1)),((Q(1,3),Q(5,2)),Q(2,3)),
                ((Q(3,2),Q(7,4),Q(5,6)),Q(9,8)),
                ((Q(2),Q(1,11),Q(3,2),Q(4)),Q(2,7))]:
        for n in product(range(7),repeat=len(a)):
            if sum(n)<=6:
                assert common(a,b,n)==predictive(a,b,n)
                ct+=1
    print('exact common-scale recursions',ct)
    mp.mp.dps=65
    ct=0
    for a,b in [((Q(2),Q(3)),(Q(2,3),Q(5,4))),
                ((Q(1),Q(1)),(Q(1),Q(2))),
                ((Q(3,2),Q(5,2)),(Q(5,3),Q(6,5)))]:
        for n in product(range(5),repeat=2):
            if sum(n)>4: continue
            N=sum(n)
            f=lambda u: (u**(to_mp(a[0])-1)*(1-u)**(to_mp(a[1])-1)
                         /mp.beta(*map(to_mp,a))
                         *rising(to_mp(b[0])*u,n[0])*rising(to_mp(b[1])*(1-u),n[1])
                         /rising(to_mp(b[0])*u+to_mp(b[1])*(1-u),N))
            exact=mp.quad(f,[0,mp.mpf('.5'),1])
            val=mixed2(a,b,n)
            assert abs(exact-val)<mp.mpf('1e-60')
            p=to_mp(rational_series_2d(a,b,n,85))
            q=1-min(b)/max(b)
            rp=(q+1)/2
            tail=to_mp((q/rp)**86/(1-rp)**N)
            assert p-mp.mpf('1e-61')<=val<=p+tail+mp.mpf('1e-61')
            ct+=1
    assert abs(mixed2((Q(1),Q(1)),(Q(1),Q(2)),(1,0))-(2*mp.log(2)-1))<mp.mpf('1e-60')
    print('unequal-scale quadrature & exact-rational partial sums',ct)
    ct=0
    for a in [(1,1),(3,2),(2,4),(7,3)]:
        for x in map(mp.mpf,['.03','.2','.5','.67','.99']):
            t=mp.log(x/(1-x))
            f1=mp.im(mp.hyp1f1(a[0],sum(a),t+1j*mp.pi))/(mp.pi*x)
            f2=mp.quad(lambda u: u**(a[0]-1)*(1-u)**(a[1]-1)
                       *mp.exp(t*u)*mp.sin(mp.pi*u),[0,1])/(mp.pi*x*mp.beta(*a))
            assert abs(f1-f2)<mp.mpf('1e-60')
            ct+=1
    print('Kummer density quadrature',ct)
```

Replay passed: 350 exact-rational common-scale dynamic program comparisons; 45 unequal-scale mixed moments checked against independent 65-digit quadrature and exact-rational positive-series enclosures; 20 Kummer density quadrature comparisons. The independent quadrature checks are illustrative; the exact moment and error theorems above are analytic.
