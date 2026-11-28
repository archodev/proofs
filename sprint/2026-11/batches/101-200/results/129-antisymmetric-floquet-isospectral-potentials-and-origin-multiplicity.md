# Antisymmetric Floquet-isospectral potentials and origin multiplicity

**Primary source:** [Original problem](https://arxiv.org/html/2602.08304v1).

**Verified scope:** Faust et al. C1 for q>3 and the linked exact C3 origin multiplicity 2^floor(q/2); no least-period restriction, one bundle.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Antisymmetric periodic potentials Floquet isospectral to zero

Full positive resolution of Conjecture 1 of [Faust–Friedman–O'Malley–Ramos–Sharma, arXiv:2602.08304v1, §4](https://arxiv.org/html/2602.08304v1#S4), valid for every integer q>3. The same argument gives the exact origin multiplicity claimed in Conjecture 3's last clause. Do not count the two findings independently if counting disjoint mathematical mechanisms; the latter is the former's key lemma. They do not resolve Conjecture 2 or the other Conjecture 3 clauses.

## Claim and determinant normalization

Let q≥4, m=⌊q/2⌋, and use indices j=0,…,q−1. The antisymmetric specialization is v_{q−1−j}=−v_j, with the centrally fixed vertex set to 0 when q is odd. There are m independent complex variables. Let A be the adjacency matrix of the q-cycle. Write

    Ψ_v(λ)=det(λI−A−diag(v))−det(λI−A).

The source may use det(L−λI), introducing only uniform nonzero normalization signs in its coefficient generators. At Floquet multiplier z≠0 its two wrap entries carry z and z⁻¹. In the determinant permutation expansion, a cycle of length≥3 must be a full q-cycle; its two possible oriented terms are independent of v and cancel in the difference. Every remaining permutation uses only fixed points and edge transpositions, with any wrap z paired with z⁻¹. Thus Ψ_v is exactly the characteristic-polynomial difference at every Floquet multiplier. Ψ_v≡0 is the required Floquet isospectrality, including multiplicity.

Only the m coefficients at λ^{q−2},λ^{q−4},…,λ^{q−2m} can be nonzero under the specialization. To see this, swap v with −v, a reflection of the cycle: Ψ_v=Ψ_{−v}. Also, each non-cancelled determinant term has q−2t fixed points and t edge transpositions, so simultaneously sending λ and v to their negatives multiplies its product of fixed-point factors by (−1)^q. Consequently Ψ_v(−λ)=(−1)^q Ψ_v(λ), and each coefficient is an even polynomial in v. Its constant terms in v vanish by definition. These are source Corollary 4.5 and the generators of I′ up to signs.

## Quadratic terms are Fourier squares

For each unordered pair i,j, the coefficient v_i v_j in Ψ_v is the principal minor of λI−A obtained by deleting i,j (both diagonal selections have negative signs). With cyclic distance d=min(|i−j|,q−|i−j|), the remaining vertices are the disjoint paths on d−1 and q−d−1 vertices. A path on ℓ vertices has characteristic polynomial Q_ℓ(λ)=U_ℓ(λ/2), with Q_0=1, Q_1=λ, Q_ℓ=λ Q_{ℓ−1}−Q_{ℓ−2}. Thus the full quadratic-in-v part is

    Σ_{d=1}^{m} C_d Q_{d−1}(λ) Q_{q−d−1}(λ),

where C_d sums v_i v_j over all unordered cyclic-distance-d pairs. The m displayed products form a basis of the m-dimensional space spanned by λ^{q−2},λ^{q−4},…,λ^{q−2m}. Indeed, at λ=2 cos θ, multiply each by 2 sin² θ to get cos((q−2d)θ)−cos(qθ). The frequencies q−2d are nonnegative and pairwise distinct and differ from q, and independent since cos(kθ) with distinct nonnegative k are polynomials in cos θ of distinct degrees (or by Fourier orthogonality).

Set R_d=Σ_j v_j v_{j+d}, all indices modulo q. For 1≤d<q/2, C_d=R_d, since the positive cyclic step d lists each unordered pair exactly once. When d=q/2, C_d=R_d/2. We have R_{−d}=R_d, and Σ_d R_d=(Σ_j v_j)²=0 from antisymmetry. Hence R_0 is determined linearly by the m other distances. If ω=e^{2πi/q} and v̂_k=Σ_j v_j ω^{−kj}, then the DFT of R is

    R̂_k = v̂_k v̂_{−k}.

The m coordinates R̂_1,…,R̂_m form another linear coordinate system on the vector space of symmetric cyclic sequences of sum zero: R̂_0=0, other frequencies determined by R̂_{−k}=R̂_k, and the DFT is invertible. Finally, replace j by q−1−j in the Fourier transform to get

    v̂_{−k} = −ω^{−k} v̂_k.

Also v̂_0=0. The m independent Fourier coordinates y_k=v̂_k, k=1,…,m, determine all others by this equation; for even q and k=m the equation is tautological, since ω^{−m}=−1. Thus the quadratic parts of the m spectral equations are transformed by an invertible constant linear combination and linear coordinate change into y_1²,…,y_m², because R̂_k=−ω^{−k} y_k². The full equations can therefore be written f_i=y_i²+terms of total degree at least 4.

## Exact local length, elementary proof

Work in the local polynomial ring at y=0 and use the lowest nonzero homogeneous degree of a germ. Let J=(f_1,…,f_m). Its homogeneous initial ideal is exactly (y_1²,…,y_m²). Inclusion of the square ideal follows from the initial forms of the generators. For the reverse, let g=Σ_i a_i f_i be nonzero and p=min_i ord(a_i). If ord(g)=p+2, its initial form is a combination of the squares. Otherwise the degree-p leading pieces A_i of the coefficients (0 when ord(a_i)>p) satisfy Σ_i A_i y_i²=0. This homogeneous syzygy is a combination of the elementary syzygies y_j² e_i−y_i² e_j: group terms by the monomial M in the sum, pick one index j with y_j²|M, and route all contributions from each other index i through j using M/(y_i² y_j²), a monomial as these squares are relatively prime. The coefficients sum to 0 for that monomial M, so the j-component agrees as well. Replace those elementary syzygies by the exact syzygies f_j e_i−f_i e_j and subtract the same combinations from the coefficient vector (a_i). The representation of g is unchanged while p strictly increases. Iteration is finite, since always p+2≤ord(g). At equality its initial form is in the square ideal, proving the claimed initial ideal.

Consequently the associated graded local quotient is the square-zero complete intersection C[y]/(y_i²), with 2^m squarefree monomials as a vector-space basis. The local ring has length 2^m, equal to the length of its graded pieces. One can already see the existence argument from the weaker upper bound ≤2^m, as each square is in the initial ideal, but exact equality proves the orbit-independent origin clause of Conjecture 3.

## Total scheme length and existence

By the paper's [Theorem 4.6 and Corollary 4.7](https://arxiv.org/html/2602.08304v1#S4), the finite full specialized scheme has length 2^m m!, since its grevlex ideal has initial monomials u_1²,u_2⁴,…,u_m^{2m}. Alternatively each of the m generators of degree 2i has leading form a nonzero normalizing sign times e_i(u_1²,…,u_m²). These leading homogeneous forms have no common nonzero zero (the u_i² would be roots of t^m), so the homogenizations have no common point at infinity. The projective intersection is finite and Bézout gives length ∏_{i=1}^{m}(2i). Since q>3 implies m≥2, the total 2^m m! strictly exceeds the local contribution 2^m at zero. Thus some nonzero complex point exists, giving the required potential. The conclusion concerns q-periodicity as stated, with no claim of least period exactly q.

## Priority and neighboring conjectures

- [Source listing](https://arxiv.org/abs/2602.08304) has only the 9 Feb 2026 v1 as of this audit. The author cite [Faust–Liu previous construction](https://arxiv.org/html/2602.08304v1#S4) for q divisible by four (Conj.1), and the source reports finite computations. Their previously cited proof of general nonsymmetric existence for q>3 does not impose this linear reflection-antisymmetry.
- [TruReTuring's exact public work](https://www.trureturing.org/research/faust-friedman-omalley-ramos-sharma-2026-spectral-invariants-conjecture-3/) refutes the separate odd nonzero regularity clause of Conjecture 3, using a nonzero singular solution at q=15. It explicitly records the origin-multiplicity clause as open. Its exact q=5 witness is not a uniform existence proof.
- Searches for exact title, arXiv ID, “antisymmetric,” numbering and tracker found no explicit resolution of Conjecture 1 for all q or of the origin clause. Do not imply this is exhaustive literature certification. The source's Conjecture 2 asks for conjugate-reflection rather than negative-reflection symmetry. Imposing both would force a purely imaginary potential, whose sum of v_j² cannot vanish except at zero, so the complex Bézout argument here does not settle it.

## Odd conjugate-reflection side result (not a resolution of Conjecture 2)

No nonzero odd-q conjugate-reflection-symmetric isospectral potential can have support of size at most four. Here q≥5 and after rotation index the reflection by j↦−j, whose only fixed vertex is 0. Isospectrality of A+diag(v) and A gives Σ v_j=Σ v_j²=Σ v_j³=0 by comparing traces of powers 1, 2, 3. For the cubic trace, tr(A² diag(v))=2Σ v_j and tr(A diag(v)²)=0, so the statement holds for the q-cycle directly. Support at most three is therefore impossible by the elementary-symmetric identities applied to its at most three nonzero entries. Support of four must be two mirrored pairs ±p, ±r, with 1≤p<r≤m; the fixed vertex cannot be included since all other support is paired. The first trace condition parameterizes the pair values as x±iy and −x±iw with x,y,w real. The other two give y²+w²=2x² and x(y²−w²)=0; if x=0 then the whole potential vanishes, so y²=w²=x². Its four values are consequently x times {1+i,1−i,−1+i,−1−i} with fixed relative pairs (either orientation within each pair).

Write the support's cyclic gaps as a,b,a,d, where a=r−p>0, b=q−2r is odd and d=2p is even. The cubic-in-x term of Ψ is the only odd-in-λ-parity contribution remaining after the vanished linear term, since q is odd, and therefore must vanish identically. Expand by the three chosen diagonal entries: their coefficient is minus their product times the free path determinants between those three selected vertices. For the two choices omitting a member of the first conjugate pair, the gap multiset is {a,b,a+d}; for the other two it is {a,d,a+b}. Products of the three normalized potential values sum to 4 in the first case and −4 in the second, since the product of all four normalized values is 4 and the reciprocals of each conjugate pair sum to ±1. Thus, up to the nonzero factor −4, the cubic coefficient is

    Q_{a−1}(λ)[Q_{b−1}(λ)Q_{a+d−1}(λ)−Q_{d−1}(λ)Q_{a+b−1}(λ)].

The bracket at λ=2cosθ, multiplied by sin²θ, equals sin(bθ)sin((a+d)θ)−sin(dθ)sin((a+b)θ)=sin(aθ)sin((b−d)θ), not the zero function because a>0 and b,d have opposite parity. This rules out every four-site candidate. Direct BigInt Gaussian-coefficient subset computations also found none at odd q≤101, but the displayed identity proves the full four-site obstruction. The source's for-even-q four-site witness uses equal opposite arcs, the exception excluded here.

For odd q, no potential can be simultaneously nonzero isospectral, antisymmetric about one reflection, and conjugate-reflection symmetric about any (possibly different) reflection. Indeed their composition gives v̄=−s^h v for a cyclic shift s^h; conjugating again gives v=s^{2h}v, and since q is odd this also implies v=s^h v. Then v̄=−v, so all entries are purely imaginary and Σ v_j²=0 forces zero. Thus Conjecture 1's existence cannot be converted directly to Conjecture 2 by choosing a different reflection axis.
