# An acyclic structurally submodular system not induced by a submodular order

**Primary source:** [original statement](https://ediss.sub.uni-hamburg.de/bitstream/ediss/9229/1/Dissertation_Christian_Elbracht.pdf).

**Scope:** Thesis Question 5.1.6: explicit 18-element distributive lattice, a nine-element subset, 120 acyclic dependencies, and three exact submodularity inequalities contradicting strict sublevel realizability.

**Replay:** [077-proof-block-1.py](../replay/077-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

Exact source: Christian Elbracht, *Distinguishing and witnessing dense structures in graphs and abstract separation systems*, [Question 5.1.6, printed p. 199](https://ediss.sub.uni-hamburg.de/bitstream/ediss/9229/1/Dissertation_Christian_Elbracht.pdf). The equivalent separation-system question appears in [Elbracht–Kneip–Teegen, arXiv:2103.13162v2, §4](https://arxiv.org/html/2103.13162v2#S4). They ask if a structurally submodular partial lattice with acyclic dependency graph can nevertheless fail to be a sublevel set of a submodular order function. Answer **yes**. This independently found witness is not a sublattice mined from the known Simmons–Bansal–Cheriyan family.

## Witness, exact certificate, and replay

Encode subsets of a six-element set by six-bit integers. Take meet as bitwise &, join as bitwise |, and use:
```
L = [0,4,16,20,21,32,36,38,48,52,53,54,55,56,60,61,62,63]
P = [16,21,32,38,48,53,54,55,56]
```
Equivalently, the ground elements are the six membership patterns in which either exactly one or exactly two of three generators A,B,C are present. Here A=21, B=38, C=56, and L is the sublattice they generate. Write X=A∩C=16 and Y=B∩C=32. Then P consists of A,B,C, X,Y,X∪Y, A∪Y, B∪X, A∪B.

Every pair in L has both corners in L. To see structural submodularity of P, the only unordered distinct pairs in P with join outside P are (21,56), (38,56), (53,56), (54,56), (55,56), with respective meets 16,32,48,48,48 all in P. All other pairs already have join in P.

For acyclicity, arrows from outside to inside P go in one direction only; the remaining arrows can be checked separately. For each x and each witness y in P, let m=x&y and j=x|y: include x→m if x and m have the same membership and j is outside, and x→j if x and j have the same membership and m is outside. There are 18 inner and 21 outer arrows; the within-class adjacency lists are:
```
4: 0,20,36,52,60
16: 48,54
20: 0,52
21: 16,53,55
32: 48,53
36: 0,52
38: 32,54,55
53: 48,55
54: 48,55
55: 48
56: 16,32,48
60: 20,36,52,61,62,63
61: 36,52,63
62: 20,52,63
```
All arrows, including the 81 outside-to-inside arrows, go strictly left to right between these displayed levels:
```
{4}, {60}, {61,62}, {20,36,63}, {0,52}, {21,38,56}, {16,32}, {53,54}, {55}, {48}.
```

Now apply submodularity to the pairs
```
(21,38) → (4,55)
(4,56)  → (0,60)
(55,60) → (52,63)
```
where the right side is the pair of corners. Summing cancels all intermediate values and gives
`f(21)+f(38)+f(56) ≥ f(0)+f(52)+f(63)`.
All three arguments on the left are in P, all three on the right are outside P. For a strict sublevel set f(·)<k the left is strictly below 3k, the right at least 3k, a contradiction. The same contradiction holds for a weak sublevel set. The argument works for arbitrary real-valued submodular functions, hence also for nonnegative ones.

The following self-contained integer replay reproduces every logical condition:
```python
from itertools import product
L = set([0,4,16,20,21,32,36,38,48,52,53,54,55,56,60,61,62,63])
P = set([16,21,32,38,48,53,54,55,56])
level = {x:i for i,S in enumerate([
    (4,), (60,), (61,62), (20,36,63), (0,52), (21,38,56),
    (16,32), (53,54), (55,), (48,)
]) for x in S}
assert set(level) == L and P <= L
E = set(product(L-P,P))
for x,y in product(L,L):
    m,j=x&y,x|y
    assert m in L and j in L
    if x in P and y in P:
        assert m in P or j in P
    if y in P:
        for u,v in [(m,j),(j,m)]:
            if (x in P)==(u in P) and v not in P:
                E.add((x,u))
assert len(E)==120 and sum(x in P for x,y in E)==18
assert all(level[x]<level[y] for x,y in E)
score={x:0 for x in L}
for a,b in [(21,38),(4,56),(55,60)]:
    score[a]+=1; score[b]+=1
    score[a&b]-=1; score[a|b]-=1
assert set(x for x in L if score[x]>0)=={21,38,56}<=P
assert set(x for x in L if score[x]<0)=={0,52,63}<=L-P
assert all(abs(v)<=1 for v in score.values())
```

## Separation-system variants and prior art

Elbracht proves that Q5.1.5 and Q5.1.6 are equivalent: for a lattice L, put an order-reversed copy strictly above L and exchange the two copies by involution. Taking both copies of P yields a structurally submodular involution-invariant subsystem. Any same-side dependency within P or within its complement comes from one copy, so full dependency remains acyclic; any order function would restrict to L, which is impossible here. This answers both questions via the same witness and is one result, not two.

Closest prior: [Simmons–Bansal–Cheriyan, arXiv:2601.00140, Example 1 and Proposition 8](https://arxiv.org/html/2601.00140) have a 15-set pliable family in the Boolean lattice on eight points which is not a strict sublevel set of a *symmetric* submodular function, through pairwise set-difference inequalities. They do not mention the dependency digraph or arbitrary realization for its complemented family. As an additional independent verification, taking their example, closing under complements and adding the two extreme sets yields a different, prior-derived Q5.1.6 witness (32 selected vertices among 256), with exact acyclicity. It is not needed for the 18-element proof above. The 18-element witness instead uses ordinary meet-and-join sorting on three subset generators, with no complement sectors, and has a nonsymmetric P. Searches using the exact question in all numbers (paper §4; two theses §5.1 and §8.3), the three authors, and Diderot did not find an exact prior answer. No claim of globally smallest lattice is made.

For replay of the prior-derived comparison only: the published 15 masks are [8,16,32,48,64,68,80,128,136,160,170,176,192,204,240] on the eight-point cube. Form P from these masks, their complements 255 xor mask, and 0,255, using the entire lattice masks 0 through 255. The acyclicity checker above adapts by replacing the fixed-level test with repeatedly removing all current indegree-zero vertices. The six pairs giving a telescope are (15,68)→(4,79), (34,79)→(2,111), (51,170)→(34,187), (85,204)→(68,221), (176,221)→(144,253), (187,240)→(176,251). The six inputs that survive cancellation are members (15,51,85,170,204,240); the six surviving outputs are exterior (2,4,111,144,251,253). This comparison is not an additional discovery count.
