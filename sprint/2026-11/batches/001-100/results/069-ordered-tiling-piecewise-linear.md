# Rational piecewise-affine ordered tiling thresholds

**Primary source:** [original statement](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/diractype-results-for-tilings-and-coverings-in-ordered-graphs/D300ECFD1BECC447157FC1745498B0BE).

**Scope:** Section 15 question: continuous rational piecewise-affine threshold in x for each ordered H, strictly increasing when H has an edge, with an exact finite LP.

Date: 28 November 2026 UTC. **Complete proof of the exact question.** Targeted prior screening found no earlier exact general result (not a claim of absolute priority).

## Source and result

Andrea Freschi and Andrew Treglown, “Dirac-type results for tilings and coverings in ordered graphs,” Forum of Mathematics, Sigma 10 (2022), e104, DOI 10.1017/fms.2022.92, arXiv:2112.02909. The last paragraph of §15, journal printed p.40, asks whether for every fixed ordered graph H the function f(x,H) is piecewise linear. This is distinct from Conjecture 15.1, immediately preceding it, about an additive constant bound on uncovered vertices at the almost-perfect threshold. Primary HTML: https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/diractype-results-for-tilings-and-coverings-in-ordered-graphs/D300ECFD1BECC447157FC1745498B0BE . The collection index calls this Q265. Definitions 1.14–1.15 and Theorem 1.16 give exactly f(x,H)=1-1/χ*_cr(x,H) for 0<x<1. Definition 1.14 requires each interval part ordering of a finite complete multipartite graph with equally large parts except possibly one smaller part to have an H-tiling covering at least x of its vertices. Copies are ordered non-induced subgraphs.

**Theorem.** For every nonempty vertex-ordered H, f(x,H) is continuous piecewise affine on 0<x<1, with finitely many pieces, all slopes and breakpoints rational. For H with any edge, it is strictly increasing on this interval. It is explicitly computable from the weak compositions of |H| into independent consecutive blocks. Its x=1 bottlegraph extension agrees with the left limit. Its x=0+ limits agree with source Proposition 14.4. For edgeless H, the threshold is identically zero: greedily group h vertices, covering all but at most h-1.

## 1. Normalized bottle shape and finite types

Write h=|H| and r=χ_<(H)≥2, the least number of independent consecutive blocks partitioning H. In any candidate bottlegraph with k positive parts and a largest part of size m, put c=m/|B|. By the defining formula for the critical chromatic number of a complete multipartite graph of this shape, χ_cr(B)=|B|/m=1/c, and (k-1)c<1≤kc. We may restrict to r≤k≤h: smaller k cannot support a copy; K_h already tiles perfectly with one copy for every order, so inf χ_cr≤h, whereas k≥h+1 with all parts nonempty gives χ_cr>k-1≥h.

For each such k use the compact parameter interval I_k=[1/k,1/(k-1)]. If the short part is in position j, the normalized capacity vector b^(j)(c) has c at all i≠j and 1-(k-1)c at i=j. The upper endpoint, where this part has zero capacity, is interpreted by deleting the empty part.

Let T_k be the finite set of weak compositions a=(a_1,...,a_k) of h into k places for which the h ordered vertices, cut into the consecutive blocks of lengths a_i, have no edge within a block. These are exactly the potential occupancy vectors of ordered H copies in an interval-ordered complete k-partite graph, subject to the individual part capacities. Indeed the monotone embedding puts consecutive vertex blocks in parts, and conversely arbitrary vertex sets of those sizes in each part provide a copy upon ordered alignment. This also shows that if nonnegative integer multiplicities n_a have Σ_a a_i n_a≤b_i N for integer part sizes b_i N, one realizes them simultaneously by first allocating disjoint sets in each part and then aligning each copy; interleaving copies is harmless, and one may even choose disjoint consecutive sets within each part. The set T_k does not depend on the chosen position j of the small part.

Put A_k for the matrix with columns a in T_k, and let

  Y_(k,j)(c)=h max{ Σ_a λ_a : λ≥0, A_k λ≤b^(j)(c) },
  Y_k(c)=min_(1≤j≤k) Y_(k,j)(c).

A λ_a is the number of copies of type a divided by the total host order. The maximum is attained: summing its k resource constraints gives hΣλ≤1, and λ=0 always works. The same independence of allocations means these LPs are the exact rational-scaled packing problem, not a relaxation with residual asymptotic loss in the optimum.

