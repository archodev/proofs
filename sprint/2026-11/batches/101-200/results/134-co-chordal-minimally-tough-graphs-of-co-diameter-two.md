# Co-chordal minimally tough graphs of co-diameter two

**Primary source:** [Original problem](https://arxiv.org/html/2603.05100v1#S8).

**Verified scope:** Full classification in the source's nontrivial co-diameter-two class, including maximum toughness 1/2 as a corollary.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Minimally tough co-chordal graphs of co-diameter two

Complete proof of the classification conjecture and exact answer to the following maximum-toughness question in §8 of [Gollin–Milanič–Ogrin, arXiv:2603.05100v1](https://arxiv.org/html/2603.05100#S8). The nontrivially minimally tough co-chordal graphs of co-diameter two are exactly S_(ℓ,ℓ,ℓ), three equally sized stars of ℓ≥1 leaves each with joined centers, and their toughness is 1/(ℓ+1). The largest is exactly 1/2. This proof uses the published completely solved split classification (Katona–Varga), not a new claim about that subclass. The new part is showing that every graph in the remaining co-diameter-two case is split.

Exact current priority screen: source §8 explicitly leaves the matter open. Exact searches by identifier, authors and terms co-diameter two and equal stars, plus searches on MathDB, Halmos, TruReTuring, aiXiv and Diderot, found no exact prior. The known later Cao–Chen–Zheng result concerns a different graph class and only t=1. Previous source proofs for co-diameter≥3 and net-free co-chordal do not settle the case below. This new proof imports the shape of the source’s diameter-three matching argument but changes the toughness normalization and treats the remaining case by chordal clique trees.

## Setup and exact test for an edge between two complement-simplicial vertices

Let H=Ḡ be connected chordal with diameter two, and suppose G is nontrivially minimally t-tough. In the source’s definitions, nontrivial excludes complete and edgeless; such a G must be connected, for any disconnected graph with an edge retains toughness zero on deletion of that edge. Write c(G−S) for the number of connected components. The toughness is min |S|/c(G−S) over separating sets; t>0. Because H has diameter two, two G-adjacent vertices have at least one common H-neighbor.

Fix G-adjacent vertices u,w that are simplicial in H. Their H neighborhoods are cliques. Partition the remaining vertices into
C = N_H(u)∩N_H(w),
A = N_H(u)−C,
B = N_H(w)−C,
X = V(G)−({u,w}∪A∪B∪C).
Write c=|C|≥1 and x=|X|, and let m be the maximum matching size of the bipartite graph G[A∪B] across A,B. (Both sides themselves are independent in G.) The set C is independent and anticomplete in G to {u,w}∪A∪B. In the core K=G[A∪B∪{u,w}], the edges outside G[A∪B] are exactly uw, all u–B, and all w–A. Both u,w are G-adjacent to every X vertex.

Deleting uw decreases t if and only if
t > (x+m)/(c+2).                         (1)
Indeed, if S witnesses a decrease, it retains u,w and separates them in (G−uw)−S, since otherwise deleting uw cannot change the component count. It must contain all of X, from the alternate path through each x, and a vertex cover of G[A∪B], from the alternate paths u–B–A–w. So |S|≥x+m by Kőnig's theorem. Once separated, the remaining vertices outside C form exactly the two stars at u,w (possibly singleton); surviving vertices of C are isolated. Thus the component count is at most c+2. Conversely remove exactly X and a minimum vertex cover of G[A∪B]: all of C survive as isolates, and the two stars are separated, giving precisely that ratio. In a minimally tough graph (1) holds for every such pair.

## Lemma: a positive matching forces exactly a four-cycle core

Suppose m≥1. If there is a G-nonedge ab with a∈A,b∈B, we claim there are at most m internally vertex-disjoint a–b paths in K. In fact, given p≥2 such paths, one can extract a matching of size p in G[A∪B]. If at most one path touches u or w internally, select one path avoiding u,w. It has length at least three (a,b are opposite-side nonneighbors), so its first and last edges form a matching of size two. Take additionally one internal edge from every other center-free path. All these edges are disjoint by the paths’ internal vertex disjointness, and there are at least p in total. In the other case two distinct paths meet u,w separately. The path that uses u but avoids w must start with a–b' in G[A∪B], and the one using w but avoiding u must end with a'–b there; their edges are disjoint. Choose additionally one internal edge of every remaining path, giving p matching edges again. Thus either there is only one path, at most m because m≥1, or p≤m. This is the local matching argument adapted from the source's diameter-three proof.

By Menger’s theorem there is an a–b separator of size at most m in K, excluding a,b. Delete it and X in G. The c vertices in C remain isolated and the core has at least two components. Thus t≤(x+m)/(c+2), contradicting (1). Consequently G[A∪B] must be complete bipartite if m≥1.

Now put a₀=max(|A|,|B|), so m=min(|A|,|B|). Removing X alone leaves a connected core and c isolates, giving t≤x/(c+1), and (1) then implies x>m(c+1). Keep the larger of A,B together with C and its corresponding nonneighbor endpoint (u for A, w for B). This is an independent set of size c+a₀+1, achieving
t ≤ (x+m+1)/(c+a₀+1).
If a₀≥2, (x+m)(a₀−1)≥c+2 by x>m(c+1) and m≥1, so this upper bound is at most (x+m)/(c+2), again contradicting (1). Therefore |A|=|B|=1. The resulting K is an induced C4 in G, where u,w are adjacent vertices on that cycle.

## A nonsplit graph would supply such a pair

Suppose G is not split. The split class is self-complementary, and a chordal nonsplit H contains an induced 2K2 by the standard forbidden-subgraph characterization of split graphs. Write its two edges as ab and cd. View H via a clique tree: the maximal cliques are nodes in a tree, and the cliques containing any fixed vertex form a connected subtree. The union of the subtrees of a,b is connected, likewise c,d, and the two unions are disjoint because the two H-edges are anticomplete. A tree edge on the path joining the two unions has endpoint clique intersection S separating the two pairs in H, with neither pair meeting S. (Vertices outside S have all their occurrence cliques on one side of that edge; two vertices in opposite sides cannot share a clique and so cannot be H-adjacent.) Thus there are two components of H−S of order at least two.

In each such component P choose a vertex simplicial in H and belonging to P. Indeed H[P∪S] is chordal and either complete, in which case any P vertex works, or has two nonadjacent simplicial vertices (Dirac), at least one outside clique S. Such a vertex in P has exactly the same neighborhood in H as in that induced graph, hence is globally simplicial. It has an internal H-neighbor in P, since P is a nonsingleton connected component. Select u,w in the two distinct components. They are G-adjacent, and their internal H-neighbors lie in A and B of the previous notation and are G-adjacent (opposite components), so m≥1. The lemma forces A={a},B={b} and the induced four-cycle K.

## The common clique would have to be universal

For this selected pair we have n=x+c+4 and t>(x+1)/(c+2). Its closed H-neighborhood Q_u=C∪{u,a} is a maximal clique because u is simplicial, and likewise Q_w=C∪{w,b}. No vertex z outside Q_u can be H-adjacent to all of C∪{a}. Otherwise it is H-nonadjacent to u, since every H-neighbor of u is already in Q_u; in G the induced Q_u∪{z} is just the edge uz and c+1 isolates. Its complement cut has size x+1 and c+2 components, contradicting t>(x+1)/(c+2).

In a clique tree of H follow the path from Q_u to Q_w. All of its cliques contain C by the connected-subtree property. The separator on the first tree edge cannot contain u, which is present only in Q_u, or a, since the adjacent maximal clique would then provide a vertex outside Q_u adjacent in H to C∪{a}, just ruled out. Therefore that separator is exactly C. It separates H-edge {u,a} from H-edge {w,b}. In particular H−C has at least two distinct nonsingleton components.

Let z be any global H-simplicial vertex in a nonsingleton component of H−C, and choose y to be u or w in a different nonsingleton component. Each has an internal H-neighbor in its own component; these produce a G-edge between the two private sets, so m≥1 for the pair z,y. The previous lemma again forces both private sets to have size exactly one. But y already has its original internal neighbor as a private neighbor against z. Every c′∈C is H-adjacent to y, so z must be H-adjacent to every c′, or else y would have a second private neighbor.

For a singleton component {z} of H−C, let S_z=N_H(z)⊆C. It is simplicial. For the pair z,u, one private side is empty, the common H-neighbor set is S_z, and their common G-neighbor count is n−2−(c+1)=x+1. If S_z is a proper subset of C, condition (1) forces t>(x+1)/(c+1), impossible because t≤x/(c+1) by the original u,w cut. Thus all singleton-component vertices see all of C too. Finally, no vertex of C is simplicial in H: it sees both u and w, which are nonadjacent in H.

It follows that every global H-simplicial vertex is adjacent in H to every member of C. Every leaf of the clique tree has a vertex exclusive to that leaf clique (otherwise it would be contained in its neighboring maximal clique), which is globally simplicial. Consequently each c′∈C occurs in every leaf clique of the clique tree. Its occurrence subtree is connected, so it occurs in every clique, since every node of a finite tree lies on the subtree spanned by all leaves. Hence c′ is universal in H. As C≠∅, G has an isolated vertex, contradiction. This rules out nonsplit G.

## Finish and sharp maximum

The known split classification [Katona–Varga arXiv:1802.00055v5, Theorems 4.4–4.5](https://arxiv.org/html/1802.00055v5#S4) says a minimally tough nontrivial split graph is a star, double star, or exactly S_(ℓ,ℓ,ℓ) for ℓ≥1. A star has disconnected complement; for a double star with leaves on both sides its two centers have disjoint H-neighborhoods, so its co-diameter is at least three. Only the equal triple stars remain.

For independent converse verification: the three centers form a clique and the other vertices are independent, so it is co-chordal. In H the leaves form a clique, each center is adjacent to the leaves of the other two groups, two centers share the third group's leaves, and a center and its own leaf have an H path via any other-group leaf. Thus H has diameter exactly two. Removing k≥1 centers produces at most kℓ isolated leaves and one further component, and any cut retaining all centers cannot disconnect the graph. Accordingly toughness is at least 1/(ℓ+1), attained by removing a single center. Deleting a pendant edge immediately disconnects. Deleting a center edge and removing the third center leaves ℓ+2 components at cost one, strictly lowering toughness. Hence all members are minimally tough. The maximum 1/2 is attained for ℓ=1, the six-vertex net. Complete and edgeless graphs cannot have co-diameter exactly two, so the separate maximum question has the same answer even as written without “nontrivially.”

Optional bounded replay (not used in proof): exact integer cut-set enumeration independently ruled out nonsplit counterexamples up to 10 vertices. Every connected co-chordal graph with co-diameter two has an induced net (source §7.1), so generation fixed six labeled net vertices and appended arbitrary neighborhoods, accepting only chordal H at each induced prefix. Prefix totals at n=6,7,8,9,10: 1; 27; 1,115; 68,042; 5,949,181. Of these, 732,967 labeled prefixes satisfied connected nonsplit G and diameter-two H, and all failed minimality using direct exact toughness. An additional random chordal sample had no examples, not needed.
