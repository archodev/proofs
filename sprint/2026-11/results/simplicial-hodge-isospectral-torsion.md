# Identical unweighted simplicial Hodge spectra with unequal integral torsion

**Complete affirmative answer** to Taeyi park, [MathOverflow 516263](https://mathoverflow.net/questions/516263/can-two-simplicial-complexes-have-identical-hodge-spectra-but-different-integral), Oct. 22, 2026. There are explicit connected finite abstract simplicial complexes K and K' of dimension two whose unweighted combinatorial Hodge Laplacians are cospectral, degree by degree with multiplicities, yet

    H_1(K; Z) = C4 × C4,     H_1(K'; Z) = C2 × C2 × C2.

Two is the minimum possible dimension: a finite complex of dimension at most one is a graph and its integral homology is torsion-free. The construction also gives a pair whose torsion orders differ at each prescribed prime, using a potentially different pair for each prime.

## 1. A concrete finite group and two almost-conjugate subgroups

Put F=F4=F2[ω]/(ω²+ω+1). On F×F use the group G of transformations

    (u,v) -> (u+x, a v+b u+y),     x,b,y in F and a in F×.

They are bijective, closed under composition, and specified uniquely by the four coefficients. Thus |G|=4³·3=192. For any additive map f:F→F, take H_f defined by a=1 and b=f(x). In coordinates (x,y) its multiplication is

    (x,y)(x',y')=(x+x', y+y'+f(x)x').

Hence it is a subgroup of order 16. Take H for f(x)=x and J for f(x)=x². They are almost conjugate, meaning that every G-conjugacy class meets them in the same number of elements. For fixed x≠0 conjugate the entire y-fiber in H by (u,v)↦(u,xv). This retains x, sends b=x to x² and sends y to xy, bijectively matching the x-fiber in J. For x=0 both fibers coincide. Together these bijections preserve conjugacy class.

The first group H is abelian with square (0,x²). It has exponent four and exactly four elements with square the identity, so is C4×C4. In J, all commutators are central, with second coordinate of the form x²x'+(x')²x. This is zero if either x or x' is zero or if they coincide. Otherwise it equals xx'(x+x')=1, the product of all three nonzero elements of F. Thus the derived subgroup consists exactly of (0,0) and (0,1). Every square in J has form (0,x³) and lies in that derived subgroup. Therefore the abelianization J_ab is an elementary abelian group of order 8, as asserted.

## 2. An explicit abstract simplicial complex with simply connected free cover

For the most concise face-list construction, let X0 consist of vertices (i,g), i in {0,1,2}, g in G, and all simplices having at most one vertex of each type i. In other words X0 is the join of three copies of the discrete group set G. It is connected and simply connected: it is the union, one for each vertex of type 2, of cones on the connected complete bipartite graph formed by types 0 and 1. Every two distinct cones intersect exactly in that connected graph, so repeated van Kampen gives trivial fundamental group.

G acts by left multiplication on g in each type. The action is free on the topological realization: an element fixing a point preserves its unique supporting face and fixes its at-most-one vertex of each type, and left translation has no fixed vertex except for the identity. Pass to X=sd(X0), its barycentric subdivision, whose simplices are chains of nonempty faces of X0. For either subgroup S=H or J, K_S is the abstract complex with vertex set the S-orbits of nonempty X0 faces and simplices the sets of orbits obtained from chains. This is genuinely an abstract simplicial quotient rather than a quotient with repeat simplices. If two chains give the same set of face orbits, first align their top faces by an element of S. Each lower face inside that common top face is then uniquely determined by its set of original vertex types, which the orbit preserves. Thus the two chains agree after that alignment. Also no two faces in a strict chain can be equivalent because their dimensions differ. The quotient realization is |X|/S and the covering is free. Therefore π1(K_S)=S and H1(K_S;Z)=S_ab. The number of vertices of this direct face-list choice is 449,316 for each quotient; Section 5 gives smaller explicit choices if size matters.

## 3. Unweighted Hodge spectra descend exactly

For an oriented i-simplex σ on K_S, orient every lift to agree with its orientation. Concretely use increasing face dimensions in each chain, an orientation preserved by S and G. Let U_i(σ)=|S|^(-1/2) sum over all its |S| lifts. This sends the orthonormal simplex basis isometrically onto the invariant chains C_i(X;R)^S, since distinct quotient simplices have disjoint lift sets and each orbit sum has squared norm |S|.

For each particular face incidence ρ⊂σ downstairs, every lift of σ has one corresponding face lifting ρ, with the same incidence sign. The map between the two lift sets is an S-equivariant map between free transitive S-sets, hence a bijection. Thus the normalized orbit sums intertwine each boundary, not only up to scale:

    ∂_i^X U_i = U_(i−1) ∂_i^(K_S).

As the action is orthogonal and commutes with each boundary, it also commutes with the adjoints. The invariant subspaces are reducing for the Laplacians, and taking adjoints in the displayed identity identifies ∂_i^T on the quotient with the restriction of (∂_i^X)^T on invariant chains. This verifies the precise unweighted down and up Laplacian terms and shows U_i L_i(K_S) = L_i(X) U_i.

For any eigenvalue λ of L_i(X), its eigenspace W is a finite-dimensional G-representation. The multiplicity of λ on K_S is dim W^S, namely the trace of the averaging projection

    (1/|S|) sum_(s in S) s|W.

Conjugate elements of G have the same trace on W. The conjugacy-preserving bijection between H and J from Section 1 implies these averages have equal traces. Thus all L_i(K_H), L_i(K_J) have identical spectra counted with multiplicity. Section 2 and the two abelianizations give the claimed unequal integral torsion. This uses precisely the standard ordered oriented simplex bases, with no metric or weights inherited from any manifold.

## 4. Every prime and scope/priority

For an odd prime p use F=F_(p²) instead of F4 in the same group and compare f(x)=x with f(x)=x^p. For x≠0 conjugation by scaling v by x^(p−1) matches the x-fibers, so they are again almost conjugate. Both groups now have exponent p: the p-th power in these coordinates adds p y + binomial(p,2) f(x)x, which is zero. The first is abelian of order p⁴. The second has commutator subgroup consisting of central translations by the one-dimensional kernel of the trace map F→Fp. Indeed all x^p x' − (x')^p x have trace zero, and a nonzero one arises by taking x=1 and x' outside Fp, generating this additive subgroup. Thus the two abelianizations have orders p⁴ and p³, and are C_p⁴ and C_p³. The same explicit two-dimensional construction applies.

The question cites [Bartel–Page, arXiv:1601.06821 / J. Topology 9 (2016)](https://arxiv.org/abs/1601.06821) for smooth isospectral manifolds with unequal torsion. Section 3 is the finite simplicial version of the familiar Sunada representation argument. One could also lift any fixed triangulation of a common base of the known Sunada manifold examples to obtain the unweighted simplicial result, but the present exact face lists and group arithmetic do not rely on that transfer or on computations of manifold homology. Searches by the exact public ID/title, specific unweighted Hodge/torsion wording, indexed Left to Solve and TruReTuring results, and all private math-research notes found no exact earlier simplicial result; the queried Left to Solve target page returned a cache miss, so this is not an exhaustive novelty claim. The source MathOverflow page showed no answers at verification time.

## 5. Optional smaller explicit face lists (4,332 vertices per quotient)

For a more compact complex use a finite presentation of the same G. In this paragraph all commutators mean [s,u]=sus^(−1)u^(−1). Write U_1,U_ω for the two unit input translations, B_1,B_ω for the two shears, V_1,V_ω for the two central output translations, and T for scaling v by ω. Impose:
1. The six U/B/V generators are involutions; T³=1.
2. The two U's commute, the two B's commute, and the two V's commute with each other and every U/B generator.
3. [B_1,U_1]=V_1, [B_1,U_ω]=[B_ω,U_1]=V_ω, and [B_ω,U_ω]=V_1 V_ω.
4. T commutes with both U's. Conjugation by T sends B_1→B_ω, B_ω→B_1 B_ω, V_1→V_ω, V_ω→V_1 V_ω.

These hold in G and give it exactly: move T to the right using (4), and order U,B,V using (2),(3), reducing binary exponents using (1). There are at most 2⁶·3 possible normal forms; the displayed seven affine transformations generate the 192-element G, so the surjection is an isomorphism. Treat each equality in the chain in item 3 as the separate relator equating that commutator to V_ω. The presentation has 28 relators with total word length 106.

Make the base graph a wedge of seven 3-edge loops, meeting only at the common initial vertex, with each loop oriented and assigned one generator. For each written relator of length ℓ, take a fresh source cycle p_0,...,p_(3ℓ−1). Trace its word on the base graph, writing s_i for the image of p_i. For each source edge oriented p_i→p_(i+1), add triangles {p_i,p_(i+1),s_(i+1)} and {p_i,s_i,s_(i+1)}; also add {c,p_i,p_(i+1)} with a fresh cone apex c for this relator. Indices are cyclic. This is the simplicially triangulated mapping cylinder of the relator loop capped by a cone, so attaching it imposes the relator by van Kampen. It is an abstract simplicial complex: different relators have disjoint new vertices, adjacent source rectangles share their intended vertical edge, nonadjacent rectangles meet only in the target graph except for shared source endpoints of consecutive rectangles, and the two cylinder triangles have respectively two or one fresh rim vertices and unique incident source edge. There is no collapsed source edge because the generator loops are ordinary 3-cycles. Any quotient lifted triangulation is again abstract, since each lifted simplex maps injectively onto a base simplex and a lift of it is determined by a lift of any one of its vertices.

This base has (361, 1293, 954) simplices in dimensions 0,1,2, counted from 15 base vertices, 21 base edges, 318 source rim vertices/edges, 28 apexes, one vertical/diagonal/cone edge per source edge, and three triangles per source edge. Its universal cover is finite as π1=G, and each subgroup cover has index 12. Taking those two covers gives (4332, 15516, 11448) simplices each, with precisely the same proofs of spectral equality and unequal torsion. The simple join construction in Section 2 already suffices, without the smaller presentation.
