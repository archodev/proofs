# When the R-disjoint core–corona upper bound is tight

**Source:** [Original problem](https://arxiv.org/html/2603.10316v1).

**Complete for the explicitly intended vertex-set count (and the total count of odd cycles, which yields the same equality class).** The characterization uses one perfect-matching test on a canonical induced graph. A matching-based block-tree algorithm recognizes the class in polynomial time, with no maximum-independent-set oracle and no enumeration of odd cycles or maximum independent sets.

## Exact scope and priority

Kevin Pereyra, [arXiv:2603.09797v1, §5, Problem 5.5](https://arxiv.org/html/2603.09797v1#S5), asks to characterize graphs with
\[
|\operatorname{corona}(G)|+|\operatorname{core}(G)|=2\alpha(G)+k.
\]
The display there does not re-define k, which had counted the disjoint cycles in the preceding special R-disjoint setting. The exact broader convention is supplied by [Pastine–Pereyra, arXiv:2603.10316v1, Problem 4.2](https://arxiv.org/html/2603.10316v1#S4), which asks identically with k the maximum cardinality of a set of **vertex-distinct** odd cycles. Their definition before Theorem 3.2 is V(C)≠V(C'), not V(C)∩V(C')=∅. Thus k counts the distinct vertex sets of odd simple cycles. The author's [arXiv:2603.11418v1, §5](https://arxiv.org/html/2603.11418v1#S5) also discusses the weaker all-odd-cycle count bound. The characterization below gives precisely the same equality class for both these possible original readings. It does not address replacing k by the maximum size of a vertex-disjoint odd cycle packing in an arbitrary graph, or prescribing an integer k independently of the graph's cycles. The source's previous R-disjoint class is a sufficient subclass, not the whole answer.

The next-day BAB paper [arXiv:2603.10315v1](https://arxiv.org/html/2603.10315v1#S6) concerns determinant factorization and related bounds involving the combinatorial ker(G); it does not give the requested equality characterization. Pastine–Pereyra proves the upper inequality in Theorem 3.3 and explicitly asks for the equality case in Problem 4.2. The +1 paper studies a prescribed excess of one with no cycle-count requirement; arXiv:2603.11419v1 and 2603.11420v1 study graphs with at most two odd cycles, not the unrestricted problem. Focused searches for exact problem number, cycle-count convention, matching criterion, and public solution trackers found no exact prior all-order result. This is a limited check rather than a novelty guarantee.

## The characterization

For a finite simple graph G write C = core(G) and W = corona(G) minus core(G). Thus W consists of vertices that occur in some but not all maximum independent sets. Let U be the union of the vertex sets of **all** odd simple cycles of G. The empty graph is taken to have a perfect matching.

The desired equality holds if and only if:

1. All odd cycles of G are pairwise vertex-disjoint.
2. Every vertex of every odd cycle is flexible: U is contained in W.
3. The bipartite graph G[W minus U] has a perfect matching (equivalently, each of its connected components has one).

These are independent types of tests: disjointness and flexibility alone do not suffice. For example, a triangle with one private leaf on each triangle vertex has all six vertices flexible and only one odd cycle, but the three leaves left after deleting the triangle have no perfect matching, and the excess is zero.

### Proof

Every core vertex is isolated in G[corona(G)]: if a neighbor occurred in a maximum independent set, that same set would contain the core vertex. Put H=G[W]. Every maximum independent set of G is the union of C and an independent set of H, and conversely the union of C and any independent set of H is independent. Thus α(G)=|C|+α(H), and the excess is exactly
\[
\delta(G):=|\operatorname{corona}(G)|+|\operatorname{core}(G)|-2\alpha(G)
=|V(H)|-2\alpha(H).
\]

Let τ_odd(H) be the minimum cardinality of a vertex set X such that H−X is bipartite. Its larger bipartition side has at least (|V(H)|−|X|)/2 vertices and is independent in H, so
\[
\delta(G)\le \tau_{\rm odd}(H)\le k_{\rm sets}(H)\le
k_{\rm sets}(G)\le k_{\rm total}(G).
\]
Here k_sets counts distinct odd-cycle vertex sets; k_total counts actual undirected simple odd cycles. A hit in one representative vertex set hits every cycle on that set, giving the middle inequality. If two distinct vertex sets of odd cycles in H intersect, choose their common vertex and one vertex for each remaining cycle set; this gives τ_odd(H)<k_sets(H). Consequently, if equality is attained with either count on the right, all odd-cycle vertex sets of G are in H and they are pairwise disjoint. There cannot be two different odd cycles on the same set, either: an edge of one which is not an edge of the other would be a chord of the other, and a chord of an odd cycle splits it into two smaller cycles of opposite parity; the smaller odd cycle overlaps the original vertex set. Thus every odd cycle of G is an actual unique, pairwise disjoint cycle, and conditions 1 and 2 hold.

Assume now 1 and 2. Let r be the number of odd cycles, equal to both counts. If S consists of one vertex from each odd cycle, H−S is bipartite and has order |V(H)|−r. Every independent set of H avoids some such S, since it cannot take the whole vertex set of any odd cycle. Hence
\[
\alpha(H)=\max_S\alpha(H-S).
\]
For a bipartite graph B, König's theorem says α(B)=|V(B)|−ν(B), and thus α(B)≥|V(B)|/2 with equality exactly when B has a perfect matching. Since all H−S have the same order, δ(G)=r exactly when **every** H−S has a perfect matching.

If H−U has a perfect matching, combine it with perfect matchings of the even paths C_i−S for every odd cycle C_i. All vertex sets in this combination are disjoint; hence every H−S has a perfect matching. Conversely, fix any component X of H−U. For each C_i, X has neighbors at at most one vertex of C_i: if it meets two distinct cycle vertices, a simple path between them with internal vertices in X and one of the two C_i arcs make a new odd cycle meeting C_i. The two candidate cycles have opposite parity because C_i is odd. Choose S to delete each of the at most one attachment vertices of X on every C_i, and choose arbitrarily from a cycle without an attachment to X. Then X is a whole component of H−S. A perfect matching of H−S restricts to one on X. Since X was arbitrary, this gives a perfect matching of H−U. This proves 3 is equivalent to equality under 1 and 2, and completes the proof. In the case r=0 the criterion reduces to the familiar bipartite equality, and the same argument applies with S=U=∅.

## A matching-only polynomial recognition algorithm

A block here is a maximal biconnected component, including bridges as two-vertex blocks. In a graph with disjoint odd cycles any nonbipartite block is precisely one odd cycle. To prove this, take an odd cycle inside a nonbipartite block. If it has a chord, that chord creates a smaller odd cycle sharing vertices. If the block contains vertices outside the cycle, one connected component of the block minus the cycle must attach to the cycle at two distinct vertices: otherwise its sole attachment would be a cut vertex of the block. A path through that component together with one of the two cycle arcs produces an overlapping odd cycle. Conversely, if every nonbipartite block is a simple odd cycle and those blocks have disjoint vertex sets, all odd cycles are vertex-disjoint because every cycle is wholly in one block. Thus one DFS block decomposition and bipartiteness tests check condition 1, and locate U, without any cycle enumeration. Graphs failing this test are immediate NO instances.

For graphs passing it, build the **vertex–block incidence forest**, with a node for every graph vertex and every block, adjacent when the vertex belongs to that block. (Including non-cut vertices just attaches leaves to the usual block-cut forest. An isolated graph vertex gives an isolated node.) Use the following two-state messages on each incident pair v,B. They give the best independent size in the designated side of the incidence edge, conditioned on v's status t∈{0,1}. Let F(v→B,t) count the vertex-side optimum including v's contribution, and D(B→v,t) count the block-side optimum excluding v's contribution but requiring compatibility with its status. Then
\[
F(v\to B,t)=t+\sum_{\substack{B'\ni v\\B'\ne B}}D(B'\to v,t).
\]
To compute D(B→v,t), for each u∈V(B) minus {v} there is baseline F(u→B,0) and gain F(u→B,1)−F(u→B,0) if u is selected. The gain is an integer at most 1: dropping u from any independent solution for state 1 gives state 0 with loss just one. Nonpositive gains can be omitted, since selection constraints are independent-set constraints. Let P be the positive-gain vertices other than v, discarding N_B(v) as well when t=1. Each has gain exactly 1, so
\[
D(B\to v,t)=\sum_{u\in V(B)\setminus\{v\}}F(u\to B,0)
+\bigl(|P|-\nu(B[P])\bigr).
\]
Indeed B[P] is bipartite: B is either already bipartite or is an odd cycle with v omitted. The last term is thus precisely its independence number by König's theorem. This is an ordinary maximum bipartite matching query, not a weighted or unrestricted independent-set query.

The two directed message sets can be evaluated by rooting each incidence tree, taking a bottom-up sweep for child-to-parent messages and a top-down sweep for parent-to-child messages. Concatenating independent solutions is valid because different incident branches meet only at the conditioned articulation. At a vertex v, the best sizes of independent sets of its entire connected component with v omitted or taken are
\[
T(v,t)=t+\sum_{B\ni v}D(B\to v,t).
\]
Then v belongs to W exactly when T(v,0)=T(v,1); if T(v,0)<T(v,1) it is in the core, and if T(v,0)>T(v,1) it is outside the corona. Other connected components contribute the same additive optimum to both alternatives. There are O(|V(G)|) incidences and at most two ordinary matching calls per directed block-to-vertex incidence. Finally check U⊆W and a perfect matching in G[W minus U]. This is a polynomial-time decision algorithm for the equality on **all finite simple graphs**, not merely on fixed k or on R-disjoint graphs.

## Relation to two-odd-cycle examples and published wording

Two triangles joined by a single bridge already identify why R-disjointness is not necessary. Their perfect matching precludes all flowers, but they have α=2, empty core, full corona, exactly two odd cycles, and equality 6=2·2+2. They are 2-bicritical: an independent singleton has at least two neighbors, and a size-two independent set takes one vertex from each triangle, so has at least four neighbors. This example is consistent with the detailed odd-linked [Theorem 5.1 of arXiv:2603.11419v1](https://arxiv.org/html/2603.11419v1#S5), whose α/core/corona values imply excess 2. The same paper's printed Corollary 5.3 and Theorem 7.1(1), as repeated in arXiv:2603.11420v1 Theorems 3.4 and 3.13, however give excess 0 for that pattern as written. The two detailed statements therefore conflict; the simple direct computation and the present general characterization do not rely on those corollaries.

## Independent exhaustive replay

The standard-library Python below implements the matching-only test (directed forest messages memoized) and separately enumerates all independent sets and all odd cycles. It compares both cycle-count equality readings and, on odd-cycle-disjoint inputs, also compares the full flexible vertex set with literal optimum-set union/intersection. The complete labeled census through order 6 and 1,250 independent pseudorandom inputs at each of orders 7–9 yielded no mismatches (37,618 graphs including the empty graph, 6,649 equalities). The last optional order 10 in the script may be removed for the exact checkpoint below.

```
PASS 0 1 1
PASS 1 2 2
PASS 2 4 4
PASS 3 12 12
PASS 4 76 57
PASS 5 1100 525
PASS 6 33868 6554
PASS 7 35118 6633
PASS 8 36368 6646
PASS 9 37618 6649
```

```python
from itertools import combinations
from functools import lru_cache
from random import Random

def adjacency(n,edges):
    a=[set() for _ in range(n)]
    for u,v in edges: a[u].add(v); a[v].add(u)
    return a

def bipartite(A,U):
    x={}
    for s in U:
        if s in x: continue
        x[s]=False; q=[s]
        for u in q:
            for v in A[u]&U:
                if v in x:
                    if x[v]==x[u]: return None
                else: x[v]=not x[u]; q.append(v)
    return x

def mu_bip(A,U):
    x=bipartite(A,U)
    assert x is not None
    mt={}
    def aug(v,Z):
        for u in A[v]&U-Z:
            Z.add(u)
            if u not in mt or aug(mt[u],Z): mt[u]=v; return True
        return False
    return sum(aug(v,set()) for v in U if x[v])

def blocks(A):
    n=len(A); pre=[None]*n; low=[None]*n; stack=[]; B=[]; time=0
    def dfs(u,p):
        nonlocal time
        pre[u]=low[u]=time; time+=1
        for v in A[u]:
            if pre[v] is None:
                stack.append((u,v)); dfs(v,u); low[u]=min(low[u],low[v])
                if low[v]>=pre[u]:
                    S=set()
                    while True:
                        e=stack.pop(); S.update(e)
                        if e==(u,v): break
                    B.append(frozenset(S))
            elif v!=p and pre[v]<pre[u]:
                stack.append((u,v)); low[u]=min(low[u],pre[v])
    for u in range(n):
        if pre[u] is None: dfs(u,-1)
    return B

def matching_criterion(A, details=False):
    B=blocks(A); U=set()
    for K in B:
        if bipartite(A,K) is not None: continue
        if any(len(A[v]&K)!=2 for v in K) or U&K:
            return (False,None,None)
        U|=K
    J=[[] for _ in A]
    for k,K in enumerate(B):
        for v in K: J[v].append(k)

    @lru_cache(None)
    def F(v,k,t):
        return t+sum(D(j,v,t) for j in J[v] if j!=k)

    @lru_cache(None)
    def D(k,v,t):
        P=B[k]-{v}; baseline=sum(F(u,k,0) for u in P)
        Q={u for u in P if F(u,k,1)>F(u,k,0) and (not t or u not in A[v])}
        assert all(F(u,k,1)-F(u,k,0)<=1 for u in P)
        return baseline+len(Q)-mu_bip(A,Q)

    W={v for v in range(len(A)) if F(v,-1,0)==F(v,-1,1)}
    K=W-U
    return (U<=W and 2*mu_bip(A,K)==len(K),W,U)

def literal(A):
    n=len(A); allv=(1<<n)-1
    M=[sum(1<<v for v in N) for N in A]
    z=ix=un=0
    for s in range(1<<n):
        k=s.bit_count()
        if k>=z and all(not(s>>v&1 and s&M[v]) for v in range(n)):
            if k>z: ix=un=s; z=k
            else: ix&=s; un|=s
    S=set(); C=set()
    def go(t,P,b):
        u=P[-1]
        if len(P)>=3 and len(P)%2 and t in A[u]:
            S.add(b); C.add(min(tuple(P),tuple([t]+P[:0:-1])))
        for v in A[u]:
            if v>t and not (b>>v&1): go(t,P+[v],b|1<<v)
    for t in range(n): go(t,[t],1<<t)
    excess=ix.bit_count()+un.bit_count()-2*z
    W={v for v in range(n) if (un^ix)>>v&1}
    return (excess==len(S),excess==len(C),W)

if __name__=='__main__':
    a=b=0
    rng=Random(78313)
    for n in range(11):
        E=list(combinations(range(n),2))
        X=range(1<<len(E)) if n<=6 else [rng.getrandbits(len(E)) for _ in range(1250)]
        for m in X:
            A=adjacency(n,[e for j,e in enumerate(E) if m>>j&1])
            c,W,U=matching_criterion(A)
            d,e,Z=literal(A)
            assert c==d==e and (W is None or W==Z), (n,m,c,d,e,W,Z)
            a+=1; b+=c
        print('PASS',n,a,b,flush=True)
```
