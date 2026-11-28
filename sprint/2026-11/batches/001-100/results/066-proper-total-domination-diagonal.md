# When all four proper total domination parameters agree

**Primary source:** [original statement](https://shahindp.com/Contrib_Math/v10/CM24_v10_pp40-47.pdf).

**Scope:** Problem 3.1, with the promised existence of a proper total dominating set: equality of all four parameters exactly when Δ=2 or Δ=3 with a triangle. Not the broader thesis four-tuple characterization.

**Full exact promised classification.** [Osborn and Zhang, *The proper total chromatic number of a graph*, Contributions to Mathematics 10 (2024), p. 47](https://shahindp.com/Contrib_Math/v10/CM24_v10_pp40-47.pdf) asks in Problem 3.1 which connected graphs already admitting a proper total dominating set have ω=χ=χ_pt=Δ. These are exactly the promised graphs with Δ=2, and the promised graphs with Δ=3 containing a triangle. The separate Corollary 3.1 claiming every common value k≥2 is false: exactly 2,3 occur. Count the paired conclusion once. This is not a full answer to Osborn 2026 thesis Q258 for all tuples.

For any proper total dominating set S, a vertex of an a-clique has score |S∩K_a|−1_{v∈S}+|S∩(N(v)∖K_a)|. The last term lies from 0 to Δ−a+1. Thus all a clique scores lie in an integer interval with Δ−a+3 entries. They must all be distinct, so Δ≥2a−3. In the proposed common-value case Δ=a forces a≤3. The promise excludes Δ≤1: an isolate cannot be totally dominated, and a connected single edge would require both vertices to be in S with the same score 1. Among promised connected graphs with Δ=2 the usual bounds 2≤ω≤χ≤χ_pt≤Δ force equality. With Δ=3 they force equality exactly if ω=3, namely if there is a triangle.

Witness at k=2: a three-vertex path with all three vertices selected, scores 1,2,1. Witness at k=3: a triangle a,b,c; one leaf d at b; and a neighbor u at c with two private leaves v,w at u. Select a,b,d,u,v,w. The scores at a,b,c,d,u,v,w respectively are 1,2,3,1,2,1,1. Every edge has different positive scores, maximum degree 3, and the triangle forces all three coloring parameters to 3.

Focused searches found no earlier exact correction/classification. Nearby 2025 Proper Total Domination in Trees and 2026 Chartrand–Salehi–Zhang DML 17 pp.37–44 address different domination-number parameters, not this exact quadruple. This is a limited check, not a priority claim.
