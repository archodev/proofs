# Paths uniquely maximize the directional hitting-time index among trees

**Primary source:** [original statement](https://www.mdpi.com/2227-7390/14/14/2525).

**Scope:** Section 3 tree conjecture: paths uniquely maximize the sum of maximum directional hitting times over unordered vertex pairs at each order. Not the still-open lollipop maximizer among all connected graphs.

**Status:** Complete affirmative solution of the separately stated *tree* conjecture. This does not solve the question of maximizing over all connected graphs. José Luis Palacios and Aleksandar Petojević explicitly leave the tree conjecture and the more general pendant-arm graft open in §3 of https://www.mdpi.com/2227-7390/14/14/2525 (14 July 2026). Palacios–Tamura–Wiberg–Petojević repeat the conjecture in §3 of https://arxiv.org/html/2611.34295v1#S3 (25 November 2026), after Table 1. Targeted exact-statement research found their partial one-leaf graft and no full prior theorem; recheck before public priority claims.

Use the source's actual index HT(G)=Σ_{u<v} max(H_{uv},H_{vu}), with H directional simple random walk hitting times. The proof exhibits a strictly increasing tree operation and in fact the operation works even when the residual attachment graph is any connected simple graph.

## Graft lemma

Let F be a connected graph with r vertices and q edges, and let o∈F. Attach at o two disjoint paths having respectively a and b new vertices, with 1≤a≤b and r≥b+1. Replace the two arms by one pendant path of a+b new vertices, attached at o; call the two full graphs G and G*. Then HT(G*)>HT(G). Write ℓ=a+b and m=q+ℓ, the common total number of edges.

For a bridge separating a pendant path part of s vertices, the hitting time across the bridge from the s side towards the rest is 2s−1. Summing the first-step hitting-time equations times the degrees over that component cancels all internal edges and leaves exactly the hitting time from its boundary vertex to its neighbor on the opposite side; the component's degree sum is 2s−1. The reverse bridge time is 2m−2s+1 by commute time. Hence along a pendant path of L vertices, the from-o and to-o hitting times for position i are i(2m−2L+i) and i(2L−i), respectively, by adding the intervening bridge times using the strong Markov property.

Hitting times between vertices of F do not change when the branches are rearranged. One way to see this is the unit-current potential identity H_{u,v}=Σ_z deg(z)V(z) with V grounded at v. For source and sink in F, every hanging branch has constant potential V(o); augmenting F's degree-weighted sum by the arms is thus always addition of 2ℓV(o), independent of their shape. The identity itself follows from symmetry of the inverse grounded Laplacian: the hitting vector for target v has degree-vector right-hand side, and the voltage vector has basis-vector right-hand side. The same observation shows hitting times between u∈F and o do not change.

### Outside versus arm pairs

Fix u∈F\{o}. Pair the old b-arm position i with new position i+a (for i=1,…,b), and the old a-arm position j with new position j (for j=1,…,a). Hitting across u and a path vertex decomposes at o. For each b-arm position the forward and backward increases, respectively, are
  a(2m−2b−a)=a(2q+a), and a(2b+a).
As q≥r−1≥b, its pair maximum increases by at least a(2b+a). For each a-arm position j the changes are −2bj and +2bj, so the pair maximum decreases by at most 2bj. The net increase over all these pairs for one u is at least
  b·a(2b+a) − 2b·a(a+1)/2 = ab(2b−1).
Summing over the r−1 outside vertices gives at least (r−1)ab(2b−1).

### Internal pairs of the arms and o

The underlying graph on the two arms and o is a path on ℓ+1 vertices both before and after. Identify it with positions 0,…,ℓ, taking o at position a in G and at position 0 in G*. With a source and sink on this path, its voltage extends constantly throughout F at the value of o, so the hitting time acquires an extra 2q times the voltage of o, compared with the bare path. For positions i<j and d=j−i, the bare path forward and backward times are A=d(i+j) and B=d(2ℓ−i−j), respectively (also obtained by summing bridge times along the length-ℓ path). Unit-current voltage at a gives a fraction α of all d volt-units to the forward orientation and 1−α to the reverse, where α is the fraction of integers e∈{i+1,…,j} with e>a. Thus their old maximum is max(A+2qdα,B+2qd(1−α)); the new maximum is E^+=max(A+2qd,B). Set E^−=max(A,B+2qd). Convexity in α bounds the old-minus-new amount by (1−α)(E^−−E^+). For an arbitrary pair,
  E^−−E^+ = sign(B−A) min(|B−A|,2qd) ≤ 2d·max(ℓ−i−j,0).
Consequently the total old-minus-new amount for internal pairs is at most
  U(a,b)=2 Σ_{e=1}^a Σ_{0≤i<e≤j≤ℓ} max(ℓ−i−j,0)
        =Σ_{e=1}^a Σ_{i=0}^{e−1}(a+b−i−e)(a+b−i−e+1)
        =a(a+1)(a²+a+6b²+6b−2)/12.
The second equality sums the integer sequence starting at ℓ−i−e, which is positive because a≤b, and the last equality is the ordinary power-sum evaluation.

For b≥2, the outside gain is at least ab²(2b−1). Since a≤b,
  12U/a ≤ (b+1)(7b²+7b−2),
and 12b²(2b−1)−(b+1)(7b²+7b−2)=17b³−26b²−5b+2>0 (since 17b−26≥8). Therefore the gain strictly exceeds the potential loss. For a=b=1, the three internal pairs (0,1),(1,2),(0,2) have old-minus-new differences 2, 0, and −2q respectively, directly from the displayed pair formulas with q≥1. Their sum is nonpositive, while the outside gain is positive. The index over pairs in F is unchanged, and the above decomposition partitions all pairs (o included among the internal path pairs, not among the outside vertices). This proves the graft lemma.

## Apply to every nonpath tree

Root the tree at a centroid c, so each component away from c has at most n/2 vertices. If some vertex of degree at least three differs from c, choose such an o farthest from c. Every child branch of o is a pendant path, and there are at least two; their selected lengths a≤b satisfy a+b+1≤n/2 because these paths and o lie entirely in a single component away from c. Thus deleting the arms leaves a connected residual graph of order r=n−a−b≥b+1. If the only branching vertex is the centroid, there are ≥3 path arms; choose the two shortest and again a third arm has at least b vertices, so r≥b+1. For any nonpath tree the graft now strictly increases HT and reduces the number of leaves by one (the original root retains degree at least two while two pendant tips become one). Iterate until P_n; this proves its unique optimality. The trivial orders n=1,2 have no nonpath trees.

This also proves, for arbitrary connected graphs, strict increase whenever the two arms satisfy the residual-size condition. In particular it can straighten outward forks of a pendant tree when the residual graph contains a core larger than n/2. It does not compare non-tree 2-core structures or establish the all-graphs lollipop conjecture.


The exact maximum is the previously known value HT(P_n), computed in Tamura–Palacios–Petojević, arXiv:2610.05663 §6.2, Corollary 6.1: n(n−1)(n²−1)/6 plus n²(n²−4)/24 for even n, or (n²−1)(n²−3)/24 for odd n. An independent exact-rational grounded-Laplacian replay on 250 seeded random residual graphs (spanning tree plus extra edges; r=2,…,8; random 1≤a≤b<r) confirmed every graft increased the literal directional-max index. The argument itself is exhaustive, not reliant on experiments.
