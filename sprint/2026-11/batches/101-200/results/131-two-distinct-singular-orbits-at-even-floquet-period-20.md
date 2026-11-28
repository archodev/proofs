# Two distinct singular orbits at even Floquet period 20

**Primary source:** [Original problem](https://arxiv.org/html/2602.08304v1).

**Verified scope:** Refutes the C3 even-period uniqueness clause with two explicit nonzero singular orbits; the displayed words have least periods 4 and 5.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Two distinct singular orbits refute Faust et al.'s even-period claim

Exact disproof of the even-period uniqueness clause of [Faust–Friedman–O'Malley–Ramos–Sharma, arXiv:2602.08304v1, Conjecture 3](https://arxiv.org/html/2602.08304v1#S5): at the even period q=20, there are at least two inequivalent nonzero singular points, distinguished by their least periods 4 and 5. They are explicit algebraic witnesses. The original conjecture already has an independent public odd-clause disproof; this resolves the previously unrefuted even clause, not a new first disproof of the full bundled conjecture. Neither witness has least period 20, which the source does not require: its variety I′ is on all q-periodic words and includes smaller periods, as exemplified by the source's period 8 and 10 data.

## Exact witnesses

For a cyclic p-vector define Ψ_v(λ)=det(λI−A(C_p)−diag(v))−det(λI−A(C_p)). Under reflection antisymmetry, the only powers potentially present are λ^{p−2},λ^{p−4},… (source Corollary 4.5). Let

    V₄ = (1+i, 1−i, −1+i, −1−i).
    V₅ = (a, ia, 0, −ia, −a), with a²=1−2i.

The words are antisymmetric, nonzero and have least periods 4 and 5, respectively. For V₄ note that if v=(a,b,−b,−a), the λ² coefficient is −(a²+b²), and the constant coefficient at a²+b²=0 is −2ab+a²b², which vanishes at a=1+i,b=1−i since ab=2. These also follow directly from principal minors of the zero-potential cyclic adjacency matrix. For V₅, write v=(a,b,0,−b,−a). The odd coefficient polynomials from direct determinant expansion are

    Ψ_v(λ)=−(a²+b²)λ³ + (a²b²+2a²−2ab+b²)λ.

Here one may group quadratic terms as (2ab−a²)(λ³−2λ)+(−b²−2ab)(λ³−λ), and the sole quartic contributes a²b²λ. Setting b=ia makes the λ³ term zero, and the λ term is a²(1−2i−a²)=0. The 4-word is the earlier Faust–Liu/source construction; [TruReTuring's prose](https://www.trureturing.org/research/faust-friedman-omalley-ramos-sharma-2026-spectral-invariants-conjecture-3/) also verifies the 5-word and uses it for a distinct q=15 odd case. The use of these two words together at q=20 is not in those prior reports.

## Why repetition preserves the relevant equations

For any cyclic word of period p≥4, put A_j(λ)=[[λ−v_j,−1],[1,0]], and M_p(λ)=A_{p−1}⋯A_0. Determinant 1 and the recurrence u_{j+1}=(λ−v_j)u_j−u_{j−1} identify a nonzero Floquet solution of multiplier z with an eigenvector of M_p of eigenvalue z. The Floquet characteristic determinant has the form C_v(λ)−z−z⁻¹: only the two cyclic full-length determinant permutations contribute unpaired z or z⁻¹, each with coefficient −1. For each λ pick a nonzero z satisfying z+z⁻¹=tr M_p(λ), which always exists as a root of a quadratic with constant 1. Then there is a Floquet eigenvector, so C_v(λ)=tr M_p(λ). This proves the identity as polynomials for all λ, without assuming simple eigenvalues. Thus Ψ_v=0 exactly means equality of the traces with the free word. Repeating the p-word t times changes M_p to M_p^t. Its trace depends only on tr M_p, by the Cayley–Hamilton recurrence tr M^t=(tr M)(tr M^{t−1})−tr M^{t−2}, with initial traces 2,tr M. The repeated words therefore satisfy Ψ_v≡0 at every new q=tp. Reflection antisymmetry is preserved since q−1−j ≡ p−1−j mod p.

## Why both repeated points are singular

Each full spectral invariant f(v) is invariant under the cyclic shifts of the q coordinates (at z=1, conjugating the cyclic adjacency matrix), so at a point V with period p, df_V(w)=df_V(s^p w); hence df_V depends only on the average w̄=(1/t)Σ_{a=0}^{t−1}s^{ap} w over the repeats. The weaker implication alone is rank ≤p for the full Jacobian. On the antisymmetric tangent space it is stronger: reflection conjugates s^p to s^{−p}, so w̄ stays antisymmetric, and the invariant antisymmetric periodic tangent space has dimension ⌊p/2⌋. The q=20 specialized Jacobian at either repeated word therefore has rank at most 2, less than m=10. The scheme is zero-dimensional by source Theorem 4.6. A nonreduced point in a zero-dimensional scheme cut out by these m polynomials in m variables is detected by positive tangent dimension m−rank; equivalently a regular zero-dimensional local ring is a field. Both nonzero points are thus singular in the source's scheme sense (not the reduced variety sense).

All allowed symmetries (rotations, reflections, conjugation and negation) preserve least period; the two singular points therefore cannot be in the same orbit. This disproves the entire even clause's claimed uniqueness regardless of the separate proposed multiplicity value. More broadly, any two distinct divisors p≥4 of an even q carrying proper primitive antisymmetric solutions below q yield two singular orbits by the same argument.

A smaller non-explicit q=12 witness also follows from the solved existence of a period-6 antisymmetric word and the explicit period-4 word; periods 1–3 support no nonzero Floquet-isospectral-to-zero word (references in source, and antisymmetric repeats would force trace-square or one-variable obstructions). The fully exact q=20 construction is preferable as it requires no existence lemma for unknown words.

## Prior and scope

[TruReTuring](https://www.trureturing.org/research/faust-friedman-omalley-ramos-sharma-2026-spectral-invariants-conjecture-3/) gives the explicit odd q=15 one-orbit witness and labels the even clause and general repetition as open. Bounded exact searches found no older/public proof of two distinct even singular orbits. The source table only tests even q through 10, where the only possible proper periods q≥4 relevant to its repeated-word examples are 4 and 5 respectively. This disproof is independent of our uniform origin multiplicity and existence argument.
