# Complete extremal classification for the two circles (MO243722)

**Source:** Wolfgang's [MathOverflow question MO243722 (2016)](https://mathoverflow.net/questions/243722/how-many-edges-can-be-added-to-two-circles-before-the-graph-becomes-hamiltonian) asks the exact maximum \(f(n)\) of pairwise vertex-disjoint links between two disjoint induced \(n\)-cycles such that the union is non-Hamiltonian, for \(n\ge5\). The full answer is
\[
f(n)=
\begin{cases}
n-1,&n\in\{6,7,8,10,12,14,16\},\\
n,&\text{otherwise}.
\end{cases}
\]
In particular the limit \(f(n)/n\) is 1; that limit and the settled full-matching existence cases are prior, not independent campaign results.

## Exact prior and what the short certificates supply

[Goedgebeur–Renders–Van Overberghe, *Generation of Cycle Permutation Graphs and Permutation Snarks*, arXiv:2411.12606v4, §4 Proposition 8](https://arxiv.org/html/2411.12606v4#S4) classifies when the \(2n\)-vertex graph with a full matching between two induced \(n\)-cycles can be non-Hamiltonian: the permitted total orders are \(10,18,22,26,30\), and all even orders at least 34. Hence the upper bounds \(f(n)\le n-1\) for the exceptional orders and the exact equalities \(f(n)=n\) elsewhere are prior consequences. The original answers already noted the odd-side construction and the subdivision trick. This trick supplies \(f(n)\ge n-1\) for \(n=6,10,12,14,16\), since the preceding odd \(n-1\) supports a full non-Hamiltonian example. Subdivide one cycle edge in each circle; if the resulting graph were Hamiltonian, the two new degree-2 vertices force their two incident edges, and suppressing them gives a Hamiltonian cycle of the original graph.

The exact original maximum was still missing in cases \(n=7,8\) in the available source: the question states \(f(8)\ge6\) and supplies no \(f(7)\). Exact-ID/title, fixed finite order, and Left To Solve/AI Proof Watch/Hexagon priority searches surfaced no independent full extremal answer or exact \(f(7)=6,f(8)=7\) certificate. The two missing witnesses below complete the original maximum question; no claim of new proof of the already known large-order result.

## Two missing witnesses and verification by forced omissions

Label both cycles by \(0,1,\ldots,n-1\) in their cyclic order. Leave both vertices labelled 0 unlinked. Link \(i\) in the first to entry \(i\) of the following list in the second, for \(1\le i\le n-1\):
\[
\begin{array}{c|l}
n&\text{second-cycle labels}\\\hline
7&(1,3,5,2,4,6)\\
8&(1,7,4,6,3,5,2).
\end{array}
\]

Any Hamiltonian cycle would use a nonempty even subset \(S\) of the links, because the two shores form a cut. An endpoint not using a link must use both incident cycle edges; an endpoint using a link must omit exactly one incident cycle edge. Thus the omitted edges in each shore form a perfect matching of the subgraph induced there by endpoints of \(S\). Here those endpoints never include 0, so this subgraph is a disjoint union of runs. A run of odd size precludes the selection. Each even run admits exactly one perfect matching, obtained by pairing from the first vertex, so all other selections force a unique 2-factor. Below are all selections whose runs are even on **both** shores, and the lengths of the cycles in their forced 2-factors (digits denote labels of the **first** ends of links).
\[
\begin{array}{c|c|c}
n&S&\text{cycle lengths}\\\hline
7&1245&9,5\\
7&2345&7,7\\
7&2356&9,5\\
7&123456&6,8\\\hline
8&2345&11,5\\
8&3456&8,8\\
8&4567&11,5\\
8&123467&11,5\\
8&234567&8,8
\end{array}
\]
No selection gives one spanning cycle. This is a finite, exactly reproducible certificate of both lower bounds, with no graph isomorphism oracle.

## Replay

The code below reproduces the table and, independently of Proposition 8, verifies that all full matchings for \(n=6,7,8\) are Hamiltonian. Rotation of the second cycle reduces the full-matching search to permutations fixing 0. In the full matching search, if all links are used and \(n\) is even, there are exactly two perfect matchings of each whole cycle to try; if \(n\) is odd, the all-link set already fails the parity requirement.

```python
from itertools import combinations, permutations

def omissions(n, selected):
    s = set(selected)
    if len(s) == n:
        return [set(range(i,n,2)) for i in (0,1)] if n % 2 == 0 else []
    D = set()
    for a in s:
        if (a-1)%n in s:
            continue
        while a in s:
            if (a+1)%n not in s:
                return []
            D.add(a)
            a = (a+2)%n
    return [D]

def spanning_covers(n, links):
    for r in range(2,len(links)+1,2):
        for S in combinations(links,r):
            for A in omissions(n,[i for i,j in S]):
                for B in omissions(n,[j for i,j in S]):
                    adj = [[] for _ in range(2*n)]
                    E = ([(i,(i+1)%n) for i in range(n) if i not in A]
                        +[(n+j,n+(j+1)%n) for j in range(n) if j not in B]
                        +[(i,n+j) for i,j in S])
                    for u,v in E:
                        adj[u].append(v)
                        adj[v].append(u)
                    assert all(len(s) == 2 for s in adj)
                    U, lengths = set(range(2*n)), []
                    while U:
                        u,v,c = -1,min(U),0
                        while v in U:
                            U.remove(v)
                            u,v = v,next(w for w in adj[v] if w!=u)
                            c += 1
                        lengths.append(c)
                    yield tuple(i for i,j in S), tuple(lengths)

def hamm(n, L):
    return any(len(s) == 1 for _,s in spanning_covers(n,L))

for n, w in [(7,(1,3,5,2,4,6)), (8,(1,7,4,6,3,5,2))]:
    L=list(enumerate(w,1))
    cert=list(spanning_covers(n,L))
    assert cert and all(len(s)>1 for _,s in cert)
    print('certificate',n, cert)

for n in (6,7,8):
    assert all(hamm(n, list(enumerate((0,)+w))) for w in permutations(range(1,n)))
    print('all full matchings Hamiltonian', n)
```
