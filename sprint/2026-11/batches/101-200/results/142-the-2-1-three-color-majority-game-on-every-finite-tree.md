# The 2:1 three-color majority game on every finite tree

**Primary source:** [Original problem](https://arxiv.org/html/2609.37796v1#S9).

**Verified scope:** Q4 affirmative with two Alice moves per Bob move, including padding/Bob-first; not a result on the unbiased game or optimal bias.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Two Alice moves suffice for majority coloring every finite tree with three colors
**Full affirmative answer to Question 4** of Chawda, Nanoti, Sankarnarayanan, and Srinivasan, [Structural and computational aspects of majority coloring games, §9](https://arxiv.org/html/2609.37796v1#S9): one can take **m=2**. No claim that m=2 is optimal or that the ordinary unbiased game on all trees is solved. This is distinct from Question 3 about caterpillars under unbiased play.

## Scope and exact statement
Given a finite tree T and three colors, Alice and Bob color individual previously uncolored vertices. A partial coloring is legal when every already colored vertex y has at most m_y=floor(deg_T(y)/2) neighbors of its own color, where degree is always the full fixed degree. Alice gets two consecutive moves per Bob move; stop immediately when the tree is complete, including a shorter final round. The proof accommodates Alice starting with one or two moves, and even Bob starting. At no intermediate point will there be an uncolored vertex with no legal color.

A colored y is **saturated** when exactly m_y of its neighbors have its color. Choosing a color absent from a vertex's colored neighbors is always legal. Choosing the color of exactly one of its colored neighbors is legal if that neighbor is not saturated and the new vertex has threshold at least one.

## Invariants and tree geometry
Root T at an arbitrary vertex. For a connected component U of the subgraph induced by the uncolored vertices, let ∂U be the set of colored vertices with a neighbor in U. A member of ∂U has exactly one neighbor in U, since otherwise we have a cycle. Thus when any v in U is colored, each surviving piece of U inherits a disjoint subset of the old boundary vertices, and also gets v as one new boundary vertex. Any old boundary vertex adjacent to v disappears from the boundaries of all surviving pieces. Other uncolored components are unchanged.

Before every Bob move Alice maintains:
* **B:** Each uncolored component U has |∂U|≤2.
* **S:** No saturated colored vertex has an uncolored parent.

The initial coloring of the root, or the empty coloring if Bob starts, satisfies both. (One additional opening move, if required, is supplied by the padding rule below.)

### What a single Bob move changes
Suppose Bob colors z. B can fail in at most one new component W, and only as |∂W|=3; that requires retaining both old boundary vertices of z's original component, with z as third. The only spine-free orientation issue in S is a saturated child with an uncolored parent: any colored child of z now has z colored, so cannot become a defect. Thus the only possible new S defects are z itself (if its parent is uncolored), or its already colored parent (if that parent's parent is uncolored and the move saturates it). These cases are mutually exclusive, so there is at most one saturated colored vertex with uncolored parent.

Every uncolored vertex is still legally colorable at this time, more generally anytime all boundary sizes are ≤3 and there is at most one S defect. It has at most three colored neighbors. If a color is absent around it, use one. Otherwise it has exactly three colored neighbors, one of each color, and at least two are its children. At least one of those children is unsaturated, because there is at most one S defect globally while the common parent is uncolored. Use the color of an unsaturated child. This is one match at the new vertex, whose degree is at least three, and gives one permissible new match to that child.

### Two repair moves
**Boundary repair.** For a component W with three colored boundary vertices use their tree median w, the common point of their three pairwise paths. It is inside W and has degree at least three: each distinct old boundary vertex attaches to W only once, so all three are leaves of their joining subtree. Coloring w splits W so each surviving piece inherits at most one old boundary vertex; adding w still leaves boundary size ≤2. Use a color absent from its neighborhood when possible. This doesn't newly saturate anything. Otherwise use the unsaturated-child color rule above. The only old vertex whose match count increases is the chosen child, whose parent w is now colored. If w has an uncolored parent, then it has three colored children plus that parent, so degree at least four and one match does not saturate it. If w has a colored parent or no parent, saturation at w is not an S defect either. The boundary repair never creates an S defect.

**Saturation repair.** If a saturated vertex y with uncolored parent x is the only defect and B holds, color x by an absent color. There are at most two colored neighbors by B. If x has a parent, it also has child y, so deg(x)≥2 and zero matches means it does not become saturated. If x is the root there is no defect to create. No old count increases. This restores S and can create at most one boundary-size-three component by the same tree splitting argument. If needed, repair that with the boundary repair next.

It remains to show that when Bob creates both defects, two moves, not three, suffice. If the saturated bad vertex is z's already colored parent y, then y was an old boundary vertex of z's original component. The edge yz is its sole attachment into that component. No surviving piece after coloring z retains y, so none can have a boundary of size three. Thus the simultaneous case requires that the bad saturated vertex is z itself and its parent x is uncolored. Since the size-three piece W retains both old boundary vertices, neither of them was adjacent to z; hence z had zero colored neighbors when it was colored. Being saturated, z has degree at most one, and since it has parent x it is a leaf, with sole neighbor x. Therefore W is the unique remainder of z's former component and contains x.

In this simultaneous case first apply the boundary repair at its median w. If w=x, both defects are gone. Otherwise x lies in the part incident to z, whose boundary is exactly {z,w}: the two other old boundary vertices lie in the other branches of the median, and the path from z to w runs through x. Use the saturation repair at x. Since x lies on the path between the two boundary vertices of its current component, no surviving subcomponent can inherit both, so this repair preserves B. Both conditions are now restored in exactly two moves.

### Padding and completion
When both invariants already hold and Alice still owes a move, pick any nonempty uncolored component. If it has at most one colored boundary vertex, color its vertex closest to the global root with an absent color. Its parent is colored or absent, so no S defect is created, and the component split has boundary size at most two. If it has two boundary vertices, choose any uncolored vertex on the path between them, which has degree at least two, and use an absent color. Each surviving piece inherits at most one boundary vertex; no S defect appears. An absent color exists in either case since the whole component has at most two boundary vertices.

Thus Alice always has two consecutive prescribed legal moves when enough vertices remain, with the invariants restored before Bob plays again. Any intermediate state after a repair also has boundaries ≤3 and at most one S defect, so no uncolored vertex is blocked there. The finite game ends with all vertices colored.

## Priority and comparison
[ArXiv submission history](https://arxiv.org/abs/2609.37796) shows only v1, 29 September 2026, and Question 4 is explicit. Indexed searches for the source, both authors' variant papers, “biased,” “two moves,” and the question in public proof trackers found no exact answer. Do not claim exhaustive priority. The related [Chawda–Nanoti–Sankarnarayanan, arXiv:2609.23803v2](https://arxiv.org/html/2609.23803v2) proves an unbiased result for forests of maximum degree four, not the all-tree 2:1 result. Bosek–Grytczuk–Jakóbczak [2019](https://doi.org/10.1016/j.dam.2018.07.020) introduced the ordinary game; the source credits its original all-tree question as the unbiased one. The proof uses boundary medians together with a one-direction saturation invariant; it does not follow just by taking an ordinary proper-color marking strategy.
The neighboring proper-color/marking literature is [Kierstead, Asymmetric graph coloring games, JGT 2005](https://doi.org/10.1002/jgt.20049). The two-boundary invariant (B) itself is standard in forest marking; see [Hofmann's thesis, Lemma A.3.1](https://noah.nrw/ubbihs/download/pdf/5125015). The marking lower bound with a<3b cited in that thesis already rules out obtaining the (2,1) three-color result through generic three-bound marking. For proper coloring, [Andres' literature comparison](https://citeseerx.ist.psu.edu/document?doi=496cb6e78714f9b0acea17c1f78a8d205066c458&repid=rep1&type=pdf) records Kierstead's special (2,1) exception: the proper game chromatic number of the forest class is four at (2,1), whereas it is three for a≥3, b=1. Proper-color play at larger biases does not by itself transfer: an opposing move legal for the majority game may create monochromatic edges and be illegal under the proper game. The new ingredients here are the saturation invariant (S), the safe monochromatic-child reply, and the two-move joint repair analysis.
