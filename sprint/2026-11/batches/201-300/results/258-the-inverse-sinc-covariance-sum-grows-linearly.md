# The inverse sinc covariance sum grows linearly

**Source:** [Original problem](https://mathoverflow.net/questions/188611/sum-of-the-entries-of-the-inverse-covariance-matrix).

**Full negative answer to the exact MO question.** [MO188611](https://mathoverflow.net/questions/188611/sum-of-the-entries-of-the-inverse-covariance-matrix), asked by Student in Dec 2014, fixes \(0<T<1\), sets \(A_n=(\operatorname{sinc}(T(r-s)/n))_{r,s=1}^n\) with \(\operatorname{sinc}(t)=\sin(t)/t\), and asks whether \(\mathbf1^{\mathsf T}A_n^{-1}\mathbf1\) admits a constant upper bound as \(n\to\infty\). It does not, even if the bound may depend on \(T\). Uniformly over the entire stipulated range \(0<T<1\), in fact
\[
 \mathbf1^{\mathsf T}A_n^{-1}\mathbf1
 =
 (1+O(T^2/n^2))(2L+1)^2
 \left[\frac{\binom{2L}{L}}{4^L}\right]^2
 =\frac{2n}{\pi}+O(1),\qquad L=\left\lfloor\frac{n-1}{2}\right\rfloor .
\]
The \(O(1)\) is uniform and the relative comparison to the displayed finite expression is stronger.

**Priority checks.** The primary MO page has no posted answer as of Nov 28 2026, with comments only on Fourier positive definiteness and asking for a bound. Exact question ID, quoted title, combined sinc/inverse-covariance/Fisher-information and prolate/Christoffel/arc searches found no explicit result for this sequence or the shrinking arc \([-T/n,T/n]\) with degree increasing with \(n\). The general prior Christoffel asymptotic literature includes [Totik 2014](https://www.math.u-szeged.hu/pot/chonarc.pdf) and [Danka–Totik 2018](https://ems.press/journals/jems/articles/15327) for fixed supports/weights; it does not as checked directly state the uniform shrinking-arc (and finite explicit error) result here. The Christoffel variational principle and Legendre facts below are classical. This question is distinct from the newer Gaussian MO402575 (whose bound is a previously published theorem).

## Fourier representation and reversal symmetrization

Set \(a=T/n>0\) and reindex \(r,s=0,\ldots,n-1\). The identity \(\operatorname{sinc}(at)=(2a)^{-1}\int_{-a}^{a} e^{it\theta}\,d\theta\) gives
\[
 c^{\mathsf T} A_n c=\frac1{2a}\int_{-a}^a\left|\sum_{j=0}^{n-1}c_j e^{ij\theta}\right|^2d\theta.
\]
It is positive for any nonzero real \(c\), since a nonzero polynomial cannot vanish on an arc. Thus the inverse exists and \(m_n=\mathbf1^{\mathsf T}A_n^{-1}\mathbf1\) is the reciprocal of the minimum of this integral over real \(c\) with \(\sum_j c_j=1\). In fact the unique minimizer is \(A_n^{-1}\mathbf1/m_n\), or use strict convexity. Reversal \(j\mapsto n-1-j\) preserves the constraint and the quadratic form, so the minimizer is reversal-symmetric. Multiplying the exponential sum by \(e^{-i(n-1)\theta/2}\) preserves its squared modulus and its value at 0. The resulting real even spaces are exactly:
- \(n=2m+1\): real span of \(1,\cos\theta,\ldots,\cos(m\theta)\);
- \(n=2m\): real span of \(\cos((j+1/2)\theta)\) for \(j=0,\ldots,m-1\).

Put \(b=\sin(a/2)>0\) and \(z=\sin^2(\theta/2)/b^2\), so \(0\le z\le1\) on the arc and \(\cos\theta=1-2b^2z\). In the odd case that space is exactly the polynomials \(p(z)\) of degree \(\le m\), since \(\cos(j\theta)\) is degree \(j\) in \(\cos\theta\) with nonzero leading coefficient. In the even case it is exactly \(\cos(\theta/2)p(z)\), degree \(p\le m-1\), by the recurrence for \(\cos((j+1/2)\theta)/\cos(\theta/2)\) as a polynomial in \(\cos\theta\): initial polynomials \(1,2\cos\theta-1\) and recurrence \(q_{j+1}=2\cos\theta\,q_j-q_{j-1}\). In both cases the required value at zero is \(p(0)=1\).

Because the integrand is even, use \(\theta\in[0,a]\) with measure \(d\theta/a\). Differentiating \(\theta=2\arcsin(b\sqrt z)\) shows that the corresponding norm of \(p\) is
\[
 \int_0^1 |p(z)|^2 w_\pm(z)\,\frac{dz}{2\sqrt z},\qquad
 w_\pm(z)=\frac{2b}{a}(1-b^2 z)^{\pm1/2},
\]
where the minus sign is for odd \(n\), and the even case gains the factor \(\cos^2(\theta/2)=1-b^2z\) and so takes the plus sign. In either case \(w_\pm(z)=1+O(a^2)\) uniformly for \(z\in[0,1]\) and \(0<a<1\), since \(b^2\le a^2/4\) and \(2b/a=1+O(a^2)\). The scale factors are bounded below by a positive absolute constant, so taking reciprocals preserves a relative \(O(a^2)\) error. Minimize over \(p(0)=1\), then invert, to reduce \(m_n\), with relative error \(O(a^2)\), to the inverse Christoffel function of \(dz/(2\sqrt z)\) for degree \(\le L=\lfloor (n-1)/2\rfloor\).

## Exact evaluation for the comparison measure

The substitution \(z=x^2\) converts this comparison to even polynomials of degree at most \(2L\) for uniform probability measure \(dx/2\) on \([-1,1]\). Their orthonormal basis is \(\sqrt{4j+1}P_{2j}(x)\) for \(0\le j\le L\), where \(P_k\) are Legendre polynomials normalized by \(P_k(1)=1\). The squared evaluation norm at \(x=0\) is the sum of squared basis values (by Cauchy–Schwarz, with equality for the evaluation vector) and is the desired reciprocal constrained minimum. By \(P_{2j}(0)=(-1)^j\binom{2j}{j}/4^j\), this sum is \(\sum_{j=0}^{L}(4j+1)C_j^2\), where \(C_j=4^{-j}\binom{2j}{j}\). Using \(C_j/C_{j-1}=(2j-1)/(2j)\) gives by induction
\[
 \sum_{j=0}^L (4j+1)C_j^2=(2L+1)^2 C_L^2 .
\]
Finally \(C_L=(\pi L)^{-1/2}(1+O(1/L))\) by Stirling, so the exact comparison expression is \(4L/\pi+O(1)=2n/\pi+O(1)\). The multiplicative error \(O(T^2/n^2)\) is uniform for \(T\in(0,1)\) and contributes only \(O(1/n)\) in absolute terms. This proves divergence and the announced sharpening.

## Short divergent-only proof

There is an alternative conceptual lower bound avoiding orthogonal-polynomial asymptotics. In the Fourier formula use \(\theta=a\omega\), and let \(g_n(\omega)=(e^{ia\omega}-1)/(ia)\), which tends to \(\omega\) uniformly for \(|\omega|\le1\). For any fixed \(m\), take \(f_n(\omega)=(1-g_n(\omega)^2)^m\), a polynomial in \(e^{ia\omega}\) of degree \(2m\) with real coefficients (all powers of \(i^{-1}\) are even) and value 1 at \(\omega=0\). Once \(n>2m\) this is admissible. Its squared integral tends to \(\frac12\int_{-1}^1(1-\omega^2)^{2m}\,d\omega\), which tends to zero as \(m\to\infty\) by dominated convergence. Thus the constrained minimum tends to zero and the inverse sum diverges.

**Parity correction.** The standard next Stirling term gives \(C_L^2=(\pi L)^{-1}(1-1/(4L)+O(L^{-2}))\), hence \((2L+1)^2C_L^2=(4L+3)/\pi+O(L^{-1})\). Since the norm comparison contributes only \(O(T^2/n)\) absolutely, the sharper uniform statement is \(m_n=(2n+(-1)^{n-1})/\pi+O(1/n)\) as \(n\to\infty\).
