# Two EA classes of permutation trinomials over F_(p²)

**Primary source:** [original statement](https://arxiv.org/html/2606.08809v1#S5).

**Scope:** Conj. 5.11: two EA classes in the paper's family of permutation trinomials over F_(p²), every prime p≥11.

Source: Marco Timpanella, [A complete characterization of a family of permutation trinomials over F_{p²}, arXiv:2606.08809v1](https://arxiv.org/html/2606.08809v1#S5), Theorem 1.1, Corollary 5.8, Remark 5.10, and Conjecture 5.11. **Full proof for every prime in the author’s domain.** Focused exact-title / conjecture / equivalence searches found the source but no earlier settlement; no priority claim.

## Exact statement

For any odd prime p≥11, set `V=F_{p²}` and consider the function
`f_{a,b}(x)=x^(p²−p+1)+a x^(p²)+b x^(2p−1)`
with both coefficients a,b nonzero in F_p. Restrict to pairs for which f permutes V. The conjectured two classes are the special pairs `(−3,1),(3,−1)` and all other admissible pairs. EA is in the standard vectorial sense of the source: affine maps of the underlying additive F_p-vector space V, as in the cited Pott–Zhou paper on EA equivalence over finite Abelian groups. It is not restricted to scalar-multiplication affine maps over F_{p²} itself. The source's Corollary 5.8 specializes its Theorem 1.1 to the two alternatives
* `b²−ab−1=0` and `1−4b²` a **nonzero** square in F_p; or
* `a+3b=0` and `−3(1−4b²)` a **nonzero** square in F_p.

## Proof

Write `x̄=x^p`, set `H(0)=0`, and for x≠0 set `H(x)=x³/(x x̄)`. Thus, as functions on V,
`H(x)=x^(p²−p+1)`, `overline(H(x))=x^(2p−1)`, and `x^(p²)=x`.
The first power identity follows by reduction modulo p²−1 on V*; the conjugate also follows directly by using the same norm denominator. For `T_b(z)=z+b z̄` we obtain the key factorization
`f_{a,b}(x)=T_b(H(x))+a x`.

Choose a nonzero β∈V with β̄=−β, for instance β=y−ȳ with y∉F_p. The map T_b is F_p-linear, and in the basis 1,β it has diagonal entries 1+b and 1−b. Therefore it is invertible exactly when b≠±1 and otherwise has rank one.

**Equivalence within the ordinary class.** If b,b'≠±1, put `M=T_{b'} T_b^{−1}`. Then the exact EA transformation is
`f_{a',b'}(x)=M(f_{a,b}(x)) + a' x−M(a x)`.
Here M is a linear permutation of the additive space, and the last two terms are a linear correction. Equivalently each such function is EA-equivalent to H. This use of H does not assume H is itself a permutation; an affine correction need not preserve permutation status.

**Equivalence within the special class.** With β as above, its norm is −β², and homogeneity of the numerator and norm gives `H(β x)=−β H(x)` for every x, including zero. Taking conjugates gives `overline(H(β x))=β overline(H(x))`. Substitute into the factorization to obtain
`f_{3,−1}(x)=−β^(−1) f_{−3,1}(β x)`.
Both multiplications are invertible linear maps on V, so the two specials are linearly, and consequently EA, equivalent.

**No equivalence across classes.** For any function F:V→V, consider the vector space of F_p-linear functionals `ell:V→F_p` such that `ell∘F` is F_p-affine. Its dimension is an EA invariant: output linear permutations give a bijection on functionals, input affine permutations preserve affineness in both directions, and output translations and the additional affine summand change each component by an affine map only. For a special b the space has dimension at least one, because a nonzero functional can annihilate the image of rank-one T_b, leaving only the component of a x.

For H, the space is zero. Every nonzero F_p-functional has the form `ell(z)=Tr(u z)` for some u≠0: the trace pairing is nondegenerate since at z=u^(−1) it gives Tr(1)=2≠0, and the two vector spaces have the same dimension. Its component of H is represented by
`ell(H(x))=u x^(p²−p+1)+u^p x^(2p−1)`.
Both coefficients are nonzero. Both exponents are distinct from each other and from 0,1,p, and the polynomial has degree below p². Every scalar affine function instead has a representation `c+Tr(vx)`, using only exponents 0,1,p. The two polynomials cannot represent the same function, by the uniqueness of representatives of degree less than p² (a nonzero polynomial of lower degree cannot vanish on all p² field elements). Thus H and every ordinary f lack a nonzero affine component. This proves exact separation, not merely different behavior on a sample.

**Both classes are nonempty for every p≥11.** By the two source alternatives, if b=±1 then the first would force a=0 and is excluded. The second requires a=−3b and holds because `−3(1−4b²)=9` is a nonzero square. Hence precisely the two claimed specials arise. For the ordinary class, the conic `u²+v²=1` has `p−χ(−1)≥10` F_p-points, where χ is the quadratic character. For a direct count, all points other than (−1,0) are parametrized by `u=(1−t²)/(1+t²), v=2t/(1+t²)` when `1+t²≠0`, with inverse `t=v/(1+u)`; exactly `1+χ(−1)` slopes are excluded. Of those points at most eight have `u=0`, `v=0` or `v=±2` combined. Choose one of the remaining points and take `b=v/2`, `a=(b²−1)/b`. Now `b∉{0,±1}`, `a≠0`, and `1−4b²=u²` is a nonzero square, so the ordinary class contains an admissible pair by the first alternative.

This proves Conjecture 5.11 in full. In fact the 5 and 7 cases outside its domain have only the two special admissible pairs by direct checking of the displayed alternatives, so those primes give one class under the same nonzero-subfield coefficient restriction. Nothing here asserts the classification for arbitrary coefficients in F_{p²}.

As a redundant implementation sanity check, exact F_p[β] arithmetic with a least nonsquare β² enumerated all nonzero-subfield pairs and all inputs for p=5,7,11,13,17,19,23,29. It reproduced both admissibility alternatives, verified the special equivalence on every input, and found ordinary-pair counts 0,0,6,4,12,12,18,24 respectively. The proof above does not rely on enumeration.
