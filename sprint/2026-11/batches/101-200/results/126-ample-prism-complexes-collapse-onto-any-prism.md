# Ample prism complexes collapse onto any prism

**Primary source:** [Original problem](https://arxiv.org/html/2607.04014v1).

**Verified scope:** Chepoi–Maat Conjecture 15 for arbitrary alphabets and nonempty ample prism complexes; all-dimensional cellular collapse.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Archive status:** alias of result 030; supporting proof or refinements below. This row is not an additional result.

---

# Ample prism complexes collapse onto any constituent prism

Full affirmative answer to [Chepoi–Maat, arXiv:2607.04014v1, Conjecture 15](https://arxiv.org/html/2607.04014v1#S9) for every nonempty ample set, in the original prism cell structure. In fact it collapses onto the full face complex of any chosen prism. Its barycentric subdivision also simplicially collapses onto the subdivision of that chosen prism. No question is counted twice for these strengthenings.

## Exact source scope

The [latest arXiv listing](https://arxiv.org/abs/2607.04014) shows the version posted 4 July 2026. Definitions 9–12 in §3: partition each Cartesian factor, obtaining a minor-subproduct. It is shattered when every block-product fiber meets S, and strongly shattered when globally choosing one representative per block in each factor gives a full Cartesian subproduct in S. Ample means every shattered minor-subproduct is strongly shattered. Theorem 8(5) extends this property to minor-subproducts of any subproduct, and in particular implies closure under restriction to any box. For a finite nonempty S, the prism complex has one cell per nonempty box included in S, with coordinatewise inclusion as face order; its cell is the Cartesian product of the corresponding simplices. Source §9.2 defines collapsibility by free faces of this original cell complex. The proof below uses the stronger ordinary elementary step of removing a codimension-one face with just one strict coface along with that coface. As in source Theorem 14's assertion of contractibility, nonempty S is understood: the empty ample set is vacuously ample but has no vertex, so cannot collapse onto a point under the stated definition.

## Projection structure

Let U=U₁×…×Uₘ, put A=Uₘ and let P be the projection of S onto the first m−1 factors. Then P is ample: any shattered minor in the projected factors can be lifted to a shattered minor in U by using a single block A in the last factor. A strong copy in S projects to a strong copy of the original minor in P. This also follows from source Lemma 20, after identifying a singleton last factor.

For each box B=B₁×…×Bₘ₋₁⊆P let F_B={a∈A : B×{a}⊆S}. It is nonempty. Restrict S to B×A, using source Theorem 8(5) (or Theorem 8 with (3) for restricted ampleness). That restricted set shatters the minor with singleton blocks in each B_i and the single block A in the last factor, because every vertex of B is in P. A strong copy is precisely a constant-coordinate lift B×{a}. Also B⊆C implies F_C⊆F_B. Every actual prism cell of S over a projected cell B is uniquely a pair (B,T) with ∅≠T⊆F_B, and the face relations are exactly (B,T)≤(C,V) iff B≤C and T⊆V. No lifts are phantom or triangulated.

## Generic elementary collapse lifting

Let K be the prism complex of P and let (σ,τ) be an elementary collapse, so τ is the only strict coface of σ in the current base K and dim τ=dim σ+1. In the total complex, assume that the current cells are all lifts over the currently retained base cells. Choose a∈F_τ; this is possible and F_τ⊆F_σ. Lift the base step as follows.

1. For every Z⊆F_σ with Z not contained in F_τ and a∉Z, in decreasing cardinality order, remove the pair (σ,Z), (σ,Z∪{a}). Such Z is nonempty. Each pair has dimension difference one. A coface of its lower cell can project only to σ or τ by base freeness. It cannot project to τ because Z contains an unavailable value. Any strict larger Z' in the σ fiber other than Z∪{a} has Z'∖{a} strictly larger than Z, and still contains an unavailable value; it has already been removed. Thus the specified upper cell is the unique strict coface. This deletes exactly the part of the σ-fiber outside F_τ without touching any other projected cell.
2. For every nonempty T⊆F_τ in decreasing cardinality order, remove (σ,T), (τ,T). They differ by one dimension. The only possible base projections of cofaces are again σ or τ; larger fiber sets in those projections have already been removed, so the pair is free.

These operations remove all and only lifts over σ or τ. Therefore the invariant for the next base step holds exactly. A complete base collapse to a point lifts to a collapse to that point's simplex fiber, which itself collapses to any of its vertices by the usual toggle matching. This already proves the conjecture by induction on the number of factors; with zero factors the sole possible nonempty complex is a point.

## Collapse onto a specified prism

Strengthen the induction to retaining any chosen prism (B,T) of S. The base inductive collapse retains exactly the full face complex of B, and the generic lifting retains exactly all their fibers, without altering them. Choose a∈T⊆F_B. For every base face σ≤B in decreasing dimension order, and for every Z⊆F_σ with Z not contained in T and a∉Z in decreasing cardinality order, remove (σ,Z), (σ,Z∪{a}). The upper cell is valid because a∈F_B⊆F_σ. Any coface with a strictly higher base projection has an outside-T value and was already removed at that earlier base face. An alternate coface over the same base face was already removed at its larger a-deleted fiber set. Thus each pair is free. The survivors are exactly all faces of (B,T). This proves the stronger statement for the original cells.

## Optional simplicial bridge: barycentric subdivisions preserve these prism collapses

For a simplicial vertex p with collapsible link, its entire star can be collapsed relative to the deletion of p: copy every pair of a collapse of the link into its cone with p, then remove p paired with the edge to the remaining link vertex. This uses genuine elementary simplicial collapses.

Prove that an elementary prism pair (σ,τ) lifts to simplicial collapses of the barycentric subdivisions by induction on d=dim τ. In the face-poset order complex, the link of the vertex indexed by σ is a cone with apex τ, as τ is the sole strict upper face of σ. Delete that vertex by the preceding lemma. The remaining link of the vertex indexed by τ is now the barycentric subdivision of the regular prism cell complex ∂τ minus the open cell σ. Write τ as a product of simplices. Since σ is a facet, it drops exactly one vertex a from one factor's full vertex set, leaving other factors full. In ∂τ minus σ, pair every face whose subset in that factor omits a with the one obtained by adjoining a, in decreasing order of the dimensions of the lower faces. Neither member is a removed cell: the only lower face whose addition could create τ is σ itself. Every alternate strict coface either omits a and was earlier, or becomes such an earlier face after deleting a. Thus these are free elementary prism pairs. Survivors form the product of the singleton {a} and the other simplex factors, which similarly collapses to a vertex. All cells of this smaller collapse have dimension <d. By induction its barycentric subdivision is simplicially collapsible (base d=1 has link one vertex, and d=0 no pair), so the vertex indexed by τ can also be deleted. The result is exactly the barycentric subdivision of the prism complex with the two cells removed. Iteration gives the claimed bridge.

## Priority and scope audit

- [Chalopin–Chepoi–Moran–Warmuth, arXiv:1812.02099v2, Proposition 4.12](https://arxiv.org/html/1812.02099#S4.SS4) proves binary collapsibility by projecting one binary coordinate, lifting a free pair in a one-/two-/three-pair case distinction. That is the acknowledged precursor. In the arbitrary-factor result above, the simplex of common lift values replaces the binary segment, and the fiber simplex relative collapse resolves arbitrarily many labels without a case split.
- The conjecture's source proves contractibility by ample amalgams (Theorem 14), not collapsibility; Theorem 8's restriction result supplies the nonempty lifts used here. We do not infer collapsibility from contractibility or from a finite Euler count. Weak ampleness lacks the needed restriction step in general.
- Exact searches for title/arXiv ID/Conjecture 15, the problem wording, and public trackers found the source and binary precursor but no exact published nonbinary resolution. Do not claim exhaustive novelty independent of this bounded search.
