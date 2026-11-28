# Ising Fredholm matrix-to-product identity

**Source:** [Original problem](https://mathoverflow.net/questions/325886/conjecture-for-a-certain-cauchy-type-determinant).

**Proved:** for the exact matrix in [Fred Hucht, MO 325886 (2019)](https://mathoverflow.net/questions/325886/conjecture-for-a-certain-cauchy-type-determinant), and every real \(|q|<1\),
\[
\det(I+X(q)^\mathsf T X(q))=\prod_{n\ge1}(1-q^{2n})^{-1/4}.
\]
The Fredholm determinant equals the limit of the finite leading-section expression. This is independently posed in [Hucht 2017, latest arXiv:1701.08722v3 §V.A, eqs. (68)–(73)](https://arxiv.org/pdf/1701.08722#page=19): the CFT product matches the computed series but the author expressly did not prove agreement (PDF p. 19). The linked [Budd answer, MO 259104](https://mathoverflow.net/a/381574/90413) diagonalizes a different \(M\) for \(\det(I-M^2)\), not this determinant. Hucht's “infinite product of the one-factor formula” observation there assumes the desired equality and is not an operator factorization. Part I refers to Part II for the critical product; its [erratum](https://arxiv.org/pdf/1609.01963#page=27) corrects corner-free-energy constants and not the critical determinant identity. Hucht's [2021 Part III v2](https://arxiv.org/pdf/2103.10776#page=24) provides finite Hankel/Toeplitz expressions and suggests using Szegő for the scaling analysis; it does not evaluate this Fredholm determinant. Exact identity, author, MO ID and publication searches found no exact proof. The separately posed signed determinant identity and its consequence are treated in the companion proof.

All the algebra below can be read formally in the energy-completed Fock space, followed by a positive convergence argument. In particular no limit of a physical Ising model and no conformal regularization are needed.

## 1. The kernel and all gamma coefficients

Let \(g(z)=z/(1+z^2)\), and use the branches of the square roots equal to 1 at the origin. Put
\[
K(z,w)=\frac{\sqrt{g'(z)g'(w)}}{g(z)-g(w)}
=\frac{\sqrt{(1-z^2)(1-w^2)}}{(z-w)(1-zw)},\qquad
F(z,w)=K(z,w)-\frac1{z-w}.
\]
The apparent pole of F on the diagonal is removable, since the numerator of \((z-w)F\) vanishes there. F is skew, and \(F(-z,-w)=-F(z,w)\), so its coefficient matrix \(F_{ij}=[z^iw^j]F\), i,j≥0, only has the even/odd and odd/even blocks. Its even-in-z part is
\[
\frac{F(z,w)+F(-z,w)}2=wH(u,v),\quad u=z^2,\quad v=w^2,\quad
H(u,v)=\frac{(1+u)\sqrt{(1-u)(1-v)}/(1-uv)-1}{u-v}.
\]
These are exact rational identities in the square roots. With \(D_u=u\partial_u,D_v=v\partial_v\), direct differentiation gives
\[
(D_u+D_v+1)H=-\frac{u^2v-3uv+3u-1}{2\sqrt{(1-u)(1-v)}(1-uv)^2},
\]
\[
(D_u-D_v-\tfrac12)(D_u+D_v+1)H
=-\frac{1+u}{4(1-u)^{3/2}(1-v)^{3/2}}
=-2(D_u+\tfrac14)(D_v+\tfrac12)(1-u)^{-1/2}(1-v)^{-1/2}.
\]
For the first differentiation, \(D_u+D_v+1\) cancels the homogeneous denominator u−v and only differentiates the numerator; the second uses \((D_u-D_v)(1-uv)=0\). This displays a compact exact check. Coefficient extraction with \(c_a=(1/2)_a/a!\) yields
\[
F_{2a,2b+1}=-\frac{2(a+\frac14)(b+\frac12)c_ac_b}
{(a-b-\frac12)(a+b+1)}.
\]
Writing m=a+1 and n=b+1 and applying the half-integer gamma formula gives exactly \(-X_{mn}(1)\), where “1” just denotes the coefficient without any q power; the denominator is \((m-\frac34)^2-(n-\frac14)^2=(a-b-\frac12)(a+b+1)\). Thus after setting \(F(q)_{ij}=q^{(i+j+1)/2}F_{ij}\) (the exponent is an integer on the nonzero entries), its matrix in even-then-odd order is
\[
F(q)=\begin{pmatrix}0&-X(q)\\X(q)^\mathsf T&0\end{pmatrix}.
\]

## 2. A fermionic vector and its charge-zero bosonic coordinates

Here are the needed free-field facts, with algebraic proofs, so this step is not an appeal to a physics prediction. Use the exterior Fock space with pairwise anticommuting creation symbols \(p_i^\dagger,q_i^\dagger\), \(i\ge0\), adjoints the annihilation symbols, and unit vacuum \(|0\rangle\). Give each symbol of index i the creation energy i+1/2 and charges +1,−1 respectively. Equivalently use \(\psi_r,\psi_r^*\) for \(r\in\mathbb Z+1/2\), where \(\psi_{-i-1/2}=p_i^\dagger,\ \psi_{-i-1/2}^*=q_i^\dagger\), and \(\psi_r^\dagger=\psi_{-r}^*\), \(\{\psi_r,\psi_s^*\}=\delta_{r,-s}\). Vacua are annihilated by modes r>0. A dagger is the Hilbert-space adjoint and the star is the second charged field. Let
\[
|\mathcal W\rangle=\exp\!\left(\sum_{i,j\ge0}F_{ij}p_i^\dagger q_j^\dagger\right)|0\rangle.
\]
This is a formal real charge-zero vector with well-defined finite coefficients in each energy grade. Define \(\psi(z)=\sum_r\psi_r z^{-r-1/2}\) and \(\psi^*(z)\) likewise. Its normalized two-point functional \(\langle\mathcal W|\psi(z)\psi^*(w)|0\rangle\), in the order \(|z|>|w|\), is K: the vacuum contraction is \(1/(z-w)\), and the pure-creation coefficient is F. The reverse order gives the corresponding negative reversed contraction, as formal expansion in its own radial order. The functional is Gaussian in the fermions: for fully normal-ordered products only creation modes survive on the vacuum, and their bra coefficients are the signed minors of F obtained by expanding the exponential, exactly the Wick pair sum for pure-creation contractions. For general products, the CAR expands them as vacuum contractions plus normal-ordered products; substituting the preceding pair sum just adds F to each vacuum contraction. Same-charge contractions vanish. This proves the Wick rule used below.

Let \(J(z)=:\psi(z)\psi^*(z):=\sum_{n\in\mathbb Z}a_n z^{-n-1}\). Normal ordering subtracts the vacuum contraction and means that annihilators are moved to the right, with their fermionic signs. It can equivalently be defined by splitting the two arguments and subtracting \(1/(z-w)\) before taking \(w=z\). The modes satisfy \(a_n^\dagger=a_{-n}\) and \([a_m,a_n]=m\delta_{m,-n}\). For a short derivation, \(a_n=\sum_r:\psi_r\psi^*_{n-r}:\) acts by finite sums on finite-energy vectors. The CAR gives \([a_m,\psi_s]=\psi_{m+s}\) and \([a_m,\psi_s^*]=-\psi_{m+s}^*\), so \([a_m,a_n]\) commutes with all fermion operators and is scalar (commuting with annihilators forces its vacuum image to be scalar vacuum, then creations give the whole space). Energy grading makes it zero unless \(m+n=0\). For m>0, \(a_m|0\rangle=0\) and \(a_{-m}|0\rangle\) is the sum of m mutually orthogonal unit pair excitations, so the remaining scalar is m. The adjoint statement follows directly by reversing the order and reindexing in the normally ordered sum.

The vectors \(\prod_n a_{-n}^{k_n}|0\rangle\) in a fixed energy m are orthogonal, of squared norms \(\prod_n n^{k_n}k_n!\), by these commutators. They span the energy-m charge-zero space: there are exactly p(m) of them, and the fermionic basis at charge zero has precisely p(m) elements, since the equally many chosen p and q indices are the two strictly decreasing arm/leg sequences in the Frobenius coordinates of a partition, with total energy the partition size. Thus agreement on all creation-current moments determines a charge-zero vector.

## 3. The exact squeeze

For any number of current arguments \(z_1,\ldots,z_\ell\), use the fermionic Wick rule after splitting the arguments within each current. The contractions are the determinant of \(K(z_i,w_j)\). Subtracting each local vacuum pole as specified by normal ordering replaces only its contraction on the matrix diagonal, by multilinearity; after \(w_i=z_i\) the diagonals are \(F(z_i,z_i)=0\). Thus
\[
\langle\mathcal W|J(z_1)\cdots J(z_\ell)|0\rangle
=\det\left[K(z_i,z_j)\right]_{i,j=1}^\ell
\]
with zero diagonal. As usual offdiagonal poles are expanded in the radial order of the displayed product. This can be interpreted coefficientwise by first taking distinct ordered radii and performing point splitting; the analytic kernels involved are convergent there near the origin.

For distinct \(x_1,\ldots,x_\ell\), the determinant of the skew matrix with offdiagonal entries \(1/(x_i-x_j)\) equals the sum over all pair partitions of the product of \(1/(x_i-x_j)^2\) (zero for odd ℓ). To prove the even case, compare as rational functions of \(x_1\). At a coincidence \(x_1=x_j\), the only possible poles are order at most two. The principal double coefficients agree by removing indices 1,j and induction: the determinant term with the two reciprocal factors has a transposition sign and their product is negative. No simple pole occurs: using coordinates \(t=x_1-x_j\), \(s=(x_1+x_j)/2\), both functions are even in t at fixed s by index symmetry, and after matching the entire coefficient of the double pole (independent of s), their difference is regular at t=0. Hence their difference has no poles in \(x_1\). It vanishes at infinity because every term has two incident factors involving \(x_1\), and is thus zero. The odd case follows by skew symmetry. Apply this with \(x_i=g(z_i)\) and pull out the row and column square-root factors, showing our determinant is exactly the Wick pair sum with pair kernel \(K(z_i,z_j)^2\). The crucial elementary simplification is
\[
K(z,w)^2=\frac1{(z-w)^2}-\frac1{(1-zw)^2}.
\]

Extract the coefficient \(\prod_i z_i^{n_i-1}\) for \(n_i>0\). This coefficient of the ordered current product is precisely \(\langle\mathcal W|\prod_i a_{-n_i}|0\rangle\). In a Wick pair each variable appears only in its own pair factor, so any term using the singular kernel \((z_i-z_j)^{-2}\) contributes no such coefficient: its radial expansion has negative powers in the outer variable. Only \(-(1-zw)^{-2}=-\sum_{n\ge1}n(zw)^{n-1}\) contributes. Therefore these creation-current moments are exactly the pairings between equal mode indices, each pair of index n contributing −n. By the commutators this is also the bra functional of
\[
|\mathcal S\rangle=\exp\!\left(-\frac12\sum_{n\ge1}\frac{a_{-n}^2}{n}\right)|0\rangle.
\]
For example a multiplicity \(2j\) of mode n gives \((2j-1)!!(-n)^j\), and odd multiplicity gives zero, by the monomial norms. The charge-zero spanning argument now gives \(|\mathcal W\rangle=|\mathcal S\rangle\) exactly, grade by grade.

## 4. Norm evaluation and analytic passage

For \(0<q<1\), multiply the component of energy d by \(q^{d/2}\) and take squared norm. The oscillator modes are orthogonal and independent, giving
\[
\|q^{L_0/2}\mathcal S\|^2
=\prod_{n\ge1}\sum_{j\ge0}\frac{(2j)!}{(j!)^2}\left(\frac{q^{2n}}4\right)^j
=\prod_{n\ge1}(1-q^{2n})^{-1/2}.
\]
Here \(L_0\) denotes just the specified energy grading. The product converges and equality follows by nonnegative summation over the independent finite occupation tuples.

In exterior coordinates the same squared norm is \(\sum_{A,B}|\det(F(q)_{A,B})|^2\), where A,B are finite index sets of equal sizes (including the empty pair). This follows by expanding the Gaussian vector; a basis index of size k selects a signed k×k minor, and the total two sets of energies implements precisely the q power in \(F(q)\). Finite Cauchy–Binet and the Fredholm limit make this norm \(\det(I+F(q)^\mathsf T F(q))\). Indeed \(c_a\le1\) in the coefficient formula and \(|a-b-1/2|\ge1/2,\ a+b+1\ge1\); hence all entries of the weighted matrices are absolutely summable (polynomial times \(|q|^{a+b+1}\)). They are trace class by summing matrix units in trace norm, their finite coordinate compressions converge in trace norm, and the products \(F(q)^\mathsf T F(q)\) and \(X(q)^\mathsf T X(q)\) converge in trace norm as well. Continuity of Fredholm determinants proves the limit agreement. Equivalently, the nonnegative finite Cauchy–Binet sums increase to the displayed norm, and the weighted trace-norm bound identifies its value.

Finally the block form of \(F(q)\) gives
\[
\det(I+F(q)^\mathsf T F(q))
=\det(I+X(q)X(q)^\mathsf T)\det(I+X(q)^\mathsf T X(q))
=\det(I+X(q)^\mathsf T X(q))^2.
\]
The last equality is finite Sylvester followed by the same trace-norm limits. Both factors are positive, so the positive square root gives the asserted exponent −1/4. At q=0 both sides equal 1; for q<0, \(X(-q)=-D X(q)D\) where \(D_{mm}=(-1)^{m-1}\), so both sides are even in q. This settles the exact intended interval. In fact the transpose version extends holomorphically to \(|q|<1\), with the product branch taking value 1 at zero, by absolute trace norm on compact subdisks and the identity theorem.
