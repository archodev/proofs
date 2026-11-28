# A regular profile without an unweighted decider for a weighted separation order

**Primary source:** [original statement](https://www.math.uni-hamburg.de/spag/dm/papers/Dissertation_Christian_Elbracht.pdf).

**Scope:** Thesis Problem 3.2.5: 64-point symmetric submodular order and a regular profile extending at the required factor 2, but no unweighted decider. Also works on bipartitions; standard overlap cardinality not refuted.

**Disproved on both universes:** full set separations and bipartitions. Explicitly, on 64 points there is a k-tangle with no unweighted decider, extending to a 2k-tangle, which is stronger than an extension to a regular 2k-profile. Primary: [Elbracht dissertation, Problem 3.2.5, p. 44](https://www.math.uni-hamburg.de/spag/dm/papers/Dissertation_Christian_Elbracht.pdf); [Elbracht–Kneip–Teegen, arXiv:2107.01087v3, Problem 13](https://arxiv.org/html/2107.01087v3#S3). Their Theorem 12 for standard f(A,B)=|A∩B| is not contradicted.

## Integer weights and universally light half-samples

Put V={1,...,64}, w_i=384/2^{floor(log₂ i)}, and k=385. Each of the six complete dyadic blocks [2^j,2^{j+1}−1], j=0,...,5, has total weight 384; the last index 64 has weight 6. Thus W=w(V)=2310=6k.

For every nonempty X⊆V of size r, the lightest ceil(r/2) members of X have weight at most 384. To see this, write their positions in the increasing list of X. Its i-th index is at least i, and the weights are nonincreasing. It is enough to bound the weight of the last ceil(r/2) positions of [r]. If r=2a−1, that interval is [a,2a−1]. For 2^j≤a<2^{j+1}, it contains 2^{j+1}−a positions of block j, and 2a−2^{j+1} positions of block j+1, so its total weight is
```
384[(2^{j+1}−a)/2^j+(2a−2^{j+1})/2^{j+1}] = 384.
```
For even r=2a<64, its interval [a+1,2a] is contained in the same interval for r+1; for r=64, compare [33,64] to [32,63], the exact interval for r=63 shifted one position to the right, which cannot increase the weight. Hence the half-sample bound holds for every X, with no enumeration needed.

## Submodular order and regular extension

On subsets define g(S)=min(w(S),W−w(S)). This is symmetric and nonnegative integral. It is submodular: t↦min(t,W−t) is concave, so adding a fixed nonnegative amount has nonincreasing increments as the start weight increases. Apply that fact to weights of S∩T, S\T, T\S to obtain g(S)+g(T)≥g(S∩T)+g(S∪T).

On bipartitions {A,V\A}, define the order to be g(A). For t=k or t=2k, orient every separation of order <t from its unique light side A, with w(A)<t, toward its heavy complement. The light sides are downward closed, giving consistency. The union of three light sides has weight <3t≤6k=W, so never covers V. Thus at either threshold this is an abstract tangle with the definitions in the source; it is in particular a regular profile. Explicitly, the co-small bipartition points from V to the empty side and is never chosen. For a direct check of the profile corner axiom, the union of two light sides has weight <2t≤W−t, so its complement cannot be light. The k-tangle is the restriction of the 2k-tangle.

Now let X be any nonempty candidate unweighted decider and take A to be its lightest ceil(|X|/2) elements. By the bound above, w(A)≤384<k. Consequently (A,V\A) belongs to the k-tangle, but |X∩A|≥|X∩(V\A)|, failing its strict majority rule. The empty X also fails strict majority on (empty,V). Note that w itself is a weighted decider, so the obstruction is genuinely to unweighted subsets.

Extend to the **full universe** of set separations (A,B), A∪B=V, by
```
f(A,B) = (g(A)+g(B))/2 + 770 |A∩B|.
```
This is symmetric and nonnegative integer-valued (weights are multiples of 6). Joins and meets use union/intersection on the first and intersection/union on the second coordinates, so g(A)+g(B) is submodular. The overlap term is modular: at each point the three membership states B-only, both, A-only form a chain under the separation order; as meet and join just sort the two states, the sum of the indicator of 'both' is unchanged. Nonempty overlaps have f≥770=2k and so never enter the two profiles. On bipartitions f=g(A), completing the full-universe counterexample.

## Arbitrarily large finite extension factors

The same phenomenon persists at any preassigned finite amplification q≥2, with upper regular tangle threshold qk. For an integer q it suffices to take T=3q+1 whole dyadic blocks on V=[2^T−1], replace 384 by C=2^T, and take k=C+1. Then W=TC≥3qk because C≥3q. The half-sample inequality is ≤C<k; the tangle condition still follows from W≥3qk. Inflate the separator penalty to qk. Results for finite real factors follow by using a larger integer q and restricting. This is one result, not a second count.

Priority screen: exact title/Problem 13, author/decider/2k search, the thesis, and Diderot-domain search returned the known standard-separator order theorem and the authors' different resilient hypergraph tangles, but no exact counterexample to Problem 13. This family is elementary and no smallest-ground-set claim is made.
