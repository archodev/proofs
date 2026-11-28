# The exact generic CCD multidegree

**Primary source:** [original statement](https://arxiv.org/html/2602.16580v2#S4).

**Scope:** Conj. 4.2: graph multidegrees for the generic configuration, including s≥m, and resulting sum formula. This alone does not imply the specialized result in serial 39.

**Status: proved.** [Faulstich–Galgano–Neuhaus–Portakal, arXiv:2602.16580v2, §4](https://arxiv.org/html/2602.16580v2#S4), Conjecture 4.3 says that for four electrons and n≤12 the generic CC degree is (m−s+2)2^s−1, with m=6·binom(n−4,2), s=binom(n−4,4). The previously unknown entries in the paper's table are:
```
n=11: 3,195,455,668,223
n=12: 118,059,162,071,741,130,342,399
```
This uses the separate rigorous proof of source Conjecture 2.8 saved in the campaign, plus the following general elementary argument for every graph bidegree. It also proves the source's general quadrics Conjecture 4.2.

## Multidegree lemma

Over ℂ let Q₁,…,Q_s be degree-D homogeneous forms on ℙ^m, D≥2, and define
```
f([z₀:…:z_m])=[z₀^D:z₀^{D−1}z₁:…:z₀^{D−1}z_m:Q₁(z):…:Q_s(z)].
```
Let Γ be the closure of its graph on z₀≠0; let δ_i be its intersection number with a general source i-plane and i general target hyperplanes (0≤i≤m). Put B={z₀=Q₁=…=Q_s=0}. If s<m assume B has codimension at least s+1, and if s≥m assume B is empty. Then
```
δ_i = D^{min(i,s)}.
```

**Graph boundary contributes nothing.** The graph is irreducible of dimension m; its part above z₀=0 is a proper closed subset of dimension at most m−1. In the parameter space of m−i independent source hyperplanes and i independent target hyperplanes, any fixed graph point belongs to the chosen product section under m independent scalar conditions, one on each hyperplane. Incidence with the entire boundary therefore has dimension at most parameter dimension−1; the general product section misses it. This also proves generic proper intersection, since the corresponding incidence over all of Γ has dimension at most the parameter dimension. On z₀≠0 projection to the source is an isomorphism, so the intersection scheme is exactly the pullback equations there.

**For i≤s**, a general source i-plane does not meet B, including the case s≥m where B is empty. Thus the map is a morphism on this plane and its full graph is the restriction of Γ there. The i target equations pull back to i degree-D hypersurfaces. Their intersection is finite for a general choice by the incidence argument, and projective Bézout gives length D^i.

**For i>s**, the i pulled-back equations have the form
```
Σ_j c_{uj}Q_j(z)+z₀^{D−1}L_u(z)=0       (u=1,…,i),
```
where the coefficient matrix C is general and each L_u is a general linear form. C has rank s. Apply invertible row operations to reduce it to an identity matrix in the first s rows and zero in the other i−s rows. Since the pre-reduction L_u are independent general coefficient choices given C, the transformed L_u remain general. On z₀≠0 the latter rows give i−s linear equations, reducing the source i-plane to a general s-plane M. The remaining s equations on M are Q_j+z₀^{D−1}L'_j=0. At z₀=0 their common zeros would lie in M∩B, which is empty by the dimension hypothesis and general position. A positive-dimensional projective zero locus would meet the hyperplane z₀=0, so this intersection is finite, and its entire Bézout length D^s lies on z₀≠0. There the row reduction and division by the unit z₀^{D−1} preserve the local scheme. This gives δ_i=D^s. The s=0 case is the diagonal graph and is also covered by the argument.

## Application to CCD and independent generic-eigenpair interpretation

For CCD take D=2, z₀ the reference coordinate and Q_j=P_J; the map is exactly §4's homogenized exponential parametrization. The n≤12 case of Conjecture 2.8 gives codimension s for the common zero locus of the P_J in z₁,…,z_m, hence codimension s+1 for B in ℙ^m whenever m>0. The trivial m=0 case gives a point and degree one. The bidegree sum is the CC degree by [Sverrisdóttir, Algebraic Varieties in Second Quantization, arXiv:2505.17276v2, §6, Theorem 28](https://arxiv.org/html/2505.17276v2#S6), cited as Theorem 26 in the CCD paper because that is the numbering of [v1](https://arxiv.org/html/2505.17276v1#S6). The hypothesis there holds since a single supported excitation level 2 cannot be the sum of two positive supported levels. The relevant degree is the **sum** of graph bidegrees, not the degree under a Segre embedding (which would introduce binomial weights).

For a direct verification with the standard projected eigenproblem, let A be the general linear map in the projected rows of the generic Hamiltonian, from the target coordinate vector space to the m+1 reference-and-doubles rows. A general A has no kernel points on the target image (dimension m, hence generic codimension m+1 kernel avoids it). The graph then maps to ℙ^m×ℙ^m by ([z],[y])↦([z],[Ay]). At a fixed ([z],[y]), the condition Ay∈ℂz imposes exactly m independent linear conditions on A, so the general A has a finite diagonal inverse image and misses the graph boundary. On z₀≠0 the projected vector (y₀,y₁,…,y_m) is proportional to z, with nonzero reference. Thus each point in this inverse image is a projected generic eigenpair with its unique eigenvalue, and conversely. Generic smoothness on the incidence vector bundle over the smooth affine graph chart ensures these intersections are reduced for general A. The diagonal class in ℙ^m×ℙ^m is Σ_i h₁^{m−i} h₂^i; pulling back h₁,h₂ gives the graph's source and target hyperplane classes respectively, since A is base-point-free on its target image. Hence the eigenpair count is Σ_i δ_i directly. The reference row is essential: the paper's prose shorthand “level 2” in Eq. (4.1) is interpreted in the standard CC sense using the reference and doubles rows, consistent with the cited theorem, §1.2's reference equation, and the displayed graph definition. Omitting the reference row literally would leave a generically positive-dimensional system, not the degree in Conjecture 4.3.

Summing the bidegrees gives 2^s−1+(m−s+1)2^s=(m−s+2)2^s−1 for s<m. For general quadrics and s<m the base has expected codimension s+1 since their restrictions to z₀=0 are general. For general quadrics with s≥m the restrictions have no common projective zero, so the sum is Σ_{i=0}^m 2^i=2^{m+1}−1. This proves both cases of Conjecture 4.2 and all the stated cases of Conjecture 4.3, including n=11 and n=12.

## Relation to prior work

Checked the latest CCD arXiv revision (November 19, 2026); both statements remain labeled conjectures. Exact identifier/title/formula searches and searches of the Crab mathematics and EvidencePress listings found no exact resolution. This is limited screening; the argument is a straightforward application of standard multidegree and Bézout methods, not a broad priority claim. No source or public edits.

The four-electron application uses [the complete-intersection cutoff and its exact certificate](036-ccd-complete-intersection.md).
