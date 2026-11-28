# Finite-state zero-sum digit counts for a class of integer recurrences

**Source:** [Original problem](https://mathoverflow.net/questions/516232/when-does-the-zero-sum-sign-count-s-nd-varepsilon-in-dn-sum-vare).

Original John C question: https://mathoverflow.net/questions/516232/when-does-the-zero-sum-sign-count-s-nd-varepsilon-in-dn-sum-vare . Its displayed iff is already refuted in the reverse direction by publicly recorded TruReTuring work; the final sentence separately asks about the sufficient direction, which is proved below in its entire stated scope. In fact the zero-sum word language itself is regular. No claim of new iff/refutation.

## Statement

Let (a_i)_{i≥1} be any integer sequence with a constant integer recurrence (not necessarily positive). Suppose its minimal characteristic polynomial has no root of modulus 1; every root of modulus >1 is simple; and ratios of all pairs of roots of modulus >1 are roots of unity. For every finite D⊂Z the language of tuples (ε_1,...,ε_n)∈D^n for which Σ ε_i a_i=0 is regular, and the exact count as a function of n is C-finite. The same conclusion holds for any integer linear-system representation with the corresponding spectral conditions after quotienting out unobservable states. Arbitrary repeated roots strictly inside the unit circle are permitted.

## Exact proof

1. Write a_i = ℓ T^(i−1) v using an integer matrix T, an integer vector v and an integer row ℓ. For example, take the companion matrix of the stated recurrence acting on successive length-d windows, v=(a_1,...,a_d), and ℓ first coordinate. It is harmless to start with n=0 and the single empty tuple. If D is empty, the result for n≥1 is the zero sequence.

2. Choose a positive integer L so that all expanding roots of T have the same Lth power. This follows by taking a common multiple of the orders of their ratios. The shared power is real, because conjugates are among the roots; double L to make the power β positive. In the single real-root case also double L if needed. If there is no expanding root take L=1 and omit β in the argument. A=T^L preserves the real stable/expanding direct sum obtained from generalized eigenspaces of T. Its stable spectral radius is <1. On the expanding subspace it is exactly β times the identity, because the original expanding roots are simple. (Semisimplicity on that subspace suffices.)

3. Remove the expanding coordinates that the endpoint cannot see. With d the size of T, let
   W = intersection_{j=0}^{d−1} ker(ℓ A^j) in Q^d.
   It is a rational A-invariant subspace by Cayley–Hamilton and lies in ker ℓ. Quotient by W, retaining induced A and ℓ and projecting all digit vectors. Over R the quotient has stable spectral radius <1 on its stable component and at most one expanding dimension; ℓ is injective on the latter. Indeed, the stable/expanding spectral projections of A are polynomials in A (disjoint factors of its minimal polynomial) and hence preserve W_R. On the original expanding subspace all the observables ℓ A^j are β^j times ℓ, so its intersection with W_R is exactly the kernel of ℓ there. The projected integer lattice Γ is discrete and A-invariant: in a rational basis of the quotient, the images of standard basis vectors have rational coordinates with one common denominator, placing Γ inside (1/c)Z^m. This step is essential because simply retaining the original carry would leave unobservable expanding directions.

4. Fix n=Lq+j, 0≤j<L. Read actual digit blocks from the highest indices down. The high partial block contributes an initial carry from the finite labeled multiset
   I_j={Σ_{r=0}^{j−1} η_r T^r v : (η_0,...,η_{j−1})∈D^j},
   projected into Γ. Each successive full block contributes a vector from the analogous labeled multiset
   E={Σ_{r=0}^{L−1} η_r T^r v : η∈D^L}.
   The carry update is x→Ax+e, e∈E. With q such updates, the final state is the projection of Σ_{i=1}^n ε_i T^(i−1)v, so it is accepted iff ℓx=0. Distinct tuples with identical block vectors retain separate labels/multiplicities. All I_j and E are finite, including I_0={0}.

5. Every accepting carry path remains uniformly bounded, independently of q and j. On the stable component, use any fixed norm and summability Σ_{m≥0}||A_s^m||<∞ (from stable Jordan form), so recursion from the finite I_j and E bounds the stable projection at every step. At an accepted terminal state, ℓx=0 then bounds the expanding projection because ℓ is injective on the at-most-one-dimensional expanding subspace. Solve x_u,previous=β^(-1)(x_u,next−e_u) backwards from that uniformly bounded terminal state; β>1 and finite digits give a uniform bound on every preceding expanding projection. With no expanding component the forward bound suffices. For exact construction choose rational upper bounds strictly larger than these bounds, and keep the finitely many Γ states in a large rational-coordinate box containing them all. Algebraic Jordan data or any computable uniform operator bounds certify a sufficiently large box.

6. In this finite box keep precisely the actual transitions x→Ax+e whose endpoints stay in the box. Let M_{xy} count the full words η∈D^L giving x→y. Let α_j(x) count the high residual words giving initial state x and let f(x) be the 0/1 indicator of ℓx=0. Every genuine accepting word stays in the box by step 5, and every counted walk really yields a zero sum by steps 3–4. Therefore S_{Lq+j}(D)=α_jᵀ M^q f (transpose convention optional) and the complete generating function is
   Σ_{n≥0} S_n(D) z^n = Σ_{j=0}^{L−1} z^j α_jᵀ (I−z^L M)^(−1) f.
   Starting at n=1 just subtracts 1. As a language, each fixed residue j is accepted by a finite labeled automaton on block symbols with its finite partial-prefix set; expand edges into digit-labeled paths, take finite union over j, and reverse the input orientation to recover original low-to-high reading. Closure of regular languages under these operations gives the stronger statement.

## Priority and exact scope

The MO text cites Chalebgwa–Szalay arXiv:2608.23193 for D={−1,0,1} and k-generalized Fibonacci weights; this is a covered special case. The classical single Pisot bases result is Frougny, Representations of numbers and finite automata, Mathematical Systems Theory 25 (1992), 37–60, https://doi.org/10.1007/BF01368783 ; see the authors' later course material https://www.irif.fr/~cf/publications/cant-ch1.pdf and https://arxiv.org/abs/0803.2874. Their exact stated special form uses the Pisot-number base or a linear numeration system whose characteristic polynomial is already the minimal polynomial of one Pisot number. The argument here allows extra stable factors/repetitions, arbitrary integer initial vectors and simultaneous phase-equivalent expanding roots, and directly recognizes the original ordered digit sums for all residues. Bounded exact-title/identifier searches plus related prior no exact sufficient proof identified as of this sprint; not a claim of global priority.

The reverse implication is explicitly prior refuted by https://the-omega-institute.github.io/trureturing-mdbook/Problems/mo516232-zero-sum-count-characterization.html and https://the-omega-institute.github.io/trureturing-mdbook/Library/Digit/johnc2026mo516232r2.html . Its example a_(2k−1)=4^k, a_(2k)=2^k has minimal polynomial (X²−4)(X²−2) and all D counts C-finite by grouping binary exponent bands with moving boundaries. This is distinct from our forward proof. The examples in the question's three motivation bullets are numerically suggested failures in three particular settings; our theorem neither independently settles those individual examples nor needs them to settle the explicitly asked sufficiency.

## Supplemental exact proof of the first numerical motivation (unit-circle root)

Take a_i=2^i+1 and D={−1,1}. Sign reflection preserves zero-sumness, freely swapping the sign at i=n. With highest sign +1 and all lower signs initially −1, the total is 4−n, because Σ_{i=1}^{n−1}2^i=2^n−2. Flipping a subset J of lower signs adds 2Σ_{i∈J}(2^i+1). Thus the exact generating series is
  Σ_{n≥1}S_n z^n = 2z^4 ∏_{i≥1}(1+z^{2(2^i+1)}).
Any subset produced by the right side satisfies i<n for each i in it, because n=4+2Σ_{i∈J}(2^i+1)>i. Conversely the displayed total condition gives precisely those subsets.

Take z=i√r, 0<r<1. All exponents 2^j+1 are odd, so each factor becomes 1−r^{2^j+1}, in (0,1). The product converges and is positive there (the positive omitted r-powers are summable). For every fixed K the product is at most its first K factors, each ≤(2^j+1)(1−r), and hence is O_K((1−r)^K). Thus this nonzero function vanishes to faster than every power on approaching i radially (distance 1−√r comparable to 1−r), which a nonzero rational function cannot do. This proves the specific non-C-finiteness suggested by the question's first example. The other two numerical examples have not been conclusively verified here; the first is supplementary, not a second full count.

For primary prior on Frougny's exact minimal-Pisot-polynomial scope, also see https://www.cambridge.org/core/books/abs/ergodic-theory-and-zd-actions/on-representation-of-integers-in-linear-numeration-systems/16CD19ECC23AFDD78B4259D158B995F4 . The explicit TruReTuring Problem page says it settles only the converse by counterexample, and does not assert other extensions. No exact sufficient proof was found in a bounded screen.
