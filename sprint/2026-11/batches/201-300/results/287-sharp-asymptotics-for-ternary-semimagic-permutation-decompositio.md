# Sharp asymptotics for ternary semimagic permutation decompositions

**Source:** [Original problem](https://mathoverflow.net/questions/462981/open-problems-which-might-benefit-from-computational-experiments).

**Solved affirmatively.** Every \(n\times n\) matrix over \(\mathbb F_3\) with all row and column sums equal is a linear combination of at most \(\lceil3n/2\rceil\) permutation matrices. The proof uses integral rounding of a fractional signed lift for all \(n\ne4\), plus a small, complete 59,049-state exact replay for \(n=4\). In fact the asymptotically sharp upper estimate is \(4n/3+O(1)\).

Source: third explicit question in [Gerry Myerson's answer to MO 462981](https://mathoverflow.net/questions/462981/open-problems-which-might-benefit-from-computational-experiments), posted August 11, 2025. The first and second questions, over ordinary integers and concerning length 10 or \(\beta(2A)\), have separate answers in comments/linked [MO 503690](https://mathoverflow.net/questions/503690/on-expressing-a-semi-magic-square-as-a-linear-combination-of-permutation-matrices); they are not part of this result. Exact title/author/phrase and signed-regular-matrix searches found no prior proof of the third ternary bound, and the original comments did not address it.

## From signed lifts to permutation length

If an integer lift \(L\equiv A\bmod3\) has common signed line sum \(s\in\{0,1\}\), and maximum line absolute sum \(M\), its positive and negative parts \(B^+,B^-\) have respective degrees \(b^+_v,b^-_v\) at each row or column \(v\), with \(b^+_v-b^-_v=s\). Let \(q=\max_v b^-_v\), \(p=q+s\). The required deficits \(p-b^+_v,q-b^-_v\) coincide at each line, and have equal totals on rows and columns. Use any nonnegative integral transportation matrix \(H\) with these margins (greedily join remaining row and column deficits), so \(B^++H\) and \(B^-+H\) are regular of degrees \(p,q\). Each is a sum of that many permutation matrices, by splitting the corresponding regular bipartite multigraph into perfect matchings using Hall's theorem. Their difference is \(L\), and the number of terms is \(p+q=M\). Zero or repeated coefficients after reducing mod 3 can only make the length shorter.

## Directed rounding

Initially write each residue as \(+1,0,-1\). A nonzero cell can be flipped to its other small representative: \(+1\to-2\) or \(-1\to+2\). A designated zero cell may be lifted to \(+3\). Encode each choice (“flip”) by a capacity-1 arc from its row to its column for \(+1\to-2\), and in the reverse direction for \(-1\to+2\) or \(0\to+3\). If the raw signed sum of a line is \(d\) and its intended lifted sum is \(s\), prescribe divergence \((d-s)/3\) at a row and its negative at a column. This quantity is integral.

A fractional assignment realizing the exact divergences can be rounded to an integral one **while rounding both the incoming and outgoing totals separately to their floor or ceiling**. Indeed split each line vertex into an input node, a central node, and an output node; actual arcs run output-to-input. Use an arc input-to-center and one center-to-output, each with lower/upper bounds equal to the floor/ceiling of its respective fractional total. Prescribe divergence only at the centers and zero elsewhere. The fractional assignment is feasible, and the standard integral flow theorem with integral arc bounds and vertex demands gives an integral assignment. This can also be seen by subtracting lower bounds and appending a source and sink; integral max flow saturates the same total demand as the fractional flow. The signed row/column equations hold exactly for the integral lift.

### Common residue 0

Allow no zero flips, and give every nonzero arc fractional value \(1/3\). The lift has expected entry 0 and hence expected line sum 0. For a line with \(a\) positives and \(b\) negatives and \(\ell=a+b\), the absolute sum after rounding is at most
\[
\ell+\lceil a/3\rceil+\lceil b/3\rceil
=2\lceil2\ell/3\rceil,
\]
using \(a-b\equiv0\bmod3\). To verify the equality, the possibilities \(\ell=3m,3m+1,3m+2\) give \(4m,4m+2,4m+4\), respectively. The resulting length bound \(g(n)=2\lceil2n/3\rceil\) is at most \(\lceil3n/2\rceil\) for all \(n\ge3\): for \(n\ge8\) use \(g(n)\le4n/3+4/3\), and the five smaller values \(n=3,\ldots,7\) are \(4,6,8,8,10\).

### Common residue nonzero

Negate \(A\) if necessary so its common residue is 1, and seek \(s=1\). Pick a permutation matrix \(P\) all of whose chosen zero entries, if any, lie on both a row and a column having at least two zeros. Such a choice exists by Hall: allow all nonzero cells and also zeros whose row and column each have at least two zeros. A Hall obstruction is a nonempty all-forbidden rectangle \(S\times T\) of rows and columns with \(|S|+|T|>n\). Every forbidden position is zero, and each pair in \(S\times T\) has at least one line with at most one zero. Hence either all rows of \(S\) have at most one zero or all columns of \(T\) do. In the first case \(|T|\le1\) and the strict sum forces \(|S|=n,|T|=1\), a completely zero column; the second similarly gives a completely zero row. Neither is compatible with common residue 1.

Use fractional flip value \(1/3\) at nonzero cells off \(P\). On \(P\) put flip value 0 for a positive cell, \(2/3\) for a negative cell, and \(1/3\) for the permitted \(0\to+3\) flip if it is zero. Other zero cells are fixed. The entrywise expected lift is exactly the integer matrix \(P\), so every line's expected signed sum is 1, making the preceding rounding applicable.

For a line with \(a\) positives, \(b\) negatives, \(\ell=a+b\), we have \(a-b\equiv1\bmod3\). Its two expected directional counts, in the order “positive flips, negative or zero flips,” are \(((a-1)/3,b/3)\) if \(P\) hits positive, and \((a/3,(b+1)/3)\) if it hits negative or zero. (The words incoming/outgoing are swapped at columns, which changes nothing about the bounds.) Each nonzero flip adds 1 to absolute mass, and a zero flip adds 3, i.e. 2 more than the basic count of arcs. Since the positive-hit ceilings are no larger than the negative-hit ceilings, the absolute mass is at most
\[
f(\ell)=\ell+\lceil a/3\rceil+\lceil(b+1)/3\rceil
=\begin{cases}4m+1 & \ell=3m,\\4m+3 & \ell=3m+1\text{ or }3m+2,\end{cases}
\]
plus a possible 2 if the selected zero actually flips. In that case \(\ell\le n-2\), so \(f(\ell)+2\le f(n)\): the displayed function is nondecreasing and \(f(\ell+2)-f(\ell)\ge2\) in every residue class. Thus the length is at most \(f(n)\). This is at most \(\lceil3n/2\rceil\) for \(n\ge3\) except \(n=4\): use \(f(n)\le4n/3+5/3\) for \(n\ge10\), and compare directly \(f(3),\ldots,f(9)=5,7,7,9,11,11,13\). For \(n=1\) one permutation suffices, and for \(n=2\) the matrix is \(\begin{psmallmatrix}a&b\\b&a\end{psmallmatrix}\), spanned by its two permutation matrices.

## Exact complete n=4 replay

A ternary \(4\times4\) semi-magic matrix is determined uniquely by its northwest \(3\times3\) block and common sum \(s\); the missing entries follow from row and column equations, whose two predictions for the last corner agree. Every choice of these ten coordinates is legal, so the state space has \(3^{10}=59049\) states. Each step adds or subtracts one permutation matrix and toggles the corresponding northwest cells and the common-sum digit. Thus the graph distance from zero equals the minimum permutation length: any path gives a representation, and any representation gives a path. Repetition of a matrix is harmless because its occurrences can be combined in \(\mathbb F_3\). A breadth-first search of this exact additive Cayley graph covers all states by depth 6 (and neither nonzero-sum class needs depth 6).

```python
from collections import deque
from itertools import permutations

N = 3**10
place = [3**j for j in range(10)]
steps = [[3*i + p[i] for i in range(3) if p[i] < 3] + [9]
         for p in permutations(range(4))]

dist = [-1] * N
dist[0] = 0
q = deque([0])
while q:
    a = q.popleft()
    for support in steps:
        for delta in (1, 2):
            b = a
            for j in support:
                old = a // place[j] % 3
                b += ((old + delta) % 3 - old) * place[j]
            if dist[b] < 0:
                dist[b] = dist[a] + 1
                q.append(b)
assert min(dist) == 0
assert max(dist) == 6
assert [dist.count(d) for d in range(7)] == [1,48,996,10400,37540,10016,48]
for s, want in enumerate(([1,0,480,2864,13506,2784,48],
                          [0,24,258,3768,12017,3616,0],
                          [0,24,258,3768,12017,3616,0])):
    block = dist[s * place[9] : (s+1) * place[9]]
    assert [block.count(d) for d in range(7)] == want
```

Layer sizes and per-sum partition were independently regenerated using integer V8 implementations. The proof for \(n=4\) is exact, not sampled.

## Asymptotic sharpness and a tiny sharp example

The general upper bound for \(n\ge5\) is \(\max\{g(n),f(n)\}\le4n/3+5/3\). If \(3\mid n\), a matrix with an all-\(+1\) row, an all-\(-1\) row and all other rows zero has common residue 0. Any representation with \(p\) positive and \(q\) negative permutation terms needs \(p+q/2\ge n\) from the positive row (each positive cell requires at least one \(+1\) use or two \(-1\) uses), and \(q+p/2\ge n\) from the negative row. Hence \(p+q\ge4n/3\), attained by the residue-zero upper bound. For arbitrary \(n\ge3\) use the same two signed rows restricted to the same \(3\lfloor n/3\rfloor\) columns and pad the other positions with zeros; this gives the analogous lower bound \(4\lfloor n/3\rfloor\). Thus the worst-case value is \(4n/3+O(1)\) uniformly, with leading coefficient \(4/3\) optimal.

At \(n=4\), an explicit length-six example has three identical rows \((1,1,-1,-1)\) and one zero row. Its common residue is 0. With at most five terms the only possible (positive,negative) counts, as each of the three nonzero rows requires at least four incidences and \(p-q\equiv0\), are \((2,2),(4,1),(1,4)\). For \((2,2)\), every nonzero entry in a full row must receive exactly one incidence, but a positive column has three positive cells and only two positive incidences. For \((4,1)\), each nonzero row needs exactly two positive incidences in its two negative cells: one negative cell uses the only negative incidence, the other at least two positive, and the two positive cells each at least one positive. Thus the pair of negative columns receives only six positive incidences from these entries. Each negative column must use all four of its positive incidences among its three negative cells (one negative incidence cannot cover more than one of them), demanding eight instead. The case \((1,4)\) follows by sign and column interchange. Thus the target bound is sharp at \(n=4\) even without using BFS for this lower certificate.
