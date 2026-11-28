# Sharp quarter asymptotic for three interval-graph colors

**Source:** [Original problem](https://arxiv.org/html/2408.04308#S3.SS2).

## Priority: Aharoni–Kaiser–Zerbib Conjecture 1.4 is not a fresh resolution

Primary arXiv:1402.2064v2 p.2, https://arxiv.org/pdf/1402.2064 , asks whether tau*(H) ≤ d nu(H) for separated d-intervals. The counterpart on a single line (strict3 for d=2,nu=1) is a different result in another note. Even in the separated scope, the original conjecture is already false by immediate prior corollary, so do not count the refutation here. Barát–Gyárfás–Sárközy, *Clique Covers of Complete Graphs and Piercing Multitrack Intervals*, Electron. J. Combin. 32(3) (2025), #P3.45, DOI https://doi.org/10.37236/13267 , [primary journal PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v32i3p45/pdf/) or https://arxiv.org/html/2408.04308 §3.2(v), Figure 3, exhibit an interval (3,2)-coloring of K10 with no monochromatic K4. This means 10 separated 3-intervals pairwise meet and no point on any track belongs to more than 3. Each edge given dual weight 1/3 is feasible, and total weight 10/3>3. This is not merely the old integer four-point obstruction or AKZ Example 2.1 equality. d=1 is interval packing–piercing equality and d=2 follows from Tardos’s tau≤2nu, so d=3 is the first failing dimension. An older author-hosted draft (home.zcu.cz/~kaisert/papers/dintervals.pdf) misstated the stronger unseparated scope; arXiv v2 is the correct separated version for this assessment.

## Complete resolution of §3.2(v) asymptotic monochromatic clique constant

The 2025 paper’s Conclusion §3.2 presents Ramsey-type questions. Specifically paragraph (v) reports the universal n/4 lower bound for the largest monochromatic clique of interval (3,2)-colorings (the three interval graph colors together cover every pair; overlap of colors is explicitly allowed), and its K10 blown-up upper example approximately 3n/10. The sharp asymptotic coefficient is **1/4**, with exact finite bounds ceil(n/4) ≤ f(n) ≤ ceil(n/4)+1 for each n≥1. Here f(n) is the minimum possible largest monochromatic clique size across these colorings. The result needs no conjecture or computer. It does not give the exact finite f(n).

The lower bound is due to the original Gyárfás–Lehel Theorem 4, *A Helly-type problem in trees*, Colloquia Mathematica Societatis János Bolyai 4 (1970) pp.571–584, authored PDF https://www.renyi.hu/~gyarfas/Cikkek/02_GyarfasLehel_AHellyTypeProblemInTrees.pdf PDF page 6 / printed p.576. Any finite pairwise intersecting family of separated 3-intervals admits four (not necessarily on distinct tracks) piercing points. Thus at least one point hits ≥ceil(n/4) objects, a same-track clique. If a component is empty, add a private interval far from everything else on that track; this does not create any new pair intersections and the original theorem applies. Interval Helly likewise makes monochromatic clique size exactly the maximum point-depth.

For the upper bound split the n labels into groups A,B,C,D with sizes differing by at most 1, at most ceil(n/4) each. There are two disjoint chambers on each of the three tracks, paired by the three perfect matchings of K4:
```
track 1: A -> B     C -> D
track 2: A -> C     B -> D
track 3: D -> A     B -> C
```
In each chamber X -> Y place the intervals for all labels of X across one common long interval; place one interval for each Y label in mutually disjoint short slots inside that long interval. E.g. let M=ceil(n/4), index members of Y from j=1 to |Y|, choose chamber offsets L=0 and L=2M+4 on each track, choose long [L,L+2M+2], short j [L+2j,L+2j+1]. The long interval may simply be unused if X is empty. All labels have a nonempty interval in each track (on that track’s unique chamber containing their group). Every cross-group pair meets in its designated pair chamber. Each group is long somewhere because the oriented edges include the directed four-cycle A→B→C→D→A; hence within every group all labels pairwise meet too. At any point, only one chamber is active, with at most all its X members plus one Y member, giving depth at most M+1. This works when n<4 or some groups are empty as well. Thus 1/4 ≤ f(n)/n ≤ 1/4+O(1/n), proving the limit 1/4. For n=4m, the configuration itself has largest monochromatic clique exactly m+1, since every short slot in every nonempty chamber lies in m long components.

The same family with equal groups of size m has **exact tau*=4m/(m+1)**: the depth proof gives the dual lower bound assigning 1/(m+1) to each object. For the upper bound, use only the four directed-cycle chambers A→B, B→C, C→D, D→A; put weight 1/(m+1) on one point in each of their short slots. Each object receives m/(m+1) from the chamber where it is long, and 1/(m+1) where it is short. Total weight 4m/(m+1) and equality. Since tau* ≤ tau ≤4 by Theorem 4, the sharp supremum for pairwise intersecting separated 3-intervals is exactly 4, improving the 10/3 prior lower once m≥6. This construction approaches 4; it does not assert pointwise attainment. It gives the single same extremal construction, not a second counting item.

Exact latest priority search on §3.2(v), interval (3,2)-coloring 1/4, four-group long-short tournament chambers and separated fractional supremum 4 did not find the improved asymptotic result beyond the 2025 paper’s [1/4,3/10] gap. The 1970 primary proves the integral piercing upper with a small witness (10 sets), not this asymptotic clique proportion. The old long/short **one-line** lower-bound constructions for homogeneous d-intervals do not directly have the separated 3-track perfect-matching placement. Wei Rao arXiv:2501.03207v2 (2025) reports general fractional Helly and piercing bounds, not the exact constant; Elbassioni–Gajjala–Ray arXiv:2607.28062v2 treats approximation hardness for different parameter. The prior K10 3-track figure is fully credited above.

Optional bounded search, not needed for the proof and not a conclusion about all interval graphs: `separated_pathsq.cpp` tested all feasible second permutations modulo reversal with ≤2 edges overlapping the first fixed path square, and all completing third permutations using a width-two greedy DFS. It found no cover of K11 by three squares of Hamilton paths (98,714 admissible candidate second paths, 53,128 recursion nodes in the third-path attempts). Actual interval graphs of width three may not be path squares. The new asymptotic result supersedes the need for this small unresolved finite case.

### Optional finite exact strengthening: K11 at depth 3

Using true width-3 interval graphs rather than only squares of paths, the following endpoint triples (one row per separated object) give a pairwise intersecting 11-vertex family of maximum depth 3. No K12 representation of depth 3 exists on 3 tracks: each depth-3 interval graph on 12 objects has at most 2·12−3=21 edges by left-endpoint counting, and 3·21<66.

```
0  [0,4] [6,7] [0,0]
1  [5,8] [2,2] [0,1]
2  [6,6] [3,8] [2,2]
3  [7,7] [5,6] [5,8]
4  [4,8] [0,0] [3,3]
5  [0,1] [4,5] [0,4]
6  [1,5] [8,8] [8,8]
7  [8,8] [7,8] [4,7]
8  [0,0] [0,3] [7,8]
9  [2,2] [0,4] [6,6]
10 [3,3] [1,1] [1,5]
```

The same nearest-integer argument permits every component to be expanded by <1/2 to have nonzero length. Exact max-depth and all 55 intersections were independently replayed from the arrays. Fractional optimum is exactly 11/3: each row weight 1/3 for the lower, and an explicit fractional cover giving the following masses in ninths on (track,integer location) for the upper, with tracks indexed 0,1,2:
(0,3):5, (0,7):2, (0,8):3, (1,0):4, (1,1):4, (1,5):5, (1,8):4, (2,0):4, (2,6):1, (2,7):1. Every row receives 9. This is a finite supplemental verification.
