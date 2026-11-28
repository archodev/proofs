# Sharp half-the-face-count gap bound for relabeled dice

**Source:** [Original problem](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/nonstandarddice.pdf).

**Complete analytic proof**, no finite search needed. Joseph A. Gallian and David J. Rusin, [Cyclotomic polynomials and nonstandard dice](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/nonstandarddice.pdf), Discrete Mathematics 27 (1979), printed p. 253, immediately after Theorem 5 conjecture that the difference between successive distinct labels on any m-sided solution die is at most m/2, sharpening their bound m. They allow arbitrary game-size n and positive integer labels with repetition. The next page's conjecture about the largest individual label is a separate problem, not claimed here. Bounded searches by the source, authors, and exact statement found no later direct proof. Standard Descartes' rule of signs is the only non-elementary ingredient, besides existence of a logarithm on a zero-free simply connected sector.

## General angular–gap lemma

Let P(z)=Σ_(j=0)^h a_j z^(k_j) be a polynomial with a_j>0 and 0=k_0<k_1<⋯<k_h=D. If it has no zeros in the open sector |arg z|<α, 0<α≤π, then every consecutive exponent gap k_(j+1)−k_j is at most π/α. Equivalently if g is the largest gap, there exists a zero with absolute argument at most π/g. The lemma applies equally after removing an initial monomial z^v from a polynomial; this merely shifts all support exponents.

**Proof.** Suppose the gap (u,v) has v−u>π/α. Choose a ray angle θ satisfying π/(v−u)<θ<α. Write A(r) for the continuous unwrapped argument of P(r e^(iθ)) along this ray. Use the analytic logarithm in the zero-free sector which is real on the positive real axis (where P(r)>0). Then
\[
 \lim_{r\downarrow0} A(r)=0,\qquad \lim_{r\to\infty} A(r)=D\theta.
\]
For the first limit divide by a_0, and for the second divide by a_h z^D. The ratios tend uniformly to 1 for angles in [0,θ] at the respective end. Their logarithms are the near-1 branch there, since along the positive real axis the relevant logarithms are real; this proves the limits without ambiguity by a multiple of 2π.

The interval (uθ,vθ) has length more than π. Choose a phase β so that at least two points of the lattice β+πZ are strictly in that interval, and perturb β if necessary so that no support angle k_jθ is a lattice point. Let N be the number of these lattice points strictly between 0 and Dθ. By the endpoint limits and continuity, the curve A(r) attains each of these N values at a finite positive r, at N distinct points since different argument values cannot be attained at the same r. Consequently the real polynomial
\[
 Q(r)=\operatorname{Im}(e^{-i\beta}P(re^{i\theta}))
      =\sum_{j=0}^{h}a_j\sin(k_j\theta-\beta)r^{k_j}
\]
has at least N distinct positive roots.

On the other hand the signs of its consecutive nonzero coefficients differ precisely when the number of lattice points in the corresponding open support-angle interval is odd: sine flips sign at each lattice point. These intervals partition all N lattice points, and one interval contains at least two of them. Hence the total coefficient sign variations of Q are at most N−2. Descartes' rule now gives at most N−2 positive real roots even counted with multiplicities, a contradiction. This proves the lemma.

## Application to the original dice

For any n-dice solution of side count m, write D_i(x)=Σ x^ℓ over the positive integer face labels of its i-th die. Equality of the sum distributions is exactly
\[
 \prod_{i=1}^n D_i(x) = x^n(1+x+\cdots+x^{m-1})^n.
\]
Every D_i has positive order at zero; since the total order is n, each has order one. Put F_i=D_i/x. It has nonnegative coefficients and a positive constant term. Every zero of F_i is a nontrivial m-th root of unity, hence there is no root of F_i with |arg z|<2π/m. (The case m=2 has α=π, still within the lemma.) The angular–gap lemma with α=2π/m shows that every support gap of F_i, and hence every gap between successive distinct faces of D_i, is at most m/2. For odd m this means at most floor(m/2). Repeated face labels simply insert zero differences if one lists all faces with multiplicities.

For exact sharpness in arbitrarily large cases, take m=2^k and n=k. The k positive die polynomials
\[
 D_j(x)=x(1+x^{2^{j-1}})^k,\qquad 1\le j\le k,
\]
each have 2^k=m faces, and their product is x^k S_m(x)^k by the standard binary geometric factorization. The last D_k has support steps 2^(k−1)=m/2. Thus the constant 1/2 cannot be decreased, even at arbitrarily large m. More generally, the lemma gives a strengthened die-specific bound: use half the largest *order of an individual cyclotomic factor that actually occurs* in that die, since every root then has absolute argument at least 2π divided by that order.

## Priority boundary

Targeted searches did not locate any prior proof of the Gallian–Rusin conjecture or the stated all-polynomial angular–gap lemma. The closest literal title found was Aaron Melman, [Zero-free regions for lacunary polynomials with positive coefficients](https://doi.org/10.4171/em-528), especially Theorems 2.2–2.3. It proves other structured exclusions and counts, with additional support inequalities; its statement does not supply the unrestricted π/g upper bound for the smallest absolute argument. The classical Obrechkoff / Cowling–Thorn sector exclusion works in the complementary direction, bounding the minimum zero angle below by π/degree; that is not the upper bound π/largest support gap here. A complete proof above makes the exact distinction explicit. Bounded search is not a claim of exhaustive priority for the lemma.

The additional classical-keyword screen covered searches combining Ostrowski, Obrechkoff, Biernacki, lacunary, Descartes and smallest root argument. The Biernacki result quoted in Marden's Geometry of Polynomials §34 is a bound on radii of zeros for lacunary polynomials, not this angular existence bound; Obrechkoff's extended Descartes rules concern real-axis sign variations and cones with degree-dependent opening, and the standard positive-coefficient zero exclusion bounds the angle in the opposite direction. No matching classical statement emerged from these targeted checks.
