# Signed Ising Fredholm determinant identity

**Source:** [Original problem](https://mathoverflow.net/questions/325886/conjecture-for-a-certain-cauchy-type-determinant).

The exact matrix (X(q)), the common transfer to bosonic coordinates, and trace-class estimates are defined and proved in the [companion result](./239-ising-fredholm-matrix-to-product-identity.md). This section treats the separate signed identity (2), together with its consequence (3).

## 5. The signed Fredholm products, equations (2) and (3)

The same calculation handles the two signs by applying it directly to H rather than its parity-doubled skew realization F. Here H_{ab} denotes the coefficients of H(u,v) in §1, so q-weighting by \(q^{a+b+1}\) gives \(-X_{a+1,b+1}(q)\).

**Gauged kernel lemma.** If \(s(z)\) is holomorphic and nonzero near 0, the charged-fermion formal Gaussian with coefficient kernel \([s(z)/s(w)]K(z,w)-1/(z-w)\) has bosonic vector
\[
\exp\!\left(-\sum_{n\ge1} a_{-n}^2/(2n)+\sum_{n\ge1}\mu_n a_{-n}/n\right)|0\rangle,
\qquad
\mu_n=[z^{n-1}]\frac{s'(z)}{s(z)}.
\]
To prove this, use the same CAR argument and point splitting as in §§2–3. The offdiagonal contractions are now \(s(z_i)K(z_i,z_j)/s(z_j)\), and the diagonal has the regular coincident value \(s'(z_i)/s(z_i)\). Conjugating the determinant by the diagonal factors removes s from all offdiagonal entries without changing its diagonal. Expanding on the chosen diagonal entries, the remaining skew principal minors have the Wick pairing formula already proved. Thus before extraction the current moments are a sum over singleton means \(s'/s\) and paired covariances \(K^2\). After extracting nonnegative powers for creation-current modes, a singleton contributes \(\mu_n\), and as before a pair contributes −n when its indices agree. These are exactly the moments of the displayed squeezed coherent vector by the Heisenberg commutators. The charge-zero spanning result proves equality grade by grade.

For H and for the auxiliary coefficient matrix \(G_\varepsilon=\varepsilon I\), with \(\varepsilon=\pm1\), the full kernels are respectively
\[
\frac1{u-v}+H(u,v)=\frac{s_H(u)}{s_H(v)}K(u,v),\qquad
\frac1{u-v}+\frac{\varepsilon}{1-uv}=\frac{s_\varepsilon(u)}{s_\varepsilon(v)}K(u,v),
\]
\[
s_H(u)=\sqrt{1+u},\qquad
s_\varepsilon(u)=\sqrt{\frac{1+\varepsilon u}{1-\varepsilon u}}.
\]
The second equality just uses \(1-uv+\varepsilon(u-v)=(1+\varepsilon u)(1-\varepsilon v)\); the first follows from the formula for H. The corresponding means are \(\mu_n=(-1)^{n-1}/2\) and \(\nu_n=\varepsilon\,1_{n\text{ odd}}\).

**Analytic pairing.** For \(0<q<1\) multiply each energy-d component of each vector by \(q^{d/2}\), including the auxiliary vector, and take their inner product. Both vectors are in the Fock Hilbert space: their resulting fermionic coefficient matrices are respectively \(H(\sqrt q)\) and \(\varepsilon\,\operatorname{diag}(q^{i+1/2})_{i\ge0}\), each trace class by absolute entry summability. As in §4 their squared norms are convergent Fredholm determinants by Cauchy–Binet. The inner product is therefore absolutely convergent by Cauchy–Schwarz. In exterior coordinates the auxiliary diagonal forces equal row and column index sets S; the product of the two half-weights is q to the power \(\sum_{i\in S}(2i+1)\). Including the signed minor coefficient, this is exactly the Fredholm expansion for \(\det(I+\varepsilon H(q))=\det(I-\varepsilon X(q))\); equality follows also from finite Cauchy–Binet and trace-norm limits. No unweighted determinant of \(G_\varepsilon\) is needed.

In the n-th normalized boson oscillator put \(t=q^n\), and in the two Bargmann vectors \(\exp(a z^2/2+c z)\), \(\exp(b z^2/2+d z)\) take
\[
a=b=-t,\quad c=\frac{\mu_n\sqrt t}{\sqrt n},\quad d=\frac{\nu_n\sqrt t}{\sqrt n}.
\]
The normalized oscillator inner product is
\[
(1-ab)^{-1/2}\exp\!\left(\frac{a d^2+b c^2+2cd}{2(1-ab)}\right).
\]
For completeness, this is the elementary Gaussian integral against \(\pi^{-1}e^{-|z|^2}d^2z\), which gives \(\langle z^j,z^k\rangle=j!\delta_{jk}\). Write z=x+iy. The symmetric matrix of the quadratic term in x,y is
\(\left(\begin{smallmatrix}1-(a+b)/2&-i(a-b)/2\\-i(a-b)/2&1+(a+b)/2\end{smallmatrix}\right)\),
of determinant \(1-ab\), and the linear term is \((c+d,i(c-d))\). Completing the square yields the displayed exponent; for a=b here the Gaussian separates into two real-variable integrals immediately, with a purely imaginary linear coefficient allowed. The product of the mode inner products is valid either grade by grade or by truncating oscillator number and using the Hilbert inner product (orthogonal projections onto finite mode subsets converge strongly to the identity).

It follows that
\[
\log\det(I-\varepsilon X(q))
=-\frac12\log\prod_{n\ge1}(1-q^{2n})
-\sum_{n\ge1}\frac{q^{2n}}{8n(1-q^{2n})}
+\frac12\sum_{n\text{ odd}}\frac{\varepsilon q^n-q^{2n}}{n(1-q^{2n})}.
\]
All sums are absolutely convergent; in particular the mode product is positive for positive real q. For explicit simplification let \(A=\sum_{n\ge1}q^{2n}/[n(1-q^{2n})]=-\log\prod_{k\ge1}(1-q^{2k})\), let B be its restriction to odd n, and \(C=\sum_{n\ge1}q^{2n}/[n(1-q^{4n})]\). Splitting A into even and odd n and using \((u+u^2)/(1-u^2)=u/(1-u)\) gives \(B=(A+C)/2\). This means the even-in-q contribution on the right is \(3A/8-B/2=A/8-C/4\). On the other hand the even-in-q contribution of \(\frac12\sum_{k\ge1}\log(1+\varepsilon q^{2k-1})\) is \(-C/4\), by taking the even terms in each logarithm, while its odd contribution is \(\frac\varepsilon2\sum_{n\text{ odd}}q^n/[n(1-q^{2n})]\). Thus
\[
\det(I-\varepsilon X(q))=\prod_{k\ge1}\frac{(1+\varepsilon q^{2k-1})^{1/2}}{(1-q^{2k})^{1/8}}.
\]
This is exactly equation (2) under the sign choice \(\varepsilon=\mp1\); the claimed \(q\mapsto-q\) symmetry also follows directly from \(X(-q)=-D X(q)D\). The trace-norm analyticity from §4 and the identity theorem extend the signed product to \(|q|<1\), with every power taking value 1 at q=0. Hence real negative q is included. Multiplying the two signed determinants and using \((I-X)(I+X)=I-X^2\) and Fredholm multiplicativity gives equation (3):
\[
\det(I-X(q)^2)=\prod_{k\ge1}
\frac{(1-q^{4k-2})^{1/2}}{(1-q^{2k})^{1/4}}
=\prod_{k\ge1}(1-q^{2k})^{-(-1)^k/4}.
\]

**Independent shorter alternative for equation (1) after the gauged lemma.** Pair H's vector with itself, now putting all weight \(q^d\) on one copy before taking its squared norm, so each fermionic coefficient is \(H(q)=-X(q)\). In each mode take \(a=b=-q^{2n}\), \(c=d=\mu_n q^n/\sqrt n\), yielding
\((1-q^{4n})^{-1/2}\exp(q^{2n}/[4n(1+q^{2n})])\).
Its product equals \((q^2)_\infty^{-1/4}\) by \(u/(1+u)=u/(1-u)-2u^2/(1-u^2)\) and the geometric-log sums. Thus the gauged-kernel framework alone proves both independently posed identities (1) and (2), with (3) following from (2).
