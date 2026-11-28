# Twelve-point counterexample to the planar reflexivity ceiling

**Source:** [Original problem](https://doi.org/10.1016/j.comgeo.2008.05.004).

## Scope and exact priority

The quantity ρ(S) is the least number of reflex vertices among straight-edge simple polygons using every point of a finite planar general-position set S, with no Steiner vertices; ρ(n)=max_{|S|=n}ρ(S). https://topp.openproblem.net/p66 asks the exact function and repeats the original floor conjecture. Arkin–Fekete–Hurtado–Mitchell–Noy–Sacristán–Sethia, arXiv:cs/0210003v2 Conj.3.4, https://arxiv.org/pdf/cs/0210003, prints ρ(n)=⌊n/4⌋; its own §3.5/Table 1 already reports ρ(6)=ρ(7)=2 and ρ(9)=ρ(10)=3, disproving that literal floor. A rounding issue in secondary material must not be treated as a new discovery.

Ackerman–Aichholzer–Keszegh, *Improved upper bounds on the reflexivity of point sets*, CGTA 42(3) (2009), 241–249, DOI https://doi.org/10.1016/j.comgeo.2008.05.004, §6 Conj.6.1 proposes the genuine corrected bound ⌊n/4⌋≤ρ(n)≤⌈n/4⌉. Their §4 Table 2 gives only 3≤ρ(12)≤4, while it already proves the distinct forced-edge quantity barρ(12)=4. The nearby prose refers to barρ(12), with the overbar visible in the exact plain-PDF text on PDF p.6 line 225, from both independent author mirrors (https://www.renyi.hu/~keszegh/papers/reflex-cgta.pdf and https://publications.ist.tugraz.at/files/publications/geometry/aak-iubrp-08.pdf). An OCR/semantic web rendering drops that bar in the prose and misleadingly reads the ordinary value; the raw primary rendering and table disambiguate. Thus the ordinary lower bound four supplies a new result on the exact quantity and refutes the corrected ceiling conjecture, not merely a new realization of a forced-edge example.

The prior upper follows equally from AAK's Theorem 2, ρ(n)≤5 floor((n−2)/12)+4 at n=12, so the counterexample below establishes the exact value **ρ(12)=4**. Subsequent searches using explicit rho(12), four-reflex twelve-point polygonalizations, author names and conjecture, and targeted public challenge indexes found no later exact unrestricted value. This does not determine the entire TOPP function or its asymptotic coefficient.

## Independent integer witness and exact replay

This is an independently replayable unrestricted ρ(12)≥4 certificate. Indexed 0 to 11:
```
 99984106  -1782832
  2073263  99978505
-99990644  -1367848
 -1735814 -99984933
 27807497  73014078
-63953358  34291475
-58645160 -42349023
 74336211 -26429524
 25718012 -71829685
 73804528 -23337776
 24535835   8971161
-16288052 -12721332
```
The convex hull vertices in cyclic CCW order are 0,1,2,3. The exhaustive independent replay below does not use that fact or any order/turn pruning. It tests all (11!)/2=19,958,400 undirected Hamiltonian circular orders. It finds exactly 12,430 simple polygons, with counts 4→4,789, 5→6,760, 6→881; none with fewer than four reflexes. A minimum example is 0–1–2–3–6–5–4–9–10–11–8–7–0. A separate reviewer ran an equivalent complete enumeration and reproduced all counts and the same first minimum.

The [standalone JavaScript replay](../replay/207/verify.js) below uses the compact grid witness. The original enumeration can also be reproduced from this pseudocode:
1. For each ordered triple of distinct indices compute sign((x_b−x_a)(y_c−y_a)−(y_b−y_a)(x_c−x_a)). Check all 220 unordered triple determinants nonzero.
2. For each permutation p=(0,p₁,...,p₁₁) keep exactly one orientation by p₁<p₁₁. Reject if any nonadjacent edge pair (a,b),(c,d) properly crosses: signs (a,b,c),(a,b,d) opposite and signs (c,d,a),(c,d,b) opposite. Under known general position this is the only possible nonadjacent obstruction to simplicity.
3. Compute signed shoelace sum. Count vertices where consecutive turn's determinant sign differs from the shoelace sign. On a simple polygon these and only these are interior reflex angles.
All operations use integer signs; the checker uses widened integers for determinants/area.

## Other exact prior and continuations

AAK §6 separately poses 6.2, an O(1) gap between forced-hull-edge worst case and usual worst case, and 6.3/6.4 monotonicity of the two sequences; these are different questions. §4 Table 2 records lower bound 4 for n=13..16 and gap at larger n; no statement is made here beyond n=12. The 2015 Ferran Hurtado homage https://dccg.upc.edu/egc15/Problems-session-Ferran-homage.pdf separately repeats the monotonicity problem. AAK Lemma 7 proves at most one extra reflex if two interior Steiner vertices may be added; that does not resolve the no-Steiner conjecture. Targeted subsequent exact-priority searches did not reveal new published whole-function or asymptotic information; the exact unrestricted ρ(12)≥4 witness above was not located in prior published material.

## Smaller independently replayed witness (preferred for presentation)

All coordinates integral, box [-30,8]×[-8,9], indexed 0..11: `[(-4,-8),(7,-5),(8,9),(-30,7),(3,-5),(6,2),(-3,5),(-6,-2),(1,4),(-1,0),(3,0),(-4,4)]`. This is a separate order type (different histogram). All (11!)/2 orders exactly replayed twice, with 12,100 simple polygons: 4→4,818, 5→6,515, 6→767, none other. Minimum witness `0 1 2 3 6 8 11 5 4 10 9 7` (close back to 0). The count fully establishes the lower against the literature upper; do not misrepresent enumeration as a human-only proof or as a asymptotic result.

## Compact 16×12 grid witness (recommended visual)

Further integer compression gave `[(11,0),(16,1),(14,12),(0,7),(15,1),(15,6),(9,9),(9,2),(12,9),(11,3),(13,6),(7,7)]`. The all-cycle checker again asserts every triple noncollinear; it tests 19,958,400 cyclic orders and finds 12,232 simple polygons, with exact histogram 4→4,770, 5→6,663, 6→799 and none below 4. Minimum cycle `0 1 2 3 6 8 11 5 10 4 9 7`. Different replay histogram from the two previous examples confirms this is another realization, not a recounted duplicate result.

A 13-point follow-up, not needed for the central disproof: add `(-11,-9)` to the preceding [-30,8]×[-8,9] witness (not to the compact-grid witness). The exact hull-order DFS finds zero polygons with at most 3 reflexes after 272,624 nodes, and a simple 4-reflex cycle `3 4 7 12 0 1 2 5 8 6 10 9 11`. This strengthens lower-bound evidence in the adjacent size, with AAK's Theorem 2 still supplying ρ(13)≤4. Full all-cycle replay for this supplementary witness was started separately; do not claim its exhaustive histogram unless verified.
