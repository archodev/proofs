# The odd-order triangle-free 1-planar extremum

**Primary source:** [original statement](https://arxiv.org/html/2604.21589v2#S8).

**Scope:** Conj. 8.1: the odd-order triangle-free 1-planar extremum is 3n−9 for the source's n≥5; equality at 3n−8 implies bipartite. Do not count neighboring Question 8.2 as settled.

**Result.** Every simple triangle-free 1-planar graph G on n≥5 vertices with m=3n−8 edges is bipartite. By Karpov's exact bipartite 1-planar bound and constructions, the extremal number for odd n≥5 is therefore 3n−9, as asserted in [Zhang–Huang–Dong, arXiv:2604.21589v2, Conjecture 8.1](https://arxiv.org/html/2604.21589v2#S8). The result also proves the even-n assertion in their Problem 8.2; it does not classify odd-n extremizers with 3n−9 edges. The proof is self-contained up through the bipartiteness statement and also reproves the paper's general upper bound 3n−8 for n≥4. It uses [Karpov's bipartite extremal theorem](https://arxiv.org/abs/1307.1013) only to infer parity/sharpness.

## Preliminary facts and induction

We prove the ordinary edge bound and its equality statement simultaneously by induction on n. At n=4, a triangle-free simple graph has at most four edges (five would contain a triangle). For n≥5 assume the upper bound at n−1 and consider any graph with m≥3n−8; graphs with fewer edges need no treatment. Deleting a vertex and applying the induction bound to G−v then gives d_G(v)≥3 for all v.

Use a good 1-plane drawing with x crossings, so each has four distinct real endpoints and every crossed edge is in one crossing pair. Let H be its crossing-only planarization: retain all n original (“real”) vertices, the x crossing (“fake”) vertices, and the four half-edges at each fake vertex, but erase all uncrossed edges. Thus H is a simple plane bipartite graph with parts real and fake; every fake vertex has degree four. Its two opposite half-edge pairs at a fake encode the two underlying crossed edges of G. Edges erased from H are called true edges below. Their endpoints are real vertices incident to a common face of H.

**Face fact.** In a connected simple plane bipartite graph of at least four vertices, a 4-face has a simple cyclic boundary. Indeed a nonsimple 4-walk with distinct facial darts is a length-two path doubled. Each end reverses immediately in the facial walk and has degree one, and the middle uses the two edges consecutively in both cyclic directions and has degree two. This would make the connected graph that three-vertex path. A face of length two similarly forces the whole graph to be K₂. The 4-face argument applies equally to simple triangle-free plane graphs.

**Alternating-vertex fact.** In a crossing-containing component of H, a real vertex v all of whose incident faces are quadrangles has degree at least four. The component has at least four real vertices and one fake vertex, so all quadrangles are cycles by the face fact. This excludes degree one. For d∈{2,3}, list the fake neighbors x_i of v in cyclic order, indices modulo d, and write sector i as the quadrangle v,x_i,y_i,x_{i+1}. The consecutive neighbors y_{i−1},v,y_i around x_i are distinct; y_{i−1},y_i are opposite in its cyclic order of length four and so are joined by a crossed edge of G. If d=2, the two distinct fakes then witness the same underlying edge y₀y₁, impossible in a simple 1-plane drawing. If d=3, the y_i are pairwise distinct and form a triangle, also impossible.

## 1. The crossing count is n−4 or n−3

Keeping a choice of one edge per crossing pair and all uncrossed edges gives a triangle-free plane graph on n vertices with m−x edges. The plane bound gives x≥m−(2n−4)≥n−4. This standard bound applies also to disconnected graphs, since one may add connecting bridges in a plane embedding without creating a triangle.

In each crossing-containing component of H with r real vertices and z fake vertices, its plane bipartite inequality 4z ≤ 2(r+z)−4 gives z≤r−2. Equality would force all faces to be quadrangles and therefore degree at least four at all real vertices. Since every fake has degree four and the bound here is strictly below average degree four, equality is impossible. Thus z≤r−3. All other components of H are isolated real vertices. In particular x≤n−3, and if x=n−3 then H is connected (the single crossing component uses all n real vertices).

## 2. The crossing count n−3 is impossible

Assume x=n−3. Euler in H, with n+x vertices and 4x edges, gives
`Σ_F (length(F)−4)=4(n−x−2)=4,   Σ_v (4−degree_H(v))=4(n−x)=12.`
The first sum, by bipartiteness and simplicity, leaves exactly one octagonal face or two hexagonal faces. In either case every real vertex not incident to an exceptional face has degree at least four by the alternating-vertex fact, and fake vertices contribute zero to the second sum.

If there is one octagonal face, it has at most four distinct real vertices on its boundary; each contributes at most three. Hence all four occur distinctly and have degree one. Each intervening fake is adjacent to two consecutive such real vertices of degree one, so all these fakes are the same. Its degree is four, so H is a single star on four real leaves, contrary to n≥5.

There are therefore exactly two hexagonal faces. First rule out a real leaf u in H. Its sole incident fake x₀ and its sole edge appear in one incident face; that face is not a quadrangle by the face fact, so is a hexagon. Since d_G(u)≥3, at least two true edges must be incident with u, and their other endpoints must be distinct real vertices a,b on this face. These exhaust the other real occurrences on its boundary. In the boundary walk u,x₀,a,y,b,x₀,u, the arcs x₀a and x₀b are the predecessor and successor of x₀u in the cyclic order at x₀ (up to reversing the orientation). Thus those arcs are opposite at the degree-four crossing x₀, so a and b are joined by a crossed edge of G. This creates a triangle with ua and ub. Thus all real degrees in H are ≥2.

Together the hexagons have at most six distinct real boundary vertices, each contributing at most two to the degree-deficit sum 12. It follows that all six real occurrences are distinct, each of degree exactly two, and all remaining real vertices have degree four. The boundary of each hexagon is a simple cycle: repeated fake vertices among its three fake occurrences would include a cyclically consecutive equal pair, requiring the intervening degree-two real vertex to immediately reverse along its entering half-edge, impossible in a facial walk.

Consider either hexagon, written cyclically x₀,u₀,x₁,u₁,x₂,u₂, where the x_i are fake and the u_i real. At degree-two u_i the exterior face along x_i,u_i,x_{i+1} is a different face (the hexagon is a simple cycle). It cannot be the other hexagon, whose real boundary vertices are disjoint. So it is a quadrangle x_i,u_i,x_{i+1},w_i. Every w_i is distinct from all u_j: it is distinct from u_i by the face fact, and the other two u_j have different fake-neighbor pairs. Around x_i the cyclic order is u_{i−1},u_i,w_i,w_{i−1}, up to reversal, as the three indicated faces occupy successive sectors. Its four distinct neighbors imply w_i≠w_{i−1}, so the three w_i are pairwise distinct. The opposite pairs at x_i and x_{i+1} show that u_i is joined by crossed edges to w_{i−1} and w_{i+1}. In particular every pair of distinct u_i has a common real neighbor w_j. Adding a true edge between any such pair would create a triangle. All possible true edges lying in this hexagonal face are thus forbidden, and the same holds for the other hexagon.

All true edges of the original drawing therefore lie in skeleton quadrangles. Each such face has just two real corners, so contains at most one true edge (simplicity), and an inserted edge divides its quadrangle into two triangular faces, each incident with one fake. At every crossing there are at most two such triangular faces (the two cannot be adjacent, since adding true edges in adjacent sectors, together with the crossed edge joining their non-shared endpoints, forms a triangle). Consequently the number of true edges is at most x. But it is m−2x≥n−2>x=n−3, a contradiction.

## 3. The n−4 case and parity

Now x=n−4; the plane bound m−x≤2n−4 gives m≤3n−8, completing the induction for the general upper bound. Since we are treating m≥3n−8, equality holds. Every choice selecting just one member of each crossing pair and retaining every true edge gives a plane triangle-free graph P with m−x=2n−4 edges. It is connected (otherwise joining components by bridges would contradict the plane bound) and has all faces of length four by Euler. The face fact shows P has no bridges: a bridge is traversed twice within one facial boundary. All faces even implies P bipartite, by summing their boundary lengths modulo two inside any simple cycle.

Fix one selection P and its bipartition. For an unselected edge e, let f be the selected edge from its crossing pair. Replacing f by e gives another such quadrangulation P′. The graph P−f is connected because P has no bridges. It lies in both P and P′; its bipartition is unique up to exchanging colors. Hence e has opposite colors in the bipartition of P. This holds for each unselected edge, so G itself is bipartite.

By Karpov Theorem 1 a simple bipartite 1-planar graph on odd n≥5 has at most 3n−9 edges, and bipartite graphs attain that value. Together with the proved general upper bound, this proves the conjecture for every odd n≥5.

## Relation to prior work

The source v2 explicitly leaves Conjecture 8.1 and the bipartiteness of extremizers as open. Targeted searches for arXiv ID + Conjecture 8.1, odd-order triangle-free 1-planar bounds, bipartiteness of size-extremal triangle-free 1-planar graphs, and public problem catalog records located the original paper and Karpov's bipartite-only results, not an exact later settlement. The spectral-extremal literature is conceptually different and does not imply this edge-extremal claim. This is a bounded preliminary check, not a global novelty assertion.
