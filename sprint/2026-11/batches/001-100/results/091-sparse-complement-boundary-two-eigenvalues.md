# Exact two-eigenvalue classification at the sparse complement boundary

**Primary source:** [original statement](https://doi.org/10.13001/ela.2026.9443).

**Scope:** Conj. 5.5: full corrected q(G) classification at |E(Gbar)|≤n−2. Only double-star plus isolate and K3 plus two isolates give q=3; latter known n=5 exception, not claimed newly discovered. New proof covers remaining boundary and establishes original claim for n≥6.

**Full corrected characterization.** Let G be a finite simple graph on n≥3 vertices, and put H=\bar G. If e(H)≤n−2, then q(G)=3 exactly when H is either S_{a,b} ⊔ K1 (a possibly degenerate double star and an isolate) or K3 ⊔ 2K1. In every other case q(G)=2. In particular Barrett–Fallat–Furst–Nasserasr–Rooney–Tait [Conjecture 5.5, p. 160](https://journals.uwyo.edu/index.php/ela/article/download/9443/7389/28681) is false as written; it holds as stated for n≥6. The five-vertex exception's value is already covered by the known complete split results and is not the research contribution. The contribution is the full general repaired boundary, including arbitrary nonbipartite complements with exactly n−2 edges.

## Prior available facts and reduction to stripped cyclic components

By Nguyen [arXiv:2611.09111v1, Theorem 1.1](https://arxiv.org/html/2611.09111v1), the case e(H)≤n−3 is already done. For e(H)=n−2 with bipartite H, the original authors' Theorem 4.1 gives exactly the double-star exception, with q=3 for those graphs. It remains to handle e(H)=n−2 and nonbipartite H.

A Gram representation M of a graph F in this proof is *faithful* when its nonzero rows m_i satisfy m_i·m_j=0 exactly at the edges of F, for i≠j. It is *stress-free* when XM=0 for symmetric X supported on E(F) with zero diagonal implies X=0. Use the following already established facts from [Nguyen, §§3–6](https://arxiv.org/html/2611.09111v1#S3):

- A disjoint union of unicyclic graphs has a faithful, pairwise nonparallel stress-free Gram representation, in dimension 3 when no chosen base cycle has length 4, and otherwise dimension 4. Separate component representations can be jointly put in the same ambient space by generic rotations; adding a leaf in Gram space uses a generic vector orthogonal to its parent and preserves stress-freeness. Lemma 3.2.
- Any one additional required orthogonality at a nonedge is realized by adding one column while preserving faithfulness, nonparallelity and stress-freeness. Lemma 3.3. Reducing ambient dimension to effective row rank preserves these.
- A faithful, pairwise nonparallel stress-free full-column-rank Gram representation of rank r≥3, after positive rescaling, can be made tight by adding T universal vertices (isolates in F), with the strong spectral property (SSP), whenever T≥r, or T=r−1 and F is not complete. The resulting rows are again pairwise nonparallel. Lemma 5.1.
- If a rank-r SSP projector with pairwise nonparallel nonzero Gram rows exists for \bar H0, with r≥3, adding a pendant vertex to H0 preserves all these properties on the complement. Lemma 6.1. (SSP means that every symmetric zero-diagonal X supported on the complement edges of the projector's graph and commuting with the projector is zero.)
- Simple positive spectrum for M^T M can be achieved by positive row scaling (Lemma 4.1(i)). Such scaling preserves the Gram properties (Lemma 3.5).
- If a T×d rank≥2 matrix W0 has W0W0^T nonscalar, and W0 m_i≠0 for every old row m_i, rotate W0 on the left in O(T) so that all new row products are mutually nonzero and nonzero with every old row, and all combined rows are nonparallel whenever the old rows already are. Lemma 4.2.

Let F be the union of the stripped 2-cores of the components of H containing cycles (iteratively delete leaves in those components), and let T be the number of tree components of H, including isolates. Put k=e(F)−v(F). Deleting a pendant vertex removes one edge and one vertex, hence k equals the total excess of the original cyclic components. Counting the tree components gives e(H)=n+k−T, hence T=k+2. Each deleted leaf of a cyclic component may eventually be restored in reverse peeling order; for each tree component, retain one root and later add the remaining vertices in parent-before-child order. Thus it suffices to construct a faithful SSP tight frame with pairwise nonparallel rows at the seed F ⊔ T K1, except that in the triangle cases we retain one extra vertex initially if needed. F remains nonbipartite.

## Case I: rank budget r≤k+3

If each connected component of F has some cycle of length different from 4, choose it as that component's unicyclic basis and start Nguyen's representation in R^3, then add one column per omitted edge. This gives r≤k+3.

The same bound follows if **any one** component F' has at least two independent cycles, all of length 4. Choose a spanning tree and two non-tree edges in F' to give a connected bicyclic spanning subgraph. Its stripped core is a theta graph (three internally vertex-disjoint paths between two branch vertices), two cycles sharing one vertex, or two vertex-disjoint cycles joined by a path. This classification follows from minimum degree two and total excess degree sum two: there is either one degree-four vertex or two degree-three vertices; follow degree-two chains between the higher-degree vertices. In the theta case all three cycles have length four, so all three paths have length two, giving K2,3. In the remaining cases the two cycles have length four.

These bicyclic seeds all admit a faithful nonparallel stress-free representation in dimension 4:
- For K2,3, put its two rows from the smaller part as a spanning nonorthogonal pair in a 2-plane, and its other three rows as generic pairwise nonorthogonal nonparallel rows in the perpendicular 2-plane. Writing a stress with offdiagonal part Z between the parts, the stress equation on the three-vertex part is Z^T M_1=0. The two rows M_1 are independent, hence Z=0.
- A four-cycle can be glued at any prescribed root among already placed pairwise nonparallel rows in R^4. Choose the opposite vertex's row w generic, so it has nonzero products with all old rows and no old row other than the root belongs to L=span{root,w}. This is possible since one excludes finitely many proper hyperplanes and 2-planes. Place the two common neighbors as generic nonparallel nonorthogonal rows in L^perp. These have nonzero products with all old rows besides the root. This constructs the two-four-cycle seeds, with generic pendant Gram additions first along a connecting path if necessary. At either neighbor of a cycle's possible attachment point, the stress equation uses two nonparallel rows and kills both incident edge coefficients, clearing all four cycle-edge stresses. Any path between cycles then has a single surviving incident coefficient at an endpoint, and successive removal kills the path. Attached trees reduce by leaf stripping.

Take this rank-4 bicyclic basis in F' and unicyclic bases in the other components, orienting components generically in R^4. It uses one more initial edge than the usual all-unicyclic basis, so only k−1 extra columns are needed, giving r≤k+3. Whenever this rank budget applies and F is not complete, T=k+2≥r−1, so Nguyen's completion and pendant-extension lemmas settle the desired graph. If F is complete on s≥4 vertices, faithfulness makes r=s, and T=binom(s,2)−s+2≥s so the full-budget completion applies. The complete F=K3 case is below.

## Case II: genuine isolated C4 component of F

If Case I does not apply, some component has only cycles of length 4 and no such component is multicyclic. After stripping leaves, such a unicyclic component must itself be a four-cycle C, and is disjoint from the remaining core B=F−C. Since F is nonbipartite, B is nonbipartite and in particular contains a cycle. Its excess is k (the removed four-cycle contributes zero). Let M_B be Nguyen's faithful nonparallel stress-free frame of effective rank r_B, with 3≤r_B≤k+4, and scale it so Q_B=M_B^T M_B has simple positive spectrum on its span. Work in ambient dimension d=max(4,r_B)≤k+4, padding M_B by zero columns if r_B=3. Q_B has simple spectrum on the entire R^d, as at most one zero has been added.

We build the four-cycle rows with covariance Q_C so that Q=Q_B+Q_C has a largest eigenvalue α of multiplicity exactly two, making T=k+2≥d−2 anchors sufficient. Two additional facts, avoidance of rows in the top eigenspace and SSP, will be proved explicitly.

**Choose orthogonal planes.** Write Q_B in its orthonormal eigenbasis and take a unit vector h_1 generic such that:

1. all eigenbasis coordinates of h_1 and all m_j·h_1 for rows of M_B are nonzero;
2. no m_j belongs to K_3(h_1)=span(h_1,Q_B h_1,Q_B² h_1);
3. for every m_j,
`||h_1||² (m_j·Q_B h_1) − (h_1·Q_B h_1)(m_j·h_1) ≠ 0.`

These are complements of finitely many proper real algebraic conditions. For condition 2, for each given m_j choose an eigenbasis coordinate where it is nonzero and choose a test h_1 supported on three other eigenaxes, with all three coefficients nonzero; Vandermonde implies K_3 spans those axes, and m_j lies outside. Thus an appropriate four-by-four minor is not identically zero. For condition 3, test h on two eigenaxes p,q with m_j,p≠0; the corresponding polynomial is
`(λ_p−λ_q) h_p h_q (m_j,p h_q − m_j,q h_p)`,
which is not identically zero. These conditions are homogeneous, so one may normalize h_1.

Take a unit h_2 in K_3(h_1)^perp with m_j·h_2≠0 for all j, which is possible by condition 2 and d≥4. Neither h_i is a Q_B eigenvector: h_1 has every eigenbasis coordinate nonzero, and no eigenvector is perpendicular to h_1, whereas h_2 is. Set L_i=span(h_i,Q_B h_i), a 2-plane. The two planes are perpendicular because h_2 is orthogonal to h_1,Q_B h_1,Q_B² h_1. Every m_j has nonzero projection onto both planes. Also no m_j lies in K=span(h_1,h_2), since each vector in that span makes the expression in condition 3 vanish.

**Build the covariance.** In each L_i write Q_B h_i=a_i h_i+b_i w_i, where w_i is a unit vector perpendicular to h_i in L_i and b_i>0. Put a covariance operator on L_i with matrix
```
Q_i = [[α−a_i, −b_i], [−b_i, β_i]]
```
in the basis (h_i,w_i), with β_i>0. Extend Q_i by zero outside L_i, and set Q_C=Q_1+Q_2. Choose α large so both Q_i are positive definite and α>||Q_B||+max β_i. Then Q h_i=α h_i, while the compression to K^perp is bounded above by ||Q_B||+max β_i, so K is exactly the top eigenspace. If T=d−2, choose β_1,β_2 so that β_1+w_1^TQ_Bw_1 and β_2+w_2^TQ_Bw_2 differ. This makes Q|K^perp nonscalar and is one avoided equality independent of α.

Choose two row vectors spanning each L_i with covariance Q_i. Such rows are the square root of Q_i with a generic orthogonal change of its two row indices. Because Q_i is nonscalar (b_i≠0), the rows can be chosen nonorthogonal. Also choose them not parallel to h_i and to have nonzero products with every old m_j, using that those projections are nonzero. They give the two sides of the four-cycle (four cross-plane products zero, other two products nonzero) and are pairwise nonparallel with all other rows: no old m_j lies in either L_i. No newly chosen cycle row belongs to K, because L_i∩K=span(h_i). Thus the combined old frame M=[M_C;M_B] is faithful and every old row is outside K. It has full column rank: M_B already spans if d=r_B; in the padded case its sole missing line cannot be orthogonal to all of L_1, since h_1 has nonzero coordinate on that line.

Complete S=α I_d−Q=W0^T W0 with T rows, possible since rank S=d−2≤T. S has kernel exactly K, and W0W0^T is nonscalar: from rank if T>d−2, or by the β choice if T=d−2. Its rank is ≥2. The old rows are outside K, so apply Nguyen's generic-rotation Lemma 4.2 to obtain W faithful across all added isolates with pairwise nonparallel combined rows. The stack U=α^(−1/2)[M_C;M_B;W] is a tight frame whose projector P=UU^T lies in S(\bar H0).

**New SSP argument for a two-dimensional kernel.** Let X be an SSP certificate for P, a symmetric zero-diagonal matrix on E(H0) with XP=PX. Set D=U^T XU symmetric; then XU=UD. X is block diagonal X_C,X_B,0 in the three parts, as the added vertices are isolates of H0. Thus WD=0, so D acts only on K and vanishes on K^perp. Partition M_C as M_1,M_2 for the rows in L_1,L_2. X_C has only offdiagonal plane blocks, so write X_C=[[0,Z],[Z^T,0]]. Comparing the L_i projection of the row equation on its own plane forces the two diagonal entries of D relative to h_1,h_2 to be zero. More explicitly, rows in L_i project onto K on the h_i direction and span L_i, whereas their images under X_C belong to the other plane.

If the remaining offdiagonal entry δ of D in this basis were nonzero, the two equations
`Z M_2=M_1 D` and `Z^T M_1=M_2 D`
would yield Q_1 D=D Q_2 by multiplying on the left by M_1^T and transposing the second analogous product. Apply this equality to h_2. The left side is δ Q_1 h_1, whereas the right side lies in span(h_1). Hence Q_1 h_1 would be parallel to h_1, contrary to its w_1 coefficient −b_1. Therefore D=0. Then X_C M_C=0 forces X_C=0 since its four rows are independent, and X_B M_B=0 forces X_B=0 by stress-freeness. This proves SSP and allows all deleted vertices to be restored by Nguyen's pendant extension. The projector rank is between 0 and the graph order, so q=2.

## Case III: triangle core, small exception, and completion

If F=K3, then k=0 and T=2. If the cyclic component of original H has any attached trees, retain one neighbor of the triangle in addition to its three vertices. The resulting seed cyclic component is the paw graph (triangle with one pendant edge), noncomplete, and has a faithful nonparallel stress-free rank-3 frame by the unicyclic lemma. The two retained tree roots give the r−1 universal-anchor completion; restore all other leaves by SSP extension.

Otherwise the cyclic component itself is K3. If at least one of the two original tree components is nontrivial, retain one edge in it and one root in the other, so the seed is H0=K3 ⊔ K2 ⊔ K1. For an explicit 6-vertex SSP construction let
```
B = [[1,0,1], [0,2,1], [1,1,4]] = R diag(λ_i) R^T.
```
B is positive definite (leading minors 1,2,5). No nonzero eigenvector has a zero coordinate: zero first or second forces zero third and then the other coordinate; zero third would force the incompatible eigenvalues 1 and 2 from nonzero first and second. Its spectrum is therefore simple (any repeated eigenvalue would have an eigenvector with zero first coordinate), and R is entrywise nonzero. Take α>max λ_i, M=diag(sqrt(α−λ_i)), and W=R diag(sqrt λ_i). Their stack is tight after dividing by sqrt α, gives the exact complement pattern, and has pairwise nonparallel rows because the dense rows of W each have three nonzero coordinates and W is invertible. For an SSP certificate, X_M M=M D, X_W W=W D with D symmetric. Since X_M is symmetric, M^2 D is symmetric, so D commutes with M²; its diagonal entries are distinct, hence D is diagonal. The vanishing diagonal of X_M forces D=0, whence X_M=X_W=0. Restore all remaining tree vertices by the pendant extension.

If both tree components are trivial, H=K3 ⊔ 2K1 and G=K2 ∨ 3K1 at n=5. Two eigenvalues would give a faithful projector P after affine rescaling. Both P and I−P are faithful Gram matrices; each needs three mutually orthogonal nonzero rows on the independent triple, so both ranks ≥3, impossible in order 5. Exact q=3 is witnessed by
```
[-5, 5,5,3,4]
[ 5,-5,5,3,4]
[ 5, 5,0,0,0]
[ 3, 3,0,0,0]
[ 4, 4,0,0,0]
```
whose distinct eigenvalues are −10,0,10. The difference of the first two coordinates has eigenvalue −10; the 2-dimensional orthogonal complement to (5,3,4) among the last three coordinates lies in the kernel; the remaining 2×2 block has offdiagonal value sqrt(2(25+9+16))=10 and zero diagonals. This small counterexample is already covered by [Fallat–Mojallal's complete split graph results](https://www.sciencedirect.com/science/article/pii/S0024379522000441), so the new result is explicitly the repaired classification, not revival of the small value.

Prior screen: [Nguyen's November 2026 version](https://arxiv.org/abs/2611.09111v1) resolves ≤n−3 but gives only pendant/star sharpness at n−2, not a full boundary. Targeted searches using DOI, exact Conjecture 5.5, authors and sparse-complement triangle/4-cycle phrases, and Diderot/MathDB/CrabResearch surfaces did not find a prior proof of the general repaired characterization.

An independent numerical sanity replay on the first genuinely mixed critical case H=C4⊔K3⊔2K1 (n=9, e(H)=7) used ten generic h_1 choices at Q_B=diag(0,1,4,9). In all ten it verified two exactly prescribed dominant eigen-directions up to numeric tolerance, the rank-4 projector pattern, and full rank of the seven-column SSP commutator matrix. This is an engineering check only; the plane and commutator proof above is exact and independent of the numeric run.
