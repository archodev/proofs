# Three-color majority game on generalized caterpillars

**Primary source:** [Original problem](https://arxiv.org/html/2609.37796v1#S9).

**Verified scope:** Chawda et al. Q3 affirmative for unrestricted leg lengths.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [majority-caterpillar-all-leg-lengths-replay.py](../replay/139/majority-caterpillar-all-leg-lengths-replay.py)

---

# Majority coloring game on caterpillars with arbitrary path legs
**Full positive answer** to Question 3, §9, of Chawda, Nanoti, Sankarnarayanan, and Srinivasan, [Structural and computational aspects of majority coloring games](https://arxiv.org/html/2609.37796v1#S9). The [arXiv history](https://arxiv.org/abs/2609.37796) lists only v1, 29 September 2026. Its §6 and Theorems 1.9/6.2 certify legs of length at most two, and §9 explicitly asks about unrestricted length, stating that length three was not straightforward. The heading of Theorem 6.1 says “any caterpillar” but it is in §6.1 and its proof assumes every leg is a pendant leaf; it is not prior for the all-length question. Targeted searches for the exact arXiv identifier, authors, arbitrary lengths, Question 3, and proof trackers found no separate exact answer; no definitive priority claim. This proof uses a directed saturation invariant rather than the source's descent.

## Statement and game
A finite tree C in the paper's generalized caterpillar sense consists of a path (the spine), with pairwise internally disjoint paths (legs) attached at individual spine vertices. Equivalently, some path in C contains every vertex of degree at least three. The leg lengths are arbitrary. Players Alice and Bob alternate coloring one previously uncolored vertex, Alice first, out of three available colors. A partial coloring is legal if every colored vertex v has at most m(v)=floor(deg(v)/2) colored neighbors of its own color, measured using its full fixed graph degree. Alice wins if the graph is fully colored. A colored vertex is called saturated if it has exactly m(v) neighbors of its own color. This is the ordinary, not the strong, majority game.

## Proof
An uncolored vertex of degree at most two always has a legal color, one absent from its colored neighbors: using such a color does not change any already-colored vertex's same-color count and gives zero matches at the new vertex. Hence the assertion is immediate if C has no degree-at-least-three vertices.

Otherwise use as spine the minimal subpath of the given spine containing all degree-at-least-three vertices. The initial spine portions discarded at its ends become extra path legs. Every remaining spine vertex has degree at least two: its ends are branching vertices (also in the one-vertex case), and all its internal vertices have two spine edges. Fix a left-to-right orientation; only vertices with a right spine neighbor are relevant to conditions involving that neighbor.

On her first turn Alice colors any spine vertex. Until the spine is entirely colored she colors only spine vertices. Before each Bob turn she maintains:

1. Every uncolored spine vertex has no colored leg neighbor. Here a leg neighbor means the first vertex on a leg, not a more distant vertex on that leg.
2. No saturated colored spine vertex has an uncolored immediate right spine neighbor.

The first move satisfies both: no legs are colored, and a newly colored spine vertex has zero same-color neighbors but threshold at least one. Now suppose both hold before Bob moves.

* If Bob colors a spine vertex z, (1) still holds. Only z and its two spine neighbors can newly become saturated among spine vertices. The immediate left neighbor of z cannot cause a violation of (2) because its right neighbor z has just been colored. If z itself causes a violation, its immediate right neighbor is uncolored and cannot itself be newly saturated. Thus at most one violation can occur. If there is one, Alice chooses its uncolored right-neighbor vertex.
* If Bob colors the first vertex of a leg rooted at spine vertex u, it can affect a spine vertex's saturation only at u. If u is uncolored, Bob creates exactly one violation of (1) and none of (2), and Alice chooses u. If u is colored, Bob cannot create a violation of (1), but may saturate u and thereby create one violation of (2); in that event Alice chooses u's uncolored immediate right spine neighbor.
* If Bob plays elsewhere on a leg, it changes neither invariant. In all cases with no violation, Alice chooses any remaining uncolored spine vertex. If none remain there is no invariant to repair, and Alice colors any remaining leg vertex legally.

We show that this rule is valid, including that Bob cannot already have blocked any uncolored vertex before Alice responds. All leg vertices are always safe by degree. Immediately after Bob's move, any uncolored spine vertex x has at most two colored neighbors unless Bob has just colored the first vertex of a leg rooted at x. Those with at most two colored neighbors use an absent color. In the exceptional case Bob newly supplies exactly one colored leg neighbor. If x's colored neighbors use at most two distinct colors, Alice again chooses a color absent from them. Otherwise x has exactly three colored neighbors, with three distinct colors: its left and right spine neighbors and its one colored leg neighbor. Say the left spine neighbor is y. Just before Bob's move y was unsaturated by (2), since x, its immediate right neighbor, was uncolored; Bob's leg move at x does not change y's same-color count. Alice therefore can use y's color: it makes just one match at x, which has degree at least three, and adding this match does not exceed the threshold at y. It affects neither the right neighbor's nor the leg neighbor's same-color count. Thus x also was not blocked.

This color rule restores the two invariants. Coloring the chosen x repairs the only possible violation, if any. Alice colors no leg vertices. If she uses an absent color, no old vertex's same-color count increases, and x is unsaturated since m(x)≥1. In the exceptional three-distinct-colors case using y's color, the only already-colored spine vertex whose count can increase is y, whose right neighbor x is now colored. Even if x becomes saturated, its own right neighbor was already colored. Thus no new violation of (2) can occur. This also proves that after Alice moves every still-uncolored spine vertex has a legal color, since (1) leaves at most two colored neighbors.

The invariant can therefore continue until the whole spine is colored, and then all remaining vertices are leg vertices of degree at most two and are always legally colorable. Each move removes one uncolored vertex, so the finite game ends fully colored. This proves μ_g(C)≤3 for every caterpillar of arbitrary leg lengths.

## Scope checks
Bob's later play on a leg of an already colored spine vertex is explicitly handled: a first-leg move can saturate its spine root and require clearing the vertex immediately to the root's right. No assumption is made about whether any colored leg neighbor is itself saturated, so there is no need even to react to a vertex at distance two. The proof also prevents an immediately blocked vertex after Bob's move, rather than relying on Bob merely running the game out of moves. It never uses a same-colored right-neighbor edge on Alice's turn. The finite proof covers a single branching spine vertex, spine endpoints, and degree-zero or one trees (in the initial low-degree case).
The most direct recent citation hit was [Peter Graham, Greedy play can require more colors in the coloring game](https://hexagonmath.org/2611.00872v1), posted 23 November 2026. It cites arXiv:2609.37796 but treats the proper coloring-game vs. greedy-game comparison, not majority caterpillars; its full-text search yielded no caterpillar result.
