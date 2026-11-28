# Greedy burning of combs can be suboptimal

**Primary source:** [original statement](https://arxiv.org/html/2603.00304v1).

**Scope:** Conj. 2: the comb C_(4,24) has burning number 9, but all four designated GreedyComb starts first succeed at 10.

**Replay:** [002-verify-burning.py](../replay/002-verify-burning.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

John Peca-Medlin, [Burning rooted graph products, arXiv:2603.00304v1](https://arxiv.org/html/2603.00304v1), §3.3.1 Conjecture 2: for n≤m, the burning number of C_{n,m} equals the best completion time of GreedyComb over initial spine indices S=1,…,n. In §2, Algorithms 1–2 define GreedyComb and its greedy completion. C_{n,m} has n teeth, each a path of m vertices including its root on the P_n spine. This is distinct from the paper's theorem that the Burning Number Conjecture holds for combs.

**Counterexample:** `b(C_{4,24})=9`, but all four prescribed greedy choices have their first success at `T=10`. This witness is not claimed to be minimal. It uses a genuinely tooth-dominant graph, so does not depend on the source's typographical index transposition in Algorithm 1 or on path/diagonal special cases.

## Exact burning number is 9

Index a vertex (i,h) by tooth i=1,…,4 and depth h=0,…,23 from its spine root. Within one tooth distances are |h−h'|; across teeth they are h+|i−j|+h'. Use the following centers in successive rounds (a round-t fire has final radius 9−t):

```
t   center    r   residual interval burned on its own tooth
1   (2, 0)    8   initial prefixes on all teeth, lengths (8,9,8,7)
2   (2,16)    7   9..23
3   (4,13)    6   7..19
4   (1,13)    5   8..18
5   (3,12)    4   8..16
6   (3,20)    3   17..23
7   (1,21)    2   19..23
8   (4,21)    1   20..22
9   (4,23)    0   23
```

The nine balls partition all 96 vertices. In particular no later center is within the *final* radius of an earlier fire, hence certainly no later center is already burned when ignited.

For the lower bound, the following general estimate applies to any cover by one ball of each radius 0 through T−1 on a comb with n≥2 teeth. Define `E=max(0,max(r−d))` over the balls, where d is a center's depth. Count first the portions of the balls on their own teeth. Their total cardinality is at most `sum(2r+1)=T²`; if E>0, the maximizing ball loses at least E from the interval's nominal length because it crosses depth zero, so the total is at most T²−E. Every contribution of one ball to another tooth is confined to depths 0 through E−1, as the cross-tooth path costs at least one spine edge. On the tooth of a ball attaining E these vertices are already inside its own-tooth interval. Thus cross-tooth additions contribute at most (n−1)E new vertices. If E=0 there are no such additions. The union has size at most
`T²+(n−2)E≤T²+(n−2)(T−1)`.
For n=4 and T≤8 this is at most 78, less than 96. Therefore b=9.

## All greedy starts fail at 9 and succeed at 10

When T≥4 the first spine fire at S covers the whole spine and leaves a path on each tooth, with length `max(0,24−T+|i−S|)`. The subsequent algorithm picks a longest residual segment and shortens it by `min(length,2r+1)` for successively decreasing radii r=T−2,…,0. This is exactly Algorithm 2: place the fire r steps from the head if possible, otherwise at the leaf. The update on the sorted multiset is independent of all tie choices.

Here are the sorted remaining lengths at T=9, with two starting positions sufficient by reflection (S=4 reflects 1, S=3 reflects 2):

```
subtract    S=1             S=2
   —        18 17 16 15     17 16 16 15
  15        17 16 15  3     16 16 15  2
  13        16 15  4  3     16 15  3  2
  11        15  5  4  3     15  5  3  2
   9         6  5  4  3      6  5  3  2
   7         5  4  3  0      5  3  2  0
   5         4  3  0  0      3  2  0  0
   3         3  1  0  0      2  0  0  0
   1         2  1  0  0      1  0  0  0
```

The subsequent fire balls also cannot reach a different tooth: a fire placed r steps below the start of a residual path has depth >r (all residual paths start below the spine); one placed at the leaf has depth 23>r. At T≤8 no possible coverage succeeds by the preceding lower bound. At T=10 from S=1, the starting multiset (17,16,15,14) becomes (16,15,14,0), then (15,14,1,0), (14,2,1,0), (3,2,1,0), (2,1,0,0), (1,0,0,0), and (0,0,0,0), using capacities 17,15,13,11,9,7,5. From S=2 it starts (16,15,15,14) and becomes (15,15,14,0), (15,14,0,0), (14,2,0,0), (3,2,0,0), (2,0,0,0), and (0,0,0,0), using capacities 17,15,13,11,9,7. Both reflections also succeed. Thus all four T_greedy^(S) equal 10. Notably the non-greedy optimal sequence uses the same spine-first reduction; the defect is entirely in choosing a longest remaining tooth every time.

## Executed machine-independent verifier

```python
from itertools import combinations

n,m,T=4,24,9
V={(i,h) for i in range(1,n+1) for h in range(m)}
C=[(2,0),(2,16),(4,13),(1,13),(3,12),(3,20),(1,21),(4,21),(4,23)]

def distance(x,y):
    i,h=x
    j,k=y
    return abs(h-k) if i==j else h+abs(i-j)+k

balls=[{v for v in V if distance(c,v)<=T-i}
       for i,c in enumerate(C,1)]
assert set.union(*balls)==V
assert sum(map(len,balls))==len(V)==96
assert all(distance(C[i],C[j])>=j-i
           for i,j in combinations(range(T),2))

def greedy(T,S):
    d=sorted((max(0,m-T+abs(i-S)) for i in range(1,n+1)),reverse=True)
    for r in range(T-2,-1,-1):
        d[0]=max(0,d[0]-(2*r+1))
        d.sort(reverse=True)
    return tuple(d)

assert [greedy(9,S) for S in range(1,5)]==[
    (2,1,0,0),(1,0,0,0),(1,0,0,0),(2,1,0,0)]
assert [greedy(10,S) for S in range(1,5)]==[(0,0,0,0)]*4
assert 8**2+(n-2)*(8-1)<len(V)
print("96 vertices; b=9; all four greedy starts need 10 rounds")

```

Result: `96 vertices; b=9; all four greedy starts need 10 rounds`. The graph-distance test independently verifies the listed centers and ignition times. The table is a hand-checkable complete certificate.

## Prior art, caveats, next steps

Searched `"Burning rooted graph products" "Conjecture 2" counterexample greedy 24 comb`, `"2603.00304" "counterexample" "GreedyComb" 24`, and `Peca-Medlin graph burning greedy comb counterexample smallest tooth dominant`. No published refutation of this exact conjecture appeared in those search results; arXiv still presented v1 (February 27, 2026) with the open statement. The September SSRN listing (abstract 7506260) describes the tooth-dominant optimum as conjectured; its full text returned 403, so its possible revisions were not checked. This is a limited status check, not a priority guarantee. No posting or author contact was made. Next move, if asked, is to have another reader or the author verify the short trace and check any newer journal/SSRN version before claiming novelty.
