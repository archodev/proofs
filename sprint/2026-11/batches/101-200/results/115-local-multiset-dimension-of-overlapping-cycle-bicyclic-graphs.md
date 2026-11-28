# Local multiset dimension of overlapping-cycle bicyclic graphs

**Primary source:** [Original problem](https://arxiv.org/html/2607.10311v1#S7).

**Verified scope:** Exact figure-eight answer with arbitrary attached trees and exact theta case including bare mixed parity exceptions; one bundle, not a general bicyclic theorem.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/115/embedded-01.py)

---

# Local multiset dimension of overlapping-cycle bicyclic graphs

**Full solution to [Farhan–Klavžar–Kuziak–Yero, arXiv:2607.10311v1 §7.3 Problem 17](https://arxiv.org/html/2607.10311v1#S7.SS3), originally [Alfarisi–Susilowati–Dafik–Fadekemi 2023, Open Problem 3.1, p. 69](https://wseas.com/journals/mathematics/2023/a165106-1749.pdf).** The local multiset dimension is **1 when both cycles are even, and 2 otherwise**, independent of all attached trees.

## Exact scope

The 2023 source Definition 1.2 explicitly defines a bicyclic graph to have exactly two cycles, and its Problem 3.1 asks for their nonempty vertex intersection. Distinct cycles with at least two common vertices force a third simple cycle: choose a segment of the second cycle with distinct endpoints on the first and interior disjoint from it, using an edge outside the first. Joining the segment to either of the two arcs of the first cycle gives two distinct cycles, neither of which is the first, so at least one is new. Such a segment exists whenever the distinct second cycle meets the first in at least two vertices. Thus the exact scope is a figure-eight, with cycles C₁ and C₂ meeting in a single vertex r, together with arbitrary attached trees. It is not the broad convention “cycle-space rank two,” which would add theta cores (three simple cycles). Every edge outside C₁∪C₂ is a bridge. A path between different cycles passes through r; distances within each cycle are intrinsic, because leaving it cannot provide a return route at a different vertex (that would create an additional cycle).

## Proof

Here a landmark set W must distinguish **all** adjacent vertices, including its own, by the multisets {d(x,w): w∈W}. There is no identification of the entries by landmark.

Pick a neighbor a of r on C₁, and a neighbor b of r on C₂. Every bridge separates one component disjoint from the connected two-cycle core. Going across that bridge into the disjoint component increases the distances to both landmarks by one; their multisets are different.

For x∈C₁ the distance to b is d(x,r)+1 (it must go through r), and d(x,a)≤d(x,r)+1 by the triangle inequality. Thus its **sorted** distance pair is always (d(x,a), d(x,r)+1). This is the point preventing distance swaps from defeating the multiset test. For x∈C₂ the sorted pair is similarly (d(x,b), d(x,r)+1).

In each even cycle the distances from r differ along every edge. In an odd cycle C_(2h+1), the unique edge with equal endpoint distances from a specified vertex t is its opposite edge, joining the two vertices h steps from t. This edge is different for distinct choices of t: numbering vertices modulo 2h+1, it is {t+h,t+h+1}, and this edge uniquely determines t. Therefore the two coordinates d(·,a) and d(·,r) cannot both tie across any edge of C₁, and likewise for b and r on C₂. We have verified every edge of the graph, so {a,b} resolves.

A connected nontrivial graph with a singleton resolving set {z} must be bipartite: adjacent distances from z differ by at most one and, if unequal, have opposite parity. Conversely in a bipartite graph, parity of distance from any z distinguishes the endpoints of each edge. The figure-eight graph is bipartite exactly when both cycles are even. Empty landmark sets cannot resolve any edge. Combining the lower bound and the construction proves the stated exact formula.

## Optional strict generalization: a bouquet of any number of cycles

Suppose s≥2 simple cycles share only their single common root r, still allowing arbitrary trees attached to their vertices. If k is the number of odd cycles, the same proof gives dimension 1 for k=0 and max(2,k) otherwise. Indeed, every odd cycle requires a landmark in the component of G−r meeting its nonroot vertices: its edge opposite r has equal endpoint distances to everything outside that component, since all paths to those vertices pass through r. Those required components are pairwise disjoint. The nonbipartite lower bound of 2 also remains. For the upper bound choose one neighbor of r on each odd cycle; if there is only one odd cycle add a neighbor of r on an even cycle. For an edge on a cycle without its own landmark, all landmarks lie at distance d(x,r)+1 and the cycle is even. For a cycle with its own landmark, the sorted multiset has d(x, its own landmark) as minimum and d(x,r)+1 repeated over all other landmarks, so both quantities are recoverable and the same opposite-edge argument applies. All bridges are resolved as before. This is a generalization, not a separate campaign count.

## Exact prior screen

The original 2023 paper proves the matching parity formula for the **disjoint** cycle case (Theorem 2.2) and leaves overlapping cycles as Open Problem 3.1. The 2026 survey repeats that distinction in Theorem 5.6 and Problem 17. [Alfarisi et al., Local Multiset Dimension of Amalgamation Graphs](https://doi.org/10.12688/f1000research.128866.1) has bounds for identical-copy amalgamations and exact path/complete/fan/wheel families (including triangle bouquet special cases), not this arbitrary unequal-cycle family. The published leaf-removal bound (survey Theorem 5.11) can transfer a core upper bound but does not provide the missing figure-eight upper bound; the direct proof above already covers all attached trees. Searches for the exact survey/problem number and for local multiset dimension of overlapping cycles, figure-eights, wedges, amalgamations and cactus graphs found no exact earlier classification. This is not the ordered local metric dimension or local outer multiset dimension. No public changes or outreach.

## Exact extension to the abstract's broader cyclomatic-number-two convention

The abstract of the 2023 source (p. 64) instead calls a connected graph bicyclic when |E|=|V|+1. Unlike body Definition 1.2 this also includes theta graphs. The overlap case is fully resolved under that convention too:

**Theorem (theta cores).** Let G be formed by attaching arbitrary trees to a simple theta core Θ(p,q,r) with U–V branch lengths 1≤p≤q≤r and at most one branch of length 1. Its local multiset dimension is:
* **1** if p,q,r have the same parity.
* **3** if the graph is the **bare core**, parity is mixed, and either p=q<r or q=r=p+1.
* **2** in every other mixed-parity case, including every theta with at least one nonempty attached tree.

Figure-eights are classified in the first part of this note. These are the only overlapping cases in the cyclomatic-number-two convention. To see this, remove trees and suppress degree-two vertices in the connected 2-core. The sum of degree−2 is 2, so the compressed multigraph is either a single degree-four vertex with two loops (a figure-eight), or two degree-three vertices, each incident with a loop and an interconnecting bridge (disjoint cycles), or connected by three parallel branches (theta). Restoring subdivisions and rooted trees preserves these descriptions. In a theta, the core distances are unchanged by attached trees. The same-parity case is bipartite (all three cycles are even); a mixed-parity case is not, so needs at least two landmarks.

### Path-distance rules and swap test

On a branch of length L denote position by t∈{0,…,L}, starting at U. Let s=p be the minimum branch length. From U and V the respective distances are
```
A(t)=min(t,s+L−t),  B(t)=min(s+t,L−t).
```
From a landmark outside the branch, with distances α to U and β to V, the distance is min(α+t,β+L−t), including endpoints. This follows because one must enter the branch at U or V. Such a profile has its only equal-distance edge at the half-integer crossover center (L+β−α)/2, if that center lies on an edge. A landmark near U at position 1 on its own branch L has distance min(t−1,s'+L+1−t) for t≥1, where s' is the minimum other branch length, and distance 1 at U. The union of two branches is isometric if the omitted branch is no shorter than the shorter of the included branches: any detour using the omitted U–V branch can be replaced by an included shortest branch. Between two two-landmark multisets equality means either both labeled distances tie, or the two labeled distances swap. A nontrivial swap forces the function “first distance minus second distance” to go from +1 to −1 or vice versa across that edge, by the adjacent-distance bound.

### All mixed-parity nonexceptional cases have a two-landmark set in the core

**Case I: some branch of length L>s has the same parity as s.** Use U and the landmark on that L-branch at coordinate L−s. Their distance is even, as the L+s cycle is isometric and this coordinate is even. Hence on that cycle both distances have the same parity at each vertex and that parity flips across all edges, resolving them. The landmark's distances to V and U are respectively s and an even α≥2. On the remaining branch Q with coordinate t, the two labeled distances are min(t,s+Q−t) and min(α+t,s+Q−t), so are in fixed nondecreasing order and cannot be swapped. Their crossover centers are distinct (separated by α/2), so they do not tie together. This also resolves the remaining branch.

**Case II: both longer branches have parity opposite s.** Let q≤r be their lengths. Use their first neighbors b and c of U, respectively. A marker on such a branch L is distance 1 to U and distance s to V if L=s+1, else s+1 (the next allowed length is s+3). Along the shortest branch both distances are nondecreasing, and each is strictly increasing all the way unless its branch length is s+1, in which case it ties only on the last edge to V. So the shortest branch is resolved unless q=r=s+1, the exceptional case.

For an edge on one of the two marked branches, let L be its length. At t=0 both distances are 1; at t=1 its own marker has distance 0, resolving the first edge. At t≥1 its own distance is min(t−1,s+L+1−t). If the other marker is distance s+1 from V, its distance on this branch is min(t+1,s+L+1−t). These are in fixed order and their crossover centers differ by one, so no adjacent equality. The only remaining possibility outside the exception is q=s+1 and L=r≥s+3, with the external marker at distance s from V. Write s+L=2m+1. The external profile is min(t+1,2m+1−t), with integer crossover m and thus no tied edge. The internal profile is min(t−1,2m+2−t). For t≥1, the difference external minus internal is +2 up to t=m, then 0 at t=m+1, then −1 from t=m+2 onward (restrict to the branch). There is no nontrivial swap. This finishes Case II. Cases I and II exhaust all mixed parity cases except p=q<r with opposite parity of r and q=r=p+1. All bridges are automatically resolved when all landmarks are in the core.

### No two landmarks work in either bare exceptional core

Write the two equal branches as A,B of length d and the remaining branch as E of opposite parity and length e. Exactly the two exceptional shapes mean e≥d−1 (either e≥d+1 as the longer opposite-parity branch, or e=d−1). Both A∪E and B∪E are isometric odd cycles. Two marks in an isometric odd cycle cannot resolve its edges: the two arcs between marks have opposite parity, and the central edge of the odd arc swaps their two distances. In detail, for an arc of odd length 2k+1 the two central vertices have distances k,k+1 in opposite orders, since the alternative route through the other arc has length at least those distances. Thus any resolving pair must be one strictly interior landmark at position t on A and another strictly interior at u on B.

The distance profiles of these proposed marks on A∪B agree with intrinsic distances on that even cycle, even if e=d−1. For a landmark at t∈[1,d−1], distances to both endpoints can be achieved directly and cannot be shorter via E, since t+e≥d and (d−t)+e≥d if e≥d−1. On its own branch direct distance is unchanged; for an interior target at x of the other branch, the two extra routes through E have lengths t+e+d−x and d−t+e+x. They are at least t+x and d−t+d−x, respectively, because e+d≥2d−1 and 2≤2x≤2d−2. This establishes the intrinsic profiles, including endpoints separately. If t+u is odd, the A∪B arc through U has odd length and its central edge causes a swap. So t and u must have the same parity.

On E the two profiles are f_t(x)=min(t+x,d−t+e−x), and f_u(x) analogously, with centers c_t=(d+e)/2−t and c_u=(d+e)/2−u. These centers are both half-integers strictly between 0 and e, since e≥d−1 and t,u∈[1,d−1]. If t=u the two profiles tie across the same central edge. Otherwise assume t<u. The profiles are on opposite slopes at the edge centered at (d+e−t−u)/2=(c_t+c_u)/2: this midpoint is half-integral, and the neighboring integer endpoints lie between the centers because u−t≥2. The two distances swap there. So no pair resolves the bare core.

### Three landmarks suffice in the exceptional bare cores

First assume s≥2. The two endpoint landmarks U,V have the same multiset across exactly the central edge of each odd branch. More generally, away from a central edge, their old two-element multisets share a distance value only if one endpoint profile ties across the edge. Indeed, for an edge t,t+1, either cross identity A(t)=B(t+1) or B(t)=A(t+1) implies 2t=L−1 or s=1, by comparing the two possible expressions for each minimum above. The individual endpoint tie centers (L−s)/2 and (L+s)/2 are different. Consequently adding a third marker cannot turn an unequal pair of old multisets into equality unless one endpoint profile ties and the third marker exactly swaps the two values of the changing profile there: equality after adding one entry on each side requires at least one old entry in common. At a central odd edge it suffices that the third distance is not tied.

If some branch Q has length L≥s+2, add its first vertex w as the third marker. Its distances to U,V are 1,s+1, so on every other branch its profile is A(t)+1. This distinguishes the odd central edge and does not create a swap: it is constant at A's tie and changes in the same direction as A at B's tie. On Q itself the profile is min(t−1,s+L+1−t) for t≥1. At an odd central edge it increases, and it also increases at B's left plateau edge if present: the latter has t=(L−s−1)/2≥1 because L≥s+2 and a plateau requires opposite parity. At A's right plateau edge t=(s+L−1)/2, the third marker values are t−1,t, while B values are L−t,L−t−1. For a swap one would need 2t=L, forcing s=1, which was excluded. Thus the triple works.

If every branch has length s or s+1, and s≥3, instead use the first vertex w on a shortest branch. Its profile on a branch of length s+1 is min(t+1,2s−t). At the B-plateau t=0 it increases, and at the A-plateau t=s it decreases, following the direction of the other (changing) endpoint distance. Its only plateau is at t=s−1, different from the odd central edge t=s/2 if that edge exists, since s≥3. On a different shortest branch the w profile min(t+1,2s−1−t) has an integer crossover and no ties; on its own shortest branch it is |t−1| and likewise has no ties. Shortest branches have no endpoint plateaux. This verifies the triple.

The tiny exceptional cases not covered are Θ(1,2,2), Θ(2,2,3), and Θ(2,3,3), with paths named A,B,C in increasing length. For (1,2,2) choose {U,B₁,C₁}, giving sorted multisets U:(0,1,1), V:(1,1,1), B₁=C₁:(0,1,2). For (2,2,3) choose {U,A₁,B₁}, giving U:(0,1,1), V:(1,1,2), A₁=B₁:(0,1,2), C₁:(1,2,2), C₂:(2,2,2). For (2,3,3) choose {U,B₁,C₁}, giving U:(0,1,1), V:(2,2,2), A₁:(1,2,2), B₁=C₁:(0,1,2), B₂=C₂:(1,2,3). Here equality between the written labels of nonadjacent vertices simply indicates identical multisets. All edges are resolved.

### Attaching any tree to an exceptional core drops its dimension to two

Choose a core vertex x that has an off-core tree neighbor w, and choose a core neighbor y of x on any branch through x. On the core, d(z,w)=d(z,x)+1≥d(z,y), so the sorted pair is (d(z,y),d(z,x)+1), in fixed order. On the selected branch Q the tied edges for x and y are disjoint, because Q is contained in an isometric cycle formed with the shortest other branch, and antipodal edges for distinct vertices in an odd cycle are distinct.

For any other branch of length L, an edge can tie for both x and y only if δ(x)=δ(y), where δ(v)=d(v,V)−d(v,U), since its potential plateau center is (L+δ(v))/2. Let Q have length Q and the shortest other branch length be s'. At coordinate t on Q, δ(t)=clip(Q−2t,−s',s'). This follows by taking the minimum of each direct and detour path to U and V. For adjacent positions on Q it repeats only in a saturated sector. Among exceptional cores, the only branch on which adjacent δ values can repeat is the long E in the repeated-shortest type: when Q≤s'+1, even the endpoint intervals have strict change; when Q=E>d in the repeated-shortest case, s'=d and saturated δ=±d. In that case the other branches both have length d, so their center (d+δ)/2 is an integer, and there is no tied edge anyway. Hence the pair works on the core. The tree bridge xw gives multisets {1,1} and {0,2}; every other bridge keeps both landmarks on the same side and shifts both distances when crossed. This proves the asserted two-landmark result for all attachments.

Exact exhaustive calculations over all bare theta triples through branch length 12 verified the stated classification, and scans with a pendant path of each length 1 through 4 at every vertex of a sample of all exceptional types verified the tree effect. These finite checks were discovery and corroboration, not premises of the proof. Source-specific and general searches for local **multiset** dimension of theta cores found only the different ordered metric dimensions or the original open question, not this classification. Both conventions resolve the same posed problem and should not be double-counted.

### Independent exact replay

This checks the explicit upper constructions using independent directed-from-source BFS distance tables (the graph itself is undirected). For exceptional bare cores it exhausts all pairs and for each possible attachment vertex it also replays the constructive two marks. The output was `352 41 754`: 352 bare cores, 41 verified bare exceptions, and 754 individual attachment choices. The all-length proof above does not rely on this range.

```python
from collections import deque
from itertools import combinations, combinations_with_replacement

def theta(lengths, attachment=None):
    paths=[]; adj=[[],[]]
    def add(a,b):adj[a].append(b); adj[b].append(a)
    for L in lengths:
        P=[0]
        for _ in range(L-1):
            P.append(len(adj));adj.append([])
        P.append(1)
        for a,b in zip(P,P[1:]): add(a,b)
        paths.append(P)
    if attachment is not None:
        w=len(adj);adj.append([])
        add(attachment,w)
    return paths,adj

def distances(adj,source):
    d=[-1]*len(adj); d[source]=0; Q=deque([source])
    while Q:
        v=Q.popleft()
        for z in adj[v]:
            if d[z]<0:d[z]=d[v]+1;Q.append(z)
    return d

def resolves(adj, W, ds=None):
    D=[distances(adj,w) for w in W] if ds is None else [ds[w] for w in W]
    sig=[tuple(sorted(x)) for x in zip(*D)]
    return all(sig[a]!=sig[b] for a,nei in enumerate(adj) for b in nei if a<b)

def predicted_choice(L,P,adj,attachment=None):
    s,q,r=L; mixed=len({x%2 for x in L})>1
    if not mixed:return (0,),1
    for l,path in zip(L,P):
        if l>s and l%2==s%2:return (0,path[l-s]),2
    if q%2!=s%2 and r%2!=s%2 and not(q==r==s+1):
        return (P[1][1],P[2][1]),2
    if attachment is not None:
        return (len(adj)-1,next(z for z in adj[attachment] if z!=len(adj)-1)),2
    if L==(1,2,2) or L==(2,3,3):return (0,P[1][1],P[2][1]),3
    if L==(2,2,3):return (0,P[0][1],P[1][1]),3
    if r>=s+2:return (0,1,P[2][1]),3
    return (0,1,P[0][1]),3

def audit():
    cases=nopair=treecases=0
    for L in combinations_with_replacement(range(1,13),3):
        if L[1]==1: continue
        P,adj=theta(L)
        W,k=predicted_choice(L,P,adj)
        assert resolves(adj,W), (L,W)
        cases+=1
        if k==3:
            D=[distances(adj,w) for w in range(len(adj))]
            assert not any(resolves(adj,pair,D) for pair in combinations(range(len(adj)),2)), L
            nopair+=1
            for x in range(len(adj)):
                P1,adj1=theta(L,x)
                W1,k1=predicted_choice(L,P1,adj1,x)
                assert k1==2 and resolves(adj1,W1), (L,x,W1)
                treecases+=1
    print(cases,nopair,treecases)
if __name__=="__main__":audit()
```
