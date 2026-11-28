# Twelve two-intervals disprove strict fractional piercing bound

**Source:** [Original problem](https://arxiv.org/abs/1402.2064v2).

**Complete exact disproof** of pointwise tau*(I)<3 for all pairwise intersecting non-separated 2-intervals. A 2-interval consists here of at most two disjoint closed intervals on one real line. The genuine fractional wording is explicit in A. Gyárfás, *Combinatorics of Intervals*, §7 Problem 3 p.41 in the accessible preliminary version, https://citeseerx.ist.psu.edu/document?doi=4f2ed6734dc86f75cd6839187c88e5392128ff6b&repid=rep1&type=pdf ; and R. Aharoni, T. Kaiser, S. Zerbib, *Fractional covers and matchings in families of weighted d-intervals*, Combinatorica (2017) DOI https://doi.org/10.1007/s00493-016-3174-7 ; direct primary arXiv PDF https://arxiv.org/pdf/1402.2064 p.2 after Conjecture 1.4. An OCR mirror loses the superscript star. The ordinary statement tau<3 is long known false, and the separated two-track restriction is long known true.

## Exact witness

For labels A...L, use each row's union of the two indicated inclusive intervals:

```
 A [0,1]  [12,16]
 B [0,4]  [17,18]
 C [0,0]  [6,11]
 D [0,5]  [20,20]
 E [1,6]  [19,19]
 F [2,2]  [10,15]
 G [3,3]  [7,12]
 H [4,9]  [13,13]
 I [5,7]  [14,17]
 J [8,8]  [15,20]
 K [9,10] [16,20]
 L [11,14] [18,20]
```

The active labels at integer columns 0,...,20 are exactly:
```
ABCD ABDE BDEF BDEG BDEH DEHI CEHI CGHI CGHJ CGHK CFGK
CFGL AFGL AFHL AFIL AFIJ AIJK BIJK BJKL EJKL DJKL
```
The first column supplies 6 pair overlaps. Then each subsequent column changes exactly one of four labels, and its new label overlaps the 3 retained labels for the first time; the following nine-line independently replayable verification gives 6+20·3=66 distinct unordered pairs, proving all pairs intersect. At a noninteger point in (j,j+1), each active component is also active at the integer j since its endpoints are integers. Thus the depth anywhere is at most 4. The integer columns 4, 11 and 16 are the disjoint quadruples BDEH, CFGL, AIJK, which partition all twelve labels.

The proof of the lower bound needs no LP theorem. For any fractional piercing weights p(x)≥0 with sum over points in each edge at least 1, summing these twelve requirements counts each mass at most four times, so 12≤4Σ_x p(x) and total mass≥3. Conversely unit mass at 4, 11, 16 pierces every member, so tau*=3 (also tau=3). Equivalently assign dual weight 1/4 to each row.

Positive-length and all-distinct endpoints if desired: enlarge each endpoint slightly outward by a distinct amount in (1/8,1/4). Every original integer incidence survives, both components of any row remain disjoint, and any point in an enlarged component rounds to a nearest original integer in that original component. Thus depth at most four still holds and witnesses are robust, not dependent on endpoint-only contacts. Using common enlargement 1/4, then integer dilation by four, gives convenient nondegenerate rational/integer coordinates.

```python
from itertools import combinations
S = "ABCD ABDE BDEF BDEG BDEH DEHI CEHI CGHI CGHJ CGHK CFGK CFGL AFGL AFHL AFIL AFIJ AIJK BIJK BJKL EJKL DJKL".split()
assert len(S) == 21 and all(len(set(s)) == 4 for s in S)
E = set()
for i, s in enumerate(S):
    P = set(combinations(sorted(s), 2))
    assert len(P-E) == (6 if i == 0 else 3)
    E |= P
assert len(E) == 66 and len(set(S[4] + S[11] + S[16])) == 12
```

The published universally valid bound tau≤3 for intersecting 2-intervals is in T. Kaiser, *Transversals of d-Intervals*, DCG 18 (1997) pp.195–203 (also Gyárfás–Lehel 1970 for this intersecting case), so the example attains the universal upper bound, not merely a lower bound. *On two lower bound constructions* §5, https://citeseerx.ist.psu.edu/document?doi=d49490ff0f0d2a63e5370718f6f0e2021275681a&repid=rep1&type=pdf , documents their older integral witness (six 2-intervals, maximum depth 3) and its column model. The column model with m labels per group gives fractional lower 3m/(m+1) by uniform dual weights and can approach 3, but does not give equality: one point per long-stack with weights m/(m+1) spread uniformly among its m short locations is an exact fractional cover of weight 3m/(m+1). The genuine Gyárfás question is the pointwise strict inequality, not whether the supremum is below 3.

## Discovery and check

This is exactly a depth-four 2-interval representation of K12. Ordering starts of 2N components at depth k counts at most 2N(k−1)−k(k−1)/2 intersecting component pairs, even if starts tie (process tied starts consistently and tied ends after starts). For N=3k to reach weight 3 with equal weights, the comparison with N(N−1)/2 forces k≥4; 12 is the smallest possible **equal-weight** witness. This doesn’t claim minimality with unequal dual weights. The classical edge counting is in E. Scheinerman, D. West, *Interval representations of cliques and of subset intersection graphs*, §2 Thm.1, https://dwest.web.illinois.edu/pubs/subintgr.pdf . They explicitly give K8 at depth 3 and general bounds, but not K12 at depth 4. Searching depth-four K12/2-interval representation, exact Gyárfás Problem 3 wording, later author modern survey text, MathDB, Diderot, CrabResearch, aiXiv, Hexagon surfaced no exact later solution. Nearby 1996 depth-r bound only gives i_4(K12)≤3, not a 2-interval witness; the priority search is not exhaustive. This construction was found via DFS on a sequence of 21 active quadruples, starting ABCD, replacing one label at a time, requiring three genuinely new pairs per replacement, two runs per label, and all neighbors found before a final departure. The static witness and direct checks are sufficient independently of generation.

Bibliographic correction: the 1996 *An Upper Bound for the Depth-r Interval Number of the Complete Graph* is by Markus Eckstein, not Maas. Publisher: https://combinatorialpress.com/ars-articles/volume-042-ars-articles/an-upper-bound-for-the-depth-r-interval-number-of-the-complete-graph/ . Its general bound at n=12,r=4 yields 3, and its exact formula concerns r=3. The exact proof diagram `the figure reconstructed from these coordinates` includes the three cover columns and the 12 ÷ 4 lower bound. No publication was made.
