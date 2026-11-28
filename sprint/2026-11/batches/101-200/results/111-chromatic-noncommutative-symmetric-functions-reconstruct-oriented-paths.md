# Chromatic noncommutative symmetric functions reconstruct oriented paths

**Primary source:** [Original problem](https://arxiv.org/html/2606.03436v3#S4).

**Verified scope:** Hao–Zhu Conjecture 2 holds for every oriented path; two- and three-part coefficients suffice in O(n) selected queries.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Archive status:** alias of result 012; supporting proof or refinements below. This row is not an additional result.

**Replay and supporting files:**
- [embedded-01.py](../replay/111/embedded-01.py)

---

# All oriented paths are reconstructed by their chromatic noncommutative symmetric functions

**Full affirmative resolution of Hao–Zhu, [arXiv:2606.03436v3 §4, Conjecture 2](https://arxiv.org/html/2606.03436v3#S4).** In fact only basis coefficients with two or three parts are needed, and an oriented path on n vertices can be reconstructed from O(n) such coefficient queries. This is an unbounded exact proof, not an extension of the source's finite search.

## Setup: the first and second cuts

Let the oriented path have vertices 1,…,n and let ε_i∈{−1,+1} indicate whether the edge from position i to i+1 points to the right; positive means rightward. Set ε_0=ε_n=0. Reversal of traversal replaces ε_i by −ε_{n−i}; these are the only two traversals since the underlying graph is a path. For n=1 and n=2 there is just one isomorphism type, so assume n≥3.

In Hao–Zhu Definition 2.1, every retained-edge subset contributes the list of component sizes sorted by decreasing sum of outdegree minus indegree in the original graph, breaking ties by decreasing size. Let c(α) be the coefficient of Ψ_α multiplied by (−1)^(n−ℓ(α)); it counts retained-edge subsets with sorted size composition α. Indeed the number of retained edges for α into ℓ parts is n−ℓ. We will work with this nonnegative count; lengths 2 and 3 are respectively obtained by deleting one and two edges, then keeping all other edges.

The degree sum of an interval [u,v] is ε_v−ε_{u−1}: internal arrows cancel in the sum. For one cut i, the two pieces have sizes i and n−i and respective degrees ε_i and −ε_i, so the source's composition is (i,n−i) if ε_i=+1, otherwise (n−i,i). For 1≤i<n/2, a contribution to c(i,n−i) can only come from cuts i and n−i. Hence
```
d_i := c(i,n−i)−1 = (ε_i−ε_{n−i})/2.
```
It follows that if d_i≠0, both mirrored edges are individually determined: ε_i=d_i and ε_{n−i}=−d_i. If d_i=0 the two signs agree but their common sign is unknown. When n is even, take d_{n/2}=0 and include the single midpoint edge as one unknown. Each unknown is indexed by the smaller position i of its mirror pair (or i=n/2). Path reversal preserves all determined coordinates and simultaneously negates all unknown signs. To finish it suffices to learn, for each pair of unknown indices, whether their common signs agree.

## Grouping two cuts by their exterior lengths

Consider ordered positive gap lengths (a,b,c) summing to n. They correspond to exactly the cuts at a and a+b=n−c, with respective signs (u,v)=(ε_a,ε_{n−c}). The degree sums of the three pieces are (u,v−u,−v); their sorting is entirely independent of internal arrows. Write E_{abc} for the unit vector at the composition (a,b,c). For each fixed multiset of three sizes, the observable vector of matching CNSF coefficients is the sum of one unit vector over each **distinct** ordering (a,b,c), not over six permutations with multiplicity.

Group these orderings into pairs (a,b,c),(c,b,a) with unordered exterior sizes {a,c}, letting a=c be a one-element group. Reversing traversal exchanges the two orderings (or fixes the one ordering) while preserving the output composition of that cut set; this follows also from the degree rule. Thus the sum for each group is invariant under simultaneous reversal of every unknown sign. Further, it depends *only* on the edge variables of the two mirrored pairs named by the exteriors. Consequently when the group involves at most one unknown sign, its entire contribution is fixed and computable from the one-cut data, ignoring what that sign actually is. This includes a=c, and the cases both exteriors are determined. When a≠c, they cannot name the same mirrored pair: that would require a+c=n, whereas b>0.

For two distinct exteriors both unknown, consider their two common signs. If they agree, one ordering gives (a,b,c) and the other (c,b,a), because the cut sign pairs are both ++ or both −−. If they disagree, one ordering gives (max(a,c),min(a,c),b) and the other (b,max(a,c),min(a,c)): at cut signs (+,−) the two exterior pieces have degree +1 and sort by size, followed by the middle of degree −2; at signs (−,+), the middle has degree +2 and the two exteriors have degree −1. This also handles repeated sizes because identical compositions are simply aggregated.

## Extracting the pairwise sign information

Make a baseline orientation by placing sign +1 on each unknown position, leaving all determined positions as learned. For a fixed multiset of three sizes, form Δ = baseline coefficient vector minus the actual coefficient vector. All groups with at most one unknown cancel. A group with two unknown signs also cancels if the signs agree, and otherwise contributes D_{a,c}, the equal-sign vector minus the unequal-sign vector above. Thus Δ is the sum of the D_{a,c} for exactly the two-unknown groups that disagree. For any specific three sizes there are only three possible distinct exterior groups, so the following computations solve them all.

If x<y<z are the three sizes, the three possible nonzero difference vectors are:
```
Exterior pair   Middle       D equal minus unequal
{x,y}            z          E_xzy + E_yzx − E_yxz − E_zyx
{x,z}            y          E_xyz + E_zyx − E_zxy − E_yzx
{y,z}            x          E_yxz + E_zxy − E_zyx − E_xzy
```
The three indicator weights h_xy,h_xz,h_yz in Δ are directly recovered:
```
h_xz = Δ_xyz;
h_xy = Δ_yzx + h_xz;
h_yz = Δ_zxy + h_xz.
```
One may set the weight of a group with at most one unknown to zero, as the contribution had already canceled. This proves independence without relying on computations or a rank assumption.

For multiset {x,x,y}, x<y, only the distinct-exterior group {x,y} has two potentially unknown signs; its difference vector is E_xxy−E_xyx, so its disagreement is Δ_xxy. For {x,y,y} it is E_xyy−E_yxy, so use Δ_xyy. Any equal-exterior group cancels by the earlier reflection argument. For {x,x,x} no distinct pair occurs.

Now let i<j be any two distinct unknown indices. They both lie in [1,⌊n/2⌋], so n−i−j>0. Apply the above rule to the multiset of sizes {i,j,n−i−j}, and read the disagreement indicator h_ij of the exterior group {i,j}; the repeated-size cases cover all degeneracies. This determines the relative signs of *every* unknown pair. If no unknown sign remains, the orientation is already known. Otherwise choose one anchor unknown sign to be +1 and reconstruct all other unknown signs from their pairwise relation to that anchor. This is unique up to simultaneous negation of unknown signs, precisely the path reversal already noted. It proves the conjecture. In fact only one anchor's pairs are needed: there are O(n) one-cut queries and at most three coefficient queries per anchor pair, hence O(n) queries in all. The baseline contributions for each queried coefficient can be computed by considering at most six ordered gap triples, independent of n.

## Sources and exact priority screen

[Hao–Zhu v3](https://arxiv.org/html/2606.03436v3) supplies the sorting/normalization convention (Definition 2.1, with its preceding text) and the precise statement (§4, lines 973–984). Its up-to-24-vertex verification uses coefficients with exactly one nonsingleton part, not the one- and two-cut method here. The paper does use selected length-2/3 coefficients for particular path classes and reconstructs several near-end edges, but it does not give this all-pair linear disentangling or an unbounded proof. [MathDB #375071](https://mathdb.com/p/375071/the-conjecture-that-chromatic-noncommutative-symmetric-funct) lists no solution at check time. Exact source/title/author searches and searches for a two-cut/three-part proof across GitHub, Diderot, TruReTuring, Hexagon and OpenAI surfaced no prior full resolution. Campbell's [arXiv:2410.04669](https://arxiv.org/abs/2410.04669) is the original NSym lift, not a proof of this later path conjecture. Scope is oriented paths, not general oriented trees, other chromatic invariants, or Stanley's undirected tree conjecture. No public edits or outreach.

## Small example and independent exact replay

One cut alone does not suffice: on four vertices the edge words (+++) and (+−+) are not isomorphic but share c(1,3)=c(2,2)=c(3,1)=1. The midpoint and the two agreeing outer edges are two unknown sign variables. With two cuts, (+++) has c(1,1,2)=1 while (+−+) has c(1,1,2)=0. This is precisely the repeated-length indicator Δ_(1,1,2) for exterior sizes {1,2}.

The following implementation computed the source's coefficients directly from sums of actual vertex degrees, and passed exact reconstruction up to n=15: all 32,767 labeled words (including each coordinate-reversed orientation). This only supplements, and is not needed by, the exact all-n argument above.
```python
from collections import Counter
from itertools import combinations, permutations, product
import sys

def exact_signature(edgeword):
    "Independent literal extraction: sum indegrees/outdegrees inside each piece."
    n=len(edgeword)+1
    deg=[0]*n
    for i,s in enumerate(edgeword):
        deg[i]+=s
        deg[i+1]-=s
    table=Counter()
    for k in [1,2]:
        for cuts in combinations(range(1,n),k):
            ends=(0,)+cuts+(n,)
            components=[(sum(deg[l:r]),r-l) for l,r in zip(ends,ends[1:])]
            parts=tuple(length for _,length in sorted(components,reverse=True))
            table[parts]+=1
    return table

def reconstruct(n, observed):
    # Index edges by 1 through n-1, padding at 0 and n.
    base=[0]*(n+1)
    unknown=[]
    for i in range(1,n//2+1):
        d=0 if i==n-i else observed[i,n-i]-1
        if d:
            base[i],base[n-i]=d,-d
        else:
            unknown.append(i)
            base[i]=base[n-i]=1
    answer=base[:]
    if not unknown:
        return tuple(answer[1:n])
    i=unknown[0]

    for j in unknown[1:]:
        x,y,z=sorted((i,j,n-i-j))
        candidates=Counter()
        for a,b,c in set(permutations((x,y,z))):
            u,v=base[a],base[n-c]
            out=tuple(l for _,l in sorted(((u,a),(v-u,b),(-v,c)),reverse=True))
            candidates[out]+=1
        d=lambda shape:candidates[shape]-observed[shape]
        if x==y:
            h=d((x,x,z))
        elif y==z:
            h=d((x,y,y))
        else:
            hxz=d((x,y,z))
            hxy=d((y,z,x))+hxz
            hyz=d((z,x,y))+hxz
            h={(x,y):hxy,(x,z):hxz,(y,z):hyz}[i,j]
        assert h in (0,1), (n,i,j,h)
        answer[j]=answer[n-j]=1-2*h
    return tuple(answer[1:n])

def audit(N=14):
    total=0
    for n in range(1,N+1):
        for w in product([-1,1],repeat=n-1):
            reconstructed=reconstruct(n,exact_signature(w))
            assert reconstructed in (w,tuple(-x for x in reversed(w)))
            total+=1
    print(f"Exactly reconstructed all {total} labeled orientations through n={N}.")

if __name__=="__main__":
    audit(int(sys.argv[1]) if len(sys.argv)>1 else 14)
```
