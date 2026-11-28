# Exact degree of the cyclotomic sign product

**Status: complete affirmative proof of MO514879's stated degree conjecture, in fact all positive \(n\).** The separate rational specialization irreducibility conjecture, which is what would give the exact algebraic degree of a logarithmic integral constant, is not claimed here.

## Exact statement and priority

John C, September 3, 2026, [MO514879](https://mathoverflow.net/questions/514879/degree-of-a-polynomial-defined-by-a-product-over-all-sign-choices), asks to show for odd \(n\) that
\[
F_n(x,y)=\prod_{c\in\{\pm1\}^n}\left(y-\prod_{m=0}^{n-1}(x^{1/n}+c_m\sqrt{x^{2/n}-\zeta^m})\right)
\quad\text{has}\quad
\deg_x F_n=\binom{n-1}{(n-1)/2},
\]
where \(\zeta=e^{2\pi i/n}\). John C's separate linked [MO514686](https://mathoverflow.net/questions/514686/algebraic-degree-of-a-constant-defined-by-a-logarithmic-cosine-integral) asks for the degree of the real logarithmic integral constant \(\alpha_n\) and discusses \(F_n(x,2^n)\), not merely the degree of the bivariate polynomial. The direct primary page for MO514879 displays zero answers; its indexed title/source ID and mathematics plus Left to Solve, Halmos, and TruReTuring searches revealed no exact prior proof. The internal research corpus had no earlier exact ID or exact title match before this note. This is a targeted check, not an assertion of exhaustive priority.

## Proof

Let \(u\) be an indeterminate, work first over \(k=\mathbb Q(\zeta)\), and use auxiliary symbols \(s_m\) satisfying \(s_m^2=u^2-\zeta^m\). Define \(R_S(u)=\prod_{m\in S}(u+s_m)\prod_{m\notin S}(u-s_m)\) for \(S\subseteq\{0,\dots,n-1\}\), and \(G(u,y)=\prod_S(y-R_S(u))\). First form the product formally with the \(s_m\) independent: it is even in each symbol, because changing its sign merely permutes the factors. Thus after substituting for their squares the product lies in \(\mathbb Z[\zeta][u,y]\). Each automorphism of \(k/\mathbb Q\) permutes the \(\zeta^m\) and hence permutes the sign patterns; \(G\) consequently lies in \(\mathbb Z[u,y]\). For \(u\mapsto\zeta u\) take \(s_m\mapsto\zeta s_{m-2}\) with indices mod \(n\). This preserves the defining squared expressions, and each inner product acquires only the total scalar \(\zeta^n=1\) while its sign pattern is permuted. Thus \(G(\zeta u,y)=G(u,y)\), so only powers of \(u\) divisible by \(n\) occur. There is a unique \(F_n\in\mathbb Z[x,y]\) with \(G(u,y)=F_n(u^n,y)\); it is the sign product in the question. This also shows that choices of branches for the radicals and the \(n\)th root of \(x\) do not affect the result.

Now compute leading terms formally at \(u=\infty\), in the Laurent series field \(k(y)((u^{-1}))\), choosing all \(s_m=u(1-\zeta^m/u^2)^{1/2}\) with binomial-series constant \(1\). Then
\[
u+s_m=2u+O(u^{-1}),\qquad
u-s_m=\frac{\zeta^m}{2u}+O(u^{-3}),
\quad
R_S(u)= c_S u^{2|S|-n}(1+O(u^{-2})),
\]
where \(c_S=2^{2|S|-n}\prod_{m\notin S}\zeta^m\ne0\). For \(d_S=2|S|-n\), the leading term of \(y-R_S\) is \(-c_Su^{d_S}\) if \(d_S>0\), \(y\) if \(d_S<0\), or \(y-c_S\) if \(d_S=0\). The product of these leading coefficients is nonzero because \(y\) is an indeterminate and the coefficient ring is a domain. Therefore
\[
\deg_u G=\sum_{j>n/2}(2j-n)\binom{n}{j}
=n\sum_{j>n/2}\left[\binom{n-1}{j-1}-\binom{n-1}{j}\right]
=n\binom{n-1}{\lfloor n/2\rfloor}.
\]
Divide by \(n\) to compute the \(x\)-degree. This proves the proposed odd case as well as the even case.

For odd \(n\), exactly \(M=2^{n-1}\) subsets have \(d_S>0\) and exactly \(M\) have \(d_S<0\). The product of the \(\zeta\)-parts of the \(c_S\) across all growing subsets is 1: each index \(m\) occurs in the complementary sets equally often, and \(\sum_m m=n(n-1)/2\) is a multiple of \(n\). Thus writing \(D=\binom{n-1}{(n-1)/2}\), the highest \(x\)-coefficient is exactly \((-1)^M2^{nD}y^M\). In particular \(F_n(x,2^n)\) has degree \(D\), not merely degree at most \(D\). If \(n\) is even, a nonzero specialized \(y\) not on the unit circle also gives no loss of degree, since each zero-order \(c_S\) is a root of unity. For odd \(n\), the observed palindromicity also follows: \(R_SR_{S^c}=\prod_m\zeta^m=1\), so \(y^{2^n}F_n(x,1/y)=F_n(x,y)\). Each \(x\)-coefficient is reciprocal relative to the total \(y\)-degree \(2^n\), hence remains palindromic after its lowest power of \(y\) is removed.

## Optional distinction: generic irreducibility is straightforward, specialized remains open here

Over \(\mathbb C(u)\), the square classes of the \(u^2-\zeta^m\) are independent because each polynomial has two distinct roots, with supports disjoint between \(m\); a nonempty product has an odd valuation at one of those roots. The compositum of their quadratic extensions is Galois with all independent sign flips. The stabilizer of \(R_{\mathrm{all}}\) is trivial: a nonempty flip set \(T\) fixing it would give \(\prod_{m\in T}(u-s_m)/(u+s_m)=1\). Applying the flip at any one \(j\in T\) to that relation would force \(((u-s_j)/(u+s_j))^2=1\), impossible since \(u,s_j\ne0\). Thus all \(2^n\) conjugates are distinct and \(G\) is irreducible in \(\mathbb C(u)[y]\). This implies \(F_n(x,y)\) is irreducible in \(\mathbb C(x)[y]\) (a factorization would pull back along \(x=u^n\)), and in \(\mathbb C[x,y]\) by monicity in \(y\). This does not imply the fixed specialization \(F_n(x,2^n)\) is irreducible over \(\mathbb Q\); no claim is made for that separate open clause.
