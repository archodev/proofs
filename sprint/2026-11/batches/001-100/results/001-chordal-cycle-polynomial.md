# Cycle polynomials of chordal graphs need not be real rooted

**Primary source:** [original statement](https://arxiv.org/html/2602.02046).

**Scope:** Conj. 6.2: fan K1∨P4 gives a quartic with discriminant −2068; all 120 permutations and an exact Laguerre certificate are covered.

2026-11-28 UTC. Status: complete mathematical disproof; global priority not established.

Source: D. Yaqubi and M. Mirzavaziri, “On the Graphical r-Stirling Numbers of the First Kind for Specific Graph Families,” https://arxiv.org/html/2602.02046 (Section 2, Definition 2.1; Conjecture 6.2). The conjecture is that every chordal G has a graphical cycle polynomial C(G,x) with only real zeros. A cycle partition is a graph-supported permutation: fixed points are allowed; a transposition uses one edge; on three or more vertices, each particular oriented Hamiltonian cycle counts. This interpretation is explicit in Section 2, consistent with the complete-graph specialization, and matches Amir Barghi's foundational paper, https://ajc.maths.uq.edu.au/pdf/70/ajc_v70_p253.pdf. The conjecture is about the ordinary polynomial, with no restrictions on designated vertices.

## Proof
Take G = K₁ ∨ P₄, the five-vertex fan called F₄ in the source: a path a-b-c-d and a hub h adjacent to every path vertex. Every cycle of length at least four goes through h, since removing h leaves a path; the edge from h to any nonconsecutive path vertex on that cycle is a chord. Hence G is chordal.

The admissible permutations on these five vertices have counts (2,8,13,7,1) by number of cycles k = 1,2,3,4,5:
* Five cycles: the identity. Four: the transposition supported on any of seven edges.
* Three: seven disjoint pairs of edges (one matching uses only path edges; each of the three path edges is disjoint from two spokes), plus six oriented triangles (one triangle per path edge, two orientations).
* Two: two undirected 4-cycles, corresponding to the two length-two subpaths of P₄, each with two orientations; also two choices of triangle paired with its complementary edge, again with two triangle orientations. Only the triangles on ab and cd leave complementary edges.
* One: the Hamilton cycle uses the full path, with either orientation.

Thus C(G,x) = x Q(x), where Q(x) = x⁴ + 7x³ + 13x² + 8x + 2. If a polynomial Q has only real roots rᵢ, then at a real nonroot u the difference (Q′(u))² − Q(u)Q″(u) equals Q(u)² times the sum of 1/(u−rᵢ)², hence is nonnegative. This follows by logarithmic differentiation of the real linear factors. At u = −1/2, Q = 7/16, Q′ = −1/4, and Q″ = 8; the difference is −55/16. Thus Q is not real-rooted. In fact its discriminant is −2068, and there is exactly one nonreal conjugate pair.

## Verification and minimality
An independent direct enumeration looped over all 120 permutations, accepting exactly those sending each vertex to itself or a neighbor, and counted their cycle decompositions. It agreed with the counts above. The parent also independently reran enumeration and the exact discriminant. An exhaustive secondary check tested every labeled graph on up to five vertices, recognized chordality by successive clique-neighborhood elimination, and counted real roots with multiplicity exactly using rational polynomial isolation. Labeled chordal counts by order 1 through 5: 1,2,8,61,822; nonreal-root counts: 0,0,0,0,60. There are 60 distinct labelings of this fan (its automorphism group has order two), so it is the unique minimum-order counterexample up to isomorphism. The elementary disproof above is independent of this auxiliary search.

## Literature status
Barghi, Australasian Journal of Combinatorics 70(2) (2018), 253–268, already studies these graphical Stirling counts, including fans. Earlier enumeration of this type must not be claimed as novel. Targeted web searches using arXiv:2602.02046, the authors, real-rootedness, chordal graphs, fans, counterexamples, and Conjecture 6.2 found no earlier explicit disproof of this conjecture. This is a limited search, not proof of priority.
