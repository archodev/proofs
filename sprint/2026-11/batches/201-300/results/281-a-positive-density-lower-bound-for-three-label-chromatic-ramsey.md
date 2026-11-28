# A positive-density lower bound for three-label chromatic Ramsey families

**Source:** [Original problem](https://mathoverflow.net/questions/513991/color-a-complete-graph-with-functions-on-vertices-and-edges).

**Proved for j=3 and every k, not for all j.** Source Fabius Wiesner, “Color a complete graph with functions on vertices and edges,” MathOverflow 513991 (Aug. 6, 2026), https://mathoverflow.net/questions/513991/color-a-complete-graph-with-functions-on-vertices-and-edges; in the linked Will Sawin MathOverflow question https://mathoverflow.net/questions/513849/ramsey-numbers-when-each-color-has-small-chromatic-number, the same author states the numerical lower bound F(j,k)≥∑_{i≤j}S(k+1,i). Here F(j,k) is the maximum order of a complete graph with a k-edge-coloring in which each color subgraph is triangle-free and admits its own proper j-vertex-coloring. The source’s indexed example clarifies the per-edge-color meaning; one global proper coloring for all edges is not intended. No constraint in the main statement requires vertex labels to equal the word's original digits. All vertices in W_j(k) can therefore be identified with any set of the same cardinality.

**Priority.** Fabian Arévalo’s directly relevant https://fabianarevalo.com/chromatic-ramsey explicitly lists Wiesner’s all-k j=3 conjecture as open in Section 6 and gives only a polynomial-loss bound for fixed j and finite confirmations at k=3,4,5,6. The same note reports F(3,3)=14, F(3,4)=41, F(4,3)=16, and warns that “no circulant witness” is not “no witness.” Its claim that the guess is “wrong for four” considers equality at (4,3), whereas Wiesner only predicts a lower bound, so F(4,3)=16≥15 is consistent. Direct text and cross-indexed priority searches for the all-k half-density, multiplicative central-third condition, and 3-colorable Schur construction found no earlier exact proof of this chromatic refinement. The classical Schur bound yields triangle-free colorings of this order, but the required extra ingredient here is the explicit proper 3-coloring for every color graph. The OpenAI “Ten Advances” chapter 9 https://cdn.openai.com/pdf/ten-proofs-oai.pdf gives strong asymptotic lower bounds for ordinary multicolor triangle Ramsey and an increasing-label palette recursion; it does not supply this fixed-three-label density. The full j≥4 Wiesner conjecture remains open in this note. Sawin’s separate question asks whether density tends to zero for *some* fixed j, not specifically three; our result excludes j=3 but does not settle his existential question.

## The central-third construction

For k≥1 put N=(3^k+1)/2=|W_3(k)|. (For k=0 the graph is one point and trivial.) Identify the vertex set with Z/NZ. Write [a]_N for the least nonnegative residue. For each i=0,…,k−1 form the graph H_i whose edges xy satisfy
  N/3 < [3^i(x−y)]_N < 2N/3 .
This is independent of the orientation of xy and gives a simple graph. It is triangle-free: place vertices at 3^i x mod N on a circle of circumference N (multiplication by 3 is invertible mod N). If three points formed a triangle then each of the three consecutive clockwise gaps would be >N/3; their sum is N, a contradiction. It has a proper 3-coloring
  v_i(x)=floor(3[3^i x]_N/N) ∈ {0,1,2},
because two points in the same third-arc have circular distance strictly less than N/3, incompatible with the edge condition.

To check covering, take d=[x−y]_N∈{1,…,N−1}. As 3^k=2N−1,
  floor(3^k d/N)=floor(2d−d/N)=2d−1.
Thus the first k ternary digits of d/N, interpreted as a k-digit integer allowing leading zeros, represent the odd integer 2d−1. Since 3 is odd, an odd ternary integer necessarily has a digit 1. A digit 1 at position i+1 means the fractional part of 3^i d/N is in [1/3,2/3). Equalities with either endpoint are impossible because 3∤N. Thus xy belongs to H_i for at least one i. Assign the edge its least such i. Its color-i graph is a subgraph of H_i and inherits its triangle-free and properly 3-colorable properties. This proves the entire three-label case with explicit functions on W_3(k) via a lexicographic-rank bijection, in particular F(3,k)≥(3^k+1)/2 for every k.

The known bound F(3,k+1)≤3F(3,k) follows by taking an independent color class of a proper 3-coloring for the last edge color; it also shows that F(3,k)/3^k is nonincreasing. Hence its limit exists and is at least 1/2. The known exact F(3,4)=41 gives an upper bound of 41/81 for that limit, not equality.

## Supplementary exact checks and limits of scope

I independently decoded Wesley’s public 115 weak-isomorphism classes https://mathweb.ucsd.edu/~wjwesley/r333_14.mc (dataset description https://mathweb.ucsd.edu/~wjwesley/combdata.html). Among them 7,7,10,91 have respectively 0,1,2,3 vertex-3-colorable color graphs, using exact coloring backtracking. Neither of the two exhaustively known K15 classes admits a vertex 3-coloring even for one color graph: https://mathweb.ucsd.edu/~wjwesley/r333_15.mc. Thus F(3,3)=14, already independently reported by Arévalo. For data replay, the first two characters are |V|+63 and color-count+63; thereafter each character minus 63 gives three two-bit edge colors high to low, ordered by j from 1 to n−1, then i from 0 to j−1. Ignore zero padding after binom(n,2) edges. For each desired color, recursively assign vertex colors in first-appearance order, pruning equal labels on its edges. The second K14 entry yields proper colorings given by the strings 01111020210202, 00101221220110, 00012120012121, respectively; the explicit central-third construction above is simpler and needs no data.

Arévalo’s K42 upper bound shows why an actual K41 witness is enough at (j,k)=(3,4), and the above gives it analytically. The inherited lex growth-sequence *coordinate* labels, if forced, fail trivially for j≥3,k≥2 because a line varying one digit may contain three values, forcing a monochromatic triangle in that coordinate; this is not a refutation of the intended per-color-label problem. For j≥5,k=4 the proposed K52 would improve the ordinary lower bound on R(3,3,3,3), whose exact value is unsettled. A currently known bound or lack of a circulant is not a disproof.

## An explicit natural coloring on Arévalo’s parity cube
The construction actually yields the specific natural-label cube Arévalo leaves open, not merely a set of the right cardinality. Translate every circle vertex by half a step: put t_x=(x+1/2)/N=(2x+1)/(3^k+1). Use the same edge rule on the circle because t_x−t_y=(x−y)/N. Set the color-i vertex label to the (i+1)st ternary digit of t_x, equivalently floor(3{3^i t_x}); this is the same valid third-arc coloring. Because floor(3^k t_x)=2x, the tuple of labels ranges exactly over all length-k ternary words having an even number of occurrences of the digit 1, equivalently even ternary integer. Relabel 1↔2 to get the exact parity set E_k used in Arévalo. For natural parity-word endpoints u,v, express their base-three integer values A(u),A(v). A completely local arithmetic rule is to assign the edge the first position of a 1 in the length-k ternary expansion of |A(u)−A(v)|−1; such a digit exists because that integer is odd. The correct color-i vertex coloring is simply coordinate i of the given parity word.

As a minor scope clarification, the independently posed full all-j conjecture is only nontrivial for j≥4,k≥4 after the present result. For k≤2 the usual K2 and K5 examples suffice. At k=3 and j≥4, the classical Greenwood–Gleason Cayley K16 construction partitions the nonzero differences of (F₂)^4 into three sets of size five. Any five nonzero vectors leave some two-dimensional subspace disjoint from them: the 35 two-dimensional subspaces each contain three nonzero vectors, and each given nonzero vector belongs to seven, so the five vectors give 35 incidences but at least one subspace contains two of them. Its avoided subspace's four cosets give a proper four-coloring of the corresponding Cayley color graph. Restrict to |W_j(3)|≤15 vertices. This finite case is known, not a further campaign result.

## Exact optimum within the circular-chromatic subclass
There is also an exact upper bound for the class our construction uses. Suppose each color graph admits a circle map (possibly collapsing nonadjacent vertices) so that every edge of that color has shortest circular distance strictly greater than 1/3 on a unit-circumference circle. Equivalently for finite graphs this is circular chromatic number <3. Let M_k be the greatest possible complete-graph size with k such classes. Take epsilon>0 small enough that all color-k edge distances are greater than 1/3+epsilon, and the latter length is <1/2. An arc of length 1/3+epsilon in the color-k circle cannot contain a pair assigned to color k; therefore its vertices form a complete graph of the same type with k−1 colors and number ≤M_(k−1). Averaging over uniformly translated arcs gives (1/3+epsilon)n≤M_(k−1), hence the integer bound n≤3M_(k−1)−1. Starting at M_0=1 gives M_k≤(3^k+1)/2, attained above. This geometric optimality does not claim an unrestricted upper bound for all 3-colorable graphs. Related nested floor bounds for fraction-graph products appear in the Shannon-capacity literature; not a separate novelty claim here.

A concrete next obstruction if aiming to improve the construction instead: on N'=(3^k+3)/2=3N_(k−1) equally spaced points the same k circle tests cover every edge except disjoint arithmetic triples x,x+N'/3,x+2N'/3. Indeed floor(3^k d/N')=2d−ceil(3d/N'); if d/N' is outside the closed middle third the floor is odd, and if inside the open middle third coordinate zero covers it. Exact boundary fractions 1/3 and 2/3 multiply to zero thereafter. This does not yield an unrestricted improvement or exclusion.

Exact independent arithmetic replay of the explicit rule passed k=1,…,8 (orders 2,5,14,41,122,365,1094,3281), checking symmetry, proper 3-labels for every edge, and all modular Schur triples for monochromatic triangles. A minimal portable version is:
```python
for k in range(1, 7):
    N = (3**k+1)//2
    p = [3**i for i in range(k)]
    c = [-1] + [next(i for i,a in enumerate(p)
                      if N < 3*((a*d)%N) < 2*N)
                 for d in range(1,N)]
    for d in range(1,N):
        assert c[d] == c[N-d]
        a = p[c[d]]
        lab = lambda x: (3*(a*(2*x+1)%(2*N)))//(2*N)
        assert all(lab(x) != lab((x+d)%N) for x in range(N))
    for a in range(1,N):
        for b in range(1,N):
            d = (a+b)%N
            assert not d or len({c[a],c[b],c[d]}) > 1
```
