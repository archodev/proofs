# A counterexample to the general isolation-game bound

**Primary source:** [original statement](https://arxiv.org/html/2409.14180).

**Scope:** Conj. 5.1 / original Conj. 3.3: disconnected K2-component-free 21-vertex graph gives Staller-start 10 versus bound 9; does not refute the Dominator-start or connected variants.

**Replay:** [088-check-game.py](../replay/088-check-game.py), [088-cross-check-game.py](../replay/088-cross-check-game.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: exactly refuted by 21 vertices, Staller-start.** Take G as the disjoint union of a six-cycle, the 7-vertex path, and the 8-vertex tree with one central vertex and three pendant arms of lengths 3, 3, 1. There is no K2 component. Exhaustive exact minimax establishes (D,S)=(9,10). Hence the Staller-start value strictly exceeds ceil(3·21/7)=9, disproving the conjunction in both the original Conjecture 3.3 and the quoted Conjecture 5.1. This example does not refute the D-start version on its own, the connected-only version, or neighboring conjectures limited to a tree or to minimum degree at least two.

The unique optimal Staller opening is the leaf of the length-one arm (vertex 20 below), giving total 10; all other openings give total 8. After Staller selects it, each of the 20 legal Dominator replies leaves a Staller-turn game of length exactly 8, certifying the lower bound 10 without reliance on picking particular minimizer replies. Number of cached bitmask/turn states for these combined assertions: 6,272. A second implementation using surviving nonisolated vertices rather than active edges independently returns (9,10).

Reproducible full counterexample and evaluator (Python 3, no dependencies):

```python
from functools import lru_cache

# C6 at 0..5, P7 at 6..12, spider at 13..20, short leaf 20.
C=[(v,(v+1)%6) for v in range(6)]
P=[(v,v+1) for v in range(6,12)]
T=[(13,14),(14,15),(15,16),(13,17),(17,18),(18,19),(13,20)]
E=C+P+T
n=21
N=[{v} for v in range(n)]
for u,v in E:
    N[u].add(v)
    N[v].add(u)
H=tuple(sum(1 << j for j,(u,v) in enumerate(E) if u in Ns or v in Ns)
        for Ns in N)
X=(1<<len(E))-1

@lru_cache(None)
def game(edges, staller_turn):
    if not edges: return 0
    next_edges={edges & ~h for h in H if edges & h}
    values=(game(Y, not staller_turn) for Y in next_edges)
    return 1+(max(values) if staller_turn else min(values))

print('n, D, S:',n,game(X,False),game(X,True))
print('S first moves: ',[1+game(X&~h,False) for h in H])
Z = X & ~H[20]
print('D replies to S20 (vertex, subsequent S value):',
      [(v,game(Z&~h,True)) for v,h in enumerate(H) if Z&h])
print('memo:',game.cache_info())
assert (game(X,False),game(X,True))==(9,10)
assert game(Z,False)==9
```

**Why this is a proof.** An edge survives precisely if both endpoints avoid the union of closed neighborhoods of played vertices. A vertex move is legal precisely if its original closed neighborhood contains an endpoint of a surviving edge. Thus the precomputed mask H[v] removes precisely the right surviving edges. Both recurrences look at every legal move, including those on already dominated vertices, and the recursive size strictly decreases. Induction on number of surviving edges proves the returned integer equals perfect-play length. The graph and checked inequalities can be read directly from the code.

Priority screen: original https://arxiv.org/html/2409.14180 (published https://doi.org/10.1007/s00373-026-03030-y) and the 2507.08503 v3 paper both pose the identical both-starters conjecture. Focused searches for the conjecture with Staller, 21 vertices, and the cycle/path/spider combination, as well as the exact-title Diderot/MathDB searches, did not locate an earlier published refutation. This is a scoped search, not an absolute priority claim.

Below is separately labeled related partial, retained for context; its statement of no counterexample was superseded by the result above.

Exact target and prior: §5 of https://arxiv.org/html/2507.08503v3#S5 says both starters' optimal lengths are at most ceil(3|V|/7) in any finite simple graph without a K2 component, not necessarily connected. The same conjecture appeared directly in Brešar–Dravec–Johnston–Kuenzel–Rall, Conj. 3.3, https://arxiv.org/html/2409.14180 / https://doi.org/10.1007/s00373-026-03030-y . Focused title/exact fraction and Diderot/MathDB searches did not find a resolution. Known sharp two pendant paths/triangles attached to each vertex consume seven vertices per gadget. The reported 1/2 equality classification in the 2507 paper's Theorems 3.1 and 3.2 is for connected graphs. Every connected counterexample therefore has order at least 21: for n≤20, the integer 1/2 bound only permits exceeding ceil(3n/7) if n is even and the game reaches n/2; all equality cases have order ≤8, at which the conjectured ceiling already permits equality.

## Replayable exact state model

Let S be the edge set still incident only to undominated vertices. For each original vertex v, fix H_v, the edges having an endpoint in original N[v]. A legal move is any v with S∩H_v nonempty, and it changes S to S minus H_v. In particular a previously dominated vertex can remain legal; already played vertices automatically have no surviving edge in H_v. Isolated vertices in the current undominated set never influence any future legal move except as original vertices still allowed to be played if their original closed neighborhood hits an active edge. The recurrence is D(∅)=S(∅)=0 and, otherwise, D(X)=1+min_v S(X\H_v), S(X)=1+max_v D(X\H_v), with each min/max only over legal moves. For a disjoint union, each move changes precisely one component's edge state.

A *signature* of an edge state is the sorted set of its child signatures, with signature 0 for the empty state. Identical signatures are interchangeable in any disjoint sum; induct immediately on the total number of remaining possible moves, since they provide the same list of replacement signature states. Enumerating all connected labeled simple graphs with 3–6 vertices, computing their initial signatures and minimizing order within each signature gives precisely the following (the integer naming here is a canonical convention from the included replay in ascending edge-mask order).

| Signature | Legal successors | Least initial order |
|---|---|---|
| 1 | {0} | 3 |
| 2 | {0,1} | 4 |
| 3 | {0,1,2} | 5 |
| 4 | {1} | 5 |
| 5 | {0,2} | 6 |
| 6 | {1,2,3} | 6 |
| 7 | {1,2} | 6 |
| 8 | {2} | 6 |

## Exact strategy for all components of orders 1, 3–7

Ignore isolated vertices; forbid K2 components as in the conjecture. Use letters A and C for still untouched initial components of signatures 2 and 8, and denote their starting counts by a and c.

An initial signature 1 component costs one move (a coin), and signature 4 costs exactly two moves whatever the interleaving. Initial types 3,5,6,7 cost at most two moves by this protocol: if D starts it, he changes it to a coin or zero; if S starts it, its successor is either zero or a type from {1,2,3} which D can clear immediately in one move. Commit to that immediate response when needed. A component of order 7 need cost at most three: if D makes its first local move he can mark at least 3 vertices; at most 4 active endpoints remain. If his second local move comes before any local S response, he can mark at least 2 (so at most 2 remain); if S plays in that component first, at most 3 endpoints remain and one D response finishes it. If S makes the first local move, at least 2 vertices are marked; D responds immediately with a move leaving at most 2 endpoints: among 3–5 active endpoints a nontrivial component of order at least 3 allows a move marking at least 3, and otherwise there are at most 4 endpoints in disjoint edges and a move marks at least 2. If S finishes an order-7 component on any turn, no response in it is needed. If its subsequent local state is a single edge, any play in it finishes it. These local response obligations arise only when S has just moved in that component, so never conflict.

If S opens a fresh C, D immediately clears its signature-2 successor, so that C costs two moves. D never opens a fresh C while any non-C component has a move; apart from the immediate obligations above, he can always move in one of the other active components whenever there is one, choosing fresh A first whenever such an A exists. Every S opening of a fresh A except possibly the last such opening is immediately followed by a D opening of another fresh A (if any remain). D resolves his fresh A with one move; an S-opened A costs at most two, since its only nonempty successor is the coin signature 1. Thus the total over A is at most a+ceil(a/2).

In the last phase with only fresh C components (no opened C left from earlier stages), if D moves first he opens one C and completes it at his next move, unless already complete. If S moves elsewhere in the interim, she has to open another fresh C. In that case both have signature 2; D closes the one S opened and can leave the original as a single charged exception. To make the last-phase accounting fully precise, an equivalent dedicated strategy is: never open a fresh C while there is a nonfresh C; close a nonfresh C whenever possible, prioritizing signature 2 to zero. From the initial D opening, at most that one C ever costs three moves: every C newly opened by S is immediately cleared on the next D move (if the previously D-opened C remains, D prioritizes the S-opened C). If S moves in the old open C instead, D clears that C if necessary; if she finishes it, D may be forced to open a new C, but the finished old C then cost only two, not three. Once any D-opened C costs three (its second move is a slowdown to a coin and D finishes it), the next play is S on an untouched C, with D closing immediately; hence at most one C total costs three. The same follows with S opening the first C. Thus C cost at most 2c+1_{c>0}.

The fixed budget B for all other components is an integer and is at most 3(n−4a−6c)/7, using the minimal orders above and the exact 3/7 cost for order 7. The claimed ceiling follows because
a+ceil(a/2)+2c+1_{c>0} − (12a+18c)/7 = 1_{a odd}/2 + 1_{c>0} − 3a/14 − 4c/7 < 1
in all cases: if c=0 this is immediate, and if c≥1 the putative maximum is at c=1 and a in {0,1}, giving 3/7 and 5/7 respectively. Since the game-length bound is an integer, being strictly less than 1 above 3n/7 implies at most ceil(3n/7).

## Short classification replay

```python
from functools import lru_cache
from itertools import combinations

names = {(): 0}
min_n = {}
for n in range(3, 7):
    base = list(combinations(range(n), 2))
    for mask in range(1, 1 << len(base)):
        E = [edge for i, edge in enumerate(base) if mask >> i & 1]
        nbr = [1 << v for v in range(n)]
        for u,v in E:
            nbr[u] |= 1 << v
            nbr[v] |= 1 << u
        seen = 1
        while True:
            new = seen
            for v in range(n):
                if seen >> v & 1:
                    new |= nbr[v]
            if new == seen:
                break
            seen = new
        if seen != (1 << n)-1:
            continue
        hit = [sum(1 << j for j,(u,v) in enumerate(E)
                   if nbr[w] & ((1 << u) | (1 << v))) for w in range(n)]
        @lru_cache(None)
        def signature(X):
            opt = tuple(sorted({signature(X & ~h) for h in hit if X & h}))
            return names.setdefault(opt, len(names))
        t = signature((1 << len(E))-1)
        min_n.setdefault(t, n)
assert names == {():0, (0,):1, (0,1):2, (0,1,2):3,
                 (1,):4, (0,2):5, (1,2,3):6, (1,2):7, (2,):8}
assert min_n == {1:3,2:4,3:5,4:5,5:6,6:6,7:6,8:6}
```
