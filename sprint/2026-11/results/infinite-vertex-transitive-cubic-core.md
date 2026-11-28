# An infinite vertex-transitive core of degree three

**Complete affirmative answer, with sharp degree**, to [MO516580, Infinite vertex-transitive core graphs of finite degree](https://mathoverflow.net/questions/516580/infinite-vertex-transitive-core-graphs-of-finite-degree), specifically the finite-degree clause. The same finite-degree question was explicitly raised by bof in a [comment beneath the answer to MO516191](https://mathoverflow.net/questions/516191/infinite-almost-rigid-vertex-transitive-graph/516272). The latter post's infinite-degree existence already has the Beckman–Quarles answer and is not claimed as part of this result.

## Theorem and standard construction

For any odd \(p\ge7\), the one-skeleton \(G_p\) of the regular hyperbolic tessellation \(\{p,3\}\) is a connected, infinite, vertex-transitive simple cubic graph whose **every graph endomorphism is an automorphism**. In particular use the regular heptagonal tessellation.

Classical existence and the required symmetry can be seen from the hyperbolic reflection triangle with angles \(\pi/p,\pi/3,\pi/2\). They sum to less than \(\pi\). The reflection triangle tessellation is the barycentric subdivision of the regular \(\{p,3\}\) tessellation: its angles lie at the face center, original vertex, and edge midpoint, respectively. Gluing the \(2p\) triangles around each face center produces one regular polygon, with three such polygons at each graph vertex. Reflections act transitively on the flag triangles, hence on graph vertices. At a graph vertex the two incident triangle wall reflections generate the dihedral action of order six on its three incident edges. Thus the stabilizer of any graph vertex induces the full symmetric group on its three neighbors. See [H.S.M. Coxeter, *The Trigonometry of Hyperbolic Tessellations*](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/trigonometry-of-hyperbolic-tessellations/D0219653B540B3A893C4E3D2FDA5CD84), or [Clara Löh, *Geometric Group Theory*, Figure 7.16 and accompanying text](https://www.math.uni.wroc.pl/~swiatkow/_dydaktyka/ggt/ggt_book_draft_clara_loh.pdf) for the heptagonal case.

## Short odd cycles are rigidly local

Every simple cycle of the graph bounds a compact disk made of finitely many tiles. This follows from the Jordan curve theorem and local finiteness of this hyperbolic tessellation; the cycle is a compact polygon, its bounded side is compact, and no tile interior crosses the boundary edges. Let \(\ell\) be the cycle length, \(f\ge1\) the number of tiles enclosed, \(v\) the number of strictly interior graph vertices, \(e\) the number of edges in the disk excluding the boundary edges, and \(t\ge0\) the number of interior incidences of a third edge at boundary vertices. A chord of the boundary contributes two incidences to \(t\). Euler's formula for the disk, counting endpoints of nonboundary edges, and counting sides of the enclosed tiles give
\[
v-e+f=1,\qquad 2e=3v+t,\qquad pf=2e+\ell.
\]
Eliminating \(v\) and \(e\) yields
\[
\ell=(p-6)f+6+2t\ge p.
\]
Equality requires \(f=1,t=0\), i.e. length-\(p\) cycles are precisely facial cycles. This gives ordinary and odd girth \(p\). Each ordered pair of distinct neighbors of a vertex belongs to exactly one such \(p\)-cycle through the vertex: in valence three each pair of incident edges determines a unique intervening face sector. The faces are simple polygons and there is exactly one face in each sector.

Let \(\varphi:G_p\to G_p\) be an endomorphism. A facial \(p\)-cycle maps to a closed walk of odd length \(p\). This walk must have no repeated vertex other than the initial/final one: a repetition splits it into two strictly shorter closed walks, one of which has odd length; repeated splitting of any odd closed walk finds an odd cycle at most that long. This would contradict odd girth \(p\). Thus the image is a facial \(p\)-cycle and \(\varphi\) restricts to an isomorphism of these two cycles. In particular any two distinct neighbors of a vertex must have distinct images because they occur together on a face through that vertex. As the valence is three everywhere, the map on the three-neighbor sets is always bijective.

## Local agreement propagates to a global symmetry

By vertex transitivity and the full three-neighbor action of a vertex stabilizer, choose a tessellation symmetry \(a\) that agrees with \(\varphi\) at one vertex \(x\) and at all three of its neighbors. Suppose agreement holds on the closed star of a vertex \(v\). The images of a facial \(p\)-cycle through \(v\) must coincide as sets under \(a\) and \(\varphi\), because they contain the same image wedge and such a wedge lies on exactly one facial \(p\)-cycle. The cycle isomorphisms agree at \(v\) and its two neighbors on the cycle, hence agree pointwise on that entire cycle (an automorphism of a cycle fixing two adjacent vertices is the identity).

For any neighbor \(u\) of \(v\), the two faces along \(uv\) contain, at \(u\), the two distinct edges other than \(uv\). The just-proved agreement on both faces gives agreement on the entire closed star of \(u\). Connectedness propagates agreement to every vertex, so \(\varphi=a\) is an automorphism. This last step is crucial for infinite graphs: local bijectivity by itself is not being invoked as a global injectivity theorem.

## Sharpness

A disconnected vertex-transitive graph cannot be a core: all components are isomorphic, so one can map every component into a fixed one, nonbijectively. A connected infinite vertex-transitive graph of finite degree below three can only be the double ray (degree two). The map \(n\mapsto |n|\) is a nonautomorphic endomorphism of the double ray. Thus three is the least possible finite degree.

## Priority, exact scope, and adjacent countable-degree case

The original October 2026 question [MO516191](https://mathoverflow.net/questions/516191/infinite-almost-rigid-vertex-transitive-graph/516272) already has bof's accepted uncountable-degree example; its finite-degree follow-up was given in the answer comment and then posted independently by bof as [MO516580](https://mathoverflow.net/questions/516580/infinite-vertex-transitive-core-graphs-of-finite-degree). Neither the first post's failed line/grid examples nor its accepted Beckman–Quarles answer solve finite degree. The successor's currently visible two comments only discuss countably infinite degree and cite [Tyszka's discrete Beckman–Quarles work, arXiv:math/9904047](https://arxiv.org/abs/math/9904047). That earlier direction is not claimed as new here. Exact ID/title and focused infinite-core/heptagonal-tiling searches found no prior published finite-degree proof; the lead that cubic arc-transitive nonbipartite graphs are cores occurs in Godsil–Royle, *Algebraic Graph Theory*, Theorem 6.14.1 in its finite setting. The local argument on odd cycles is the same known finite idea, but the global implication for the infinite graph here is a separate step, given explicitly above. The construction and proof do not assert all infinite cubic arc-transitive graphs are cores.


**Official live audit.** The official Stack Exchange API independently returned zero answers and exactly two comments on MO516580. Both are the countably infinite degree discussion mentioned above; neither supplies a finite-degree example. MO516191 has one accepted answer and nine question comments; its answer's sole comment is the earlier finite-degree question. Treat the two postings of finite-degree existence as one resolved problem.

**Countably infinite degree, direct prior consequence.** Tyszka's actual Theorem 2 refers to the constructible real field \(F\), so the simplest fully justified prior example is the graph on \(F^2\), not necessarily the larger domain of all real algebraic numbers. Adjacency is Euclidean distance one. Translation makes it vertex-transitive. It has countably infinite degree: \(F\) is countable and the circle contains infinitely many rational points by the usual rational parametrization. Any unit-edge-preserving endomorphism preserves *all* pairwise distances by Tyszka's theorem, applying the finite forcing subset for each pair. Its values at \(0,e_1,e_2\) determine a Euclidean isometry \(x\mapsto Ux+b\) with \(U,b\) over \(F\); distances to the three independent reference points show the endomorphism equals this map on \(F^2\). The inverse uses \(U^\mathsf T\) and coefficients in \(F\), so the endomorphism is surjective and is a graph automorphism. This confirms the adjacent countable-degree case via standard earlier machinery, not a new count.

**Optional stronger construction, same bundle.** There are also cubic examples which are Cayley graphs. If \(p\) is an odd multiple of three, \(p\ge9\), take the Coxeter reflection presentation
\[
W=\langle r_1,r_2,r_3\mid r_i^2=(r_1r_2)^p=(r_1r_3)^2=(r_2r_3)^3=1\rangle
\]
from the tessellation, with graph-vertex stabilizer \(H=\langle r_2,r_3\rangle\cong S_3\). Send \(r_1,r_3\) to one transposition and \(r_2\) to another. All defining relations hold in \(S_3\), and the restriction to \(H\) is an isomorphism. Hence the kernel acts simply transitively on graph vertices: for any \(g\in W\) take \(h\in H\) with the same image, so \(gh^{-1}\) is in the kernel and has the same image of the base vertex; a kernel element fixing the base vertex is trivial. The regular kernel action makes the graph a Cayley graph, now of a countable group with a three-element symmetric generating set. The previous core proof applies unchanged.