## 2. Dual formula and continuity

LP duality gives Y_(k,j)(c)=h min_{u≥0,A_k^T u≥1} b^(j)(c)·u. We can impose u_i≤1 without changing the minimum: replacing each coordinate above 1 by 1 preserves all constraints because the entries in A_k are nonnegative integers, and each affected constraint already gets at least 1 from a truncated positive entry. The objective is not increased. Let V_k be the finite set of vertices of this compact rational dual polytope; it is nonempty (u_i=1/h is feasible since all column sums are h). Minimizing first over the vertices and then over j, or conversely, yields

  Y_k(c)=min_{u∈V_k} h [ c Σ_i u_i + (1-kc) max_i u_i ].

Indeed b^(j)(c)·u=cΣu+(1-kc)u_j and 1-kc≤0. Each expression in this finite lower envelope is affine with rational coefficients. All slopes are nonpositive, since Σu≤k max_i u_i. A zero slope requires u constant; feasibility then gives u_i≥1/h, so the entire constant expression is at least 1. It follows that Y_k is continuous and nonincreasing, and if c_1<c_2 and Y_k(c_1)<1 then Y_k(c_2)<Y_k(c_1): any line attaining the minimum at c_1 has negative slope, so bounds the value at c_2 strictly from above. A plateau at 1 is the only possible plateau.

At neighboring common endpoints c=1/k, Y_k(c)=Y_(k+1)(c): on the k-side all k parts have the same capacity, and on the (k+1)-side the unique zero part can be deleted. More formally, any packing using a type with positive entry in the zero part has λ=0; zero-insertion and deletion identify the remaining types with T_k. At c=1/h, Y_h=1 (one vertex per part). At c=1/(r-1), Y_r=0 since an (r-1)-part host has no copy. At any interior point of I_k with positive capacities, at least one type can be packed to positive mass since k≥r. Thus the functions glue to one continuous nonincreasing piecewise affine Y(c) on [1/h,1/(r-1)], with no nontrivial plateau below 1, and Y assumes every value in [0,1]. The endpoints of its pieces are rational because they are intersections of rational lines or the rational endpoints of I_k.

## 3. Equality with the integer bottlegraph infimum

For 0<x<1 let c_x be the unique c with Y(c_x)=x, equivalently the largest c with Y(c)≥x. Any genuine x-bottlegraph for r≤k≤h yields feasible packing vectors at its rational c, by dividing all tile counts by its order. Thus its c≤c_x. A bottlegraph with more than h parts has c<1/h≤c_x, so cannot improve the optimum.

Conversely, any rational c in the domain with Y(c)≥x can be realized by an actual x-bottlegraph. For each of the finitely many short-part positions choose a rational optimal λ for its packing LP, which exists because b^(j)(c) is rational and the feasible polytope is compact. Pick one positive common denominator N clearing all these λ and capacities for all positions. The single host with integer capacities Nb^(j)(c), under each of its possible part orders j, now admits the desired packing by the direct independent allocation from §1; it covers at least xN. If a zero capacity occurs, delete that part to get the corresponding genuine balanced host. There is no issue at the k=2 right endpoint: it is infeasible for x>0. This constructs a sequence with rational c tending to c_x from below, since all c<c_x in the domain satisfy Y(c)>x. It does not require that x itself be rational.

Therefore sup_B c= c_x and χ*_cr(x,H)=1/c_x. Thus f(x,H)=1-c_x. Inverting the finitely many negative-slope rational pieces of Y gives continuous strict increase and rational piecewise affinity as claimed. At x=1, the right end of the possible unit plateau is rational, so the same denominator construction gives the exact 1-bottlegraph value, in agreement with the almost-perfect interpretation. At x→0+, c_x→1/(r-1), giving the source's natural endpoint 1-1/(r-1); the literal demand to tile zero vertices is of course vacuous.

## Priority and scope

The journal proves χ_<=2 and small-x special cases (among others §14), plus some explicitly piecewise linear complete multipartite cases (Proposition 14.3), and itself asks the general question in §15. The prior searches used exact author names, key phrase, x-bottlegraph, minimum degree and the quoted question, and domain-targeted Diderot searches for Freschi and bottlegraph/piecewise linear; no exact solution appeared. This proof does not give exact finite-host degree threshold, the error-free almost-perfect bound Conjecture 15.1, or piecewise linearity for other tiling parameters.
