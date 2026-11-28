# Hucht's one-factor transpose Fredholm determinant

**Source:** [Original problem](https://mathoverflow.net/questions/259104/a-neat-evaluation-of-an-infinite-matrix-determinant#325953).

Exact distinct conjecture: in his [2019 answer to MO 259104](https://mathoverflow.net/questions/259104/a-neat-evaluation-of-an-infinite-matrix-determinant#325953), Hucht proposes
\[
\det(I+M(x)^\mathsf T M(x))=(1-x^2)^{-1/4},\qquad
M_{ij}(x)=\frac{i+1/2}{i+j+1}\binom{i-1/2}{i}\binom{j-1/2}{j}\,x^{i+j+1}\quad(i,j\ge0).
\]
This is not the original MO question \(\det(I-M^2)\), nor the subsequent \(\det(I\pm M)\) identities: both of those were proved by [Timothy Budd](https://mathoverflow.net/a/381574/90413), while the transpose product was not addressed by that proof. The publicly visible thread gives only Hucht's computational conjecture for the transpose product. This is also a different kernel from MO325886's X.

Proof: put \(c_i=\binom{i-1/2}{i}=(1/2)_i/i!\). Then the unweighted coefficient generating kernel is
\[
M(u,v)=(u\partial_u+1/2)\int_0^1 \frac{dt}{\sqrt{(1-tu)(1-tv)}}
=\frac{\sqrt{(1-v)/(1-u)}-1}{u-v}.
\]
For the last equality, use that the derivative in t of \(\sqrt{(1-tv)/(1-tu)}\) equals \((u-v)/(2(1-tu)^{3/2}(1-tv)^{1/2})\). The full charged fermion kernel is therefore \(s(u)/(s(v)(u-v))\), with \(s(u)=(1-u)^{-1/2}\). Apply the gauged-kernel argument of [companion proof](./239-ising-fredholm-matrix-to-product-identity.md) §§2–3 and 5, here with underlying g the identity. Gauges cancel from current offdiagonal determinant terms; the coincident mean is \(s'/s=1/(2(1-u))\). The only offdiagonal current covariance is the vacuum \((u-v)^{-2}\), whose ordered expansion has no all-nonnegative coefficients in Wick pair terms. Hence the creation-current moments are pure coherent ones, giving the vector \(\exp(\sum_{n\ge1}a_{-n}/(2n))|0\rangle\). Weight energy d by \(x^d\), so the fermionic coefficient matrix is precisely \(M(x)\). The Cauchy–Binet norm is the left-hand side; the bosonic independent modes' squared norm is \(\exp(\sum_{n\ge1}x^{2n}/(4n))=(1-x^2)^{-1/4}\). All weighted entries are absolutely summable for \(|x|<1\); the same trace norm arguments yield the finite-section limit and analytic continuation (transpose rather than complex adjoint).
