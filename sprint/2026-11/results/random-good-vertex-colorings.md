# Random red/blue vertex coloring: a strict majority covering \(5/9\) of the edges

Primary: Erel Segal-Halevi, [MathOverflow 278397, “Probability of good colorings in randomly-colored graphs” (August 2017)](https://mathoverflow.net/questions/278397/probability-of-good-colorings-in-randomly-colored-graphs). In a fair independent vertex bicoloring, let \(B\) be the blue vertices and \(X=e(G[B])\). For a graph with \(m>0\) edges, the question asks for the largest \(r\) such that \(\Pr(X\le (1-r)m)>1/2\) universally, conjectures \(r=2/3\), and explicitly asks alternatively for tighter bounds than the posted interval \([1/2,2/3]\). The edgeless case trivially has probability 1. The existing star answer shows the infimum of \(p(G,r)\) can be \(1/2\) for each fixed \(r>1/2\), but does not force any particular finite graph's probability down to \(1/2\) at \(r=2/3\).

**Proved here:** universally \(r\ge 5/9\); on all 3-colorable graphs the exact optimal uniform threshold is \(2/3\) (the triangle already gives the upper bound). More strongly, if a vertex partition into three classes has \(M\le m/2\) internal edges, then \(\Pr(X\le (m+M)/3)>1/2\). This proves the explicitly invited stronger universal bound; it does not settle the main \(2/3\) conjecture for all graphs.

## Proof

Choose a partition \(V=A_1\sqcup A_2\sqcup A_3\). We may take all parts nonempty when there are at least three vertices, without increasing \(M\), by separating vertices from an existing part; for fewer vertices the result is immediate. Hold an initial vertex coloring fixed, and independently reverse the colors on each whole part. This partitions the vertex-coloring space into orbits of eight equal-weight colorings. Inside either four-element parity class of an orbit, an edge between two distinct parts appears blue-blue exactly once: it prescribes the two corresponding part bits, and the parity prescribes the third. An internal edge whose endpoints start differently never appears blue-blue; otherwise it appears blue-blue twice in each parity class. Consequently the total \(X\) over each parity class is at most \((m-M)+2M=m+M\), so at most two of its four colorings can satisfy \(X>(m+M)/3\).

To obtain strictness, consider the orbit of the all-red coloring. The empty blue set and the three individual parts have at most \(M\le(m+M)/3\) blue-blue edges, using \(M\le m/2\). The sum of the blue-blue edge counts of the three two-part unions is \(2M+(m-M)=m+M\). Hence at least one of these additional three colorings is good. This orbit has at least five good colorings, all others at least four. A uniformly random 3-partition has \(\mathbb E M=m/3\), so one partition furnishes \(M\le m/3\). For a proper 3-coloring, take \(M=0\).

The edge count argument also applies to arbitrary nonnegative edge weights (replace all edge counts by masses) whenever the same partition hypotheses hold; its universal \(5/9\) claim in particular does not require simplicity beyond excluding loops.
## Priority and numerical check

Exact title/question number/author plus “2/3”, direct primary and general searches for median induced-edge counts and edge-statistics were negative for this exact threshold improvement or the all-graph conjecture, as of 2026-11-28. Related edge-statistics results on point concentrations under fixed-size subsets are different. The original triangle example is not new.

Independent exhaustive integer enumeration of all labelled simple graphs on seven vertices (includes all fewer-vertex graphs by adding isolates), and random search through graphs of order 12 including sparse and dense, found no counterexample at \(r=2/3\). In the exact seven-vertex census the largest bad fraction was \(56/128=7/16\), attained by two disjoint edges and isolates. This confirms only a small finite range, not a proof.


## Stronger all-simple-graph bound \(r\ge 4/7\)

Let \(n\) count only nonisolated vertices, and \(m>0\). To strengthen the three-partition bound, order the vertices uniformly at random, and process them in that order, assigning the current vertex to the part containing the fewest of its earlier neighbors. A vertex with \(j\) earlier neighbors creates at most \(\lfloor j/3\rfloor\) internal edges. For degree \(d\ge1\), \(j\) is uniform on \(0,\dots,d\), because the vertex has uniformly random rank among itself and its \(d\) neighbors. The average residue of \(j\) modulo 3 on that range is at least \(1/2\): this is immediate from blocks \(0,1,2\), with direct check for the final 1 or 2 terms (for \(d=1\) it is exactly \(1/2\)). Thus some vertex order yields
\[
M\le m/3-n/6.
\]
If \(n/m\ge 2/7\), the previous orbit lemma gives the required strict majority at \(r=5/9+n/(18m)\ge4/7\).

Suppose \(n/m<2/7\). For indicator edge variables \(I_{uv}\) of both ends blue, variance is \(3/16\) per edge, covariance \(1/16\) for two distinct edges meeting at one vertex, and 0 for disjoint edges. Hence
\[
\mu=\mathbb E X=m/4,\quad \sigma^2=\operatorname{Var}X=(m+\sum_vd(v)^2)/16.
\]
[De Caen's bound (1998)](https://doi.org/10.1016/S0012-365X(97)00213-6) gives \(\sum_v d(v)^2\le m(2m/(n-1)+n-2)\), so \(\sigma^2/m^2\le ((n-1)/m+2/(n-1))/16\). Simplicity gives \(m\le n(n-1)/2\), so \(m>7n/2\) requires \(n\ge9\). If \(n=9\), then \(m\ge32\) and \((n-1)/m+2/(n-1)\le1/2<25/49\). If \(n\ge10\), then \((n-1)/m+2/(n-1)<2/7+2/9<25/49\). Thus \(\sigma^2<(5m/28)^2\). Cantelli's inequality gives
\[
\Pr(X>3m/7)\le \frac{\sigma^2}{\sigma^2+(5m/28)^2}<1/2.
\]
This establishes the universal \(4/7\) threshold as an improvement over the explicit \(1/2\) lower bound in the question. It is not asserted optimal.


## Strongest certified universal bound so far: \(r\ge 7/12\)

Discard isolates. Separate the \(K_2\) and \(P_3\) components (together having \(s\) edges) from the remaining graph \(G_0\) of order \(n_0\) and size \(m_0\). Here \(m=m_0+s\). If \(G_0\) is empty the graph is 3-colorable, already covered. Otherwise \(n_0\ge3\); for \(n_0=3\) the only possibility is a triangle, again already covered.

**Better tripartition.** There is a tripartition with
\[
M\le\left\lfloor m_0/3-n_0/4\right\rfloor.
\]
For each component with nonempty 2-core (the graph after repeatedly deleting vertices of degree ≤1), apply the random-order greedy proof within its 2-core. For \(d\ge2\), the average residue of \(0,\dots,d\) modulo 3 is at least \(3/4\) (check the three possible remainders in blocks \(0,1,2\)). Thus the 2-core contributes at most \(m_{\rm core}/3-n_{\rm core}/4\) internal edges. Restore the peeled vertices in reverse order, choosing a color different from their at-most-one previous neighbor, making all their edges crossing. In a connected component with nonempty 2-core, each peeled vertex removes exactly one edge, since the surviving graph remains connected. This gives the same claimed bound on the entire component. A tree component of order \(n'\ge4\) has zero internal edges with a proper coloring, and \((n'-1)/3-n'/4\ge0\). All \(K_2,P_3\) components also cost zero internal edges, without inclusion in \(n_0,m_0\). Combine parts across components, and use integrality.

If the displayed bound is at most \(m/4\), the orbit lemma gives strict majority at \(X\le 5m/12\). Otherwise \(m_0>3(n_0+s)\); all subsequent uses assume this inequality.

**Variance.** The independent sum from the small components has \(16\operatorname{Var}\le4s\) (exact per-edge constants 3 for \(K_2\) and 4 for \(P_3\)). The de Caen bound for \(G_0\), whose own induced-edge count has mean \(m_0/4\), gives
\[
16\operatorname{Var}(X)\le m_0(n_0-1)+\frac{2m_0^2}{n_0-1}+4s.
\]
If \(n_0\ge20\), the first two terms are strictly less than \(4m_0^2/9\), since \((n_0-1)/m_0+2/(n_0-1)<1/3+2/19<4/9\). Since \(m_0\ge5\), the bound including \(4s\) is still strictly less than \(4m^2/9\). Cantelli therefore gives \(\Pr(X>5m/12)<1/2\).

**Small parameter cases.** If the deterministic inequality \(\binom{\lfloor n_0/2\rfloor}{2}+s\le5m/12\) holds, all colorings with at most \(\lfloor n_0/2\rfloor\) blue vertices in \(G_0\) are good. This is already a strict majority for even \(n_0\). For odd \(n_0\), it is exactly half, but among the \((n_0+1)/2\)-element blue sets in \(G_0\), the mean induced edge count is \(m_0(n_0+1)/(4n_0)\le m_0/3\). Choose a set at or below this mean and color all small components red to obtain one more good coloring.

For \(4\le n_0<20\), the following exact integer replay checks that the tripartition, variance, or deterministic size test always applies. The bound in the variance test is strict, as required for Cantelli.

```python
counts = [0, 0, 0]
for n in range(4, 20):
    for m0 in range(1, n*(n-1)//2 + 1):
        for s in range(max(0, (m0-3*n+2)//3)):
            assert m0 > 3*(n+s)
            m = m0+s
            if 4*((4*m0-3*n)//12) <= m:
                counts[0] += 1
            elif 9*(m0*(n-1)**2 + 2*m0*m0 + 4*s*(n-1)) < 4*m*m*(n-1):
                counts[1] += 1
            else:
                p = n//2
                assert 12*(p*(p-1)//2+s) <= 5*m
                counts[2] += 1
assert counts == [1276, 6419, 11]

```

The theorem rigorously improves the universal guaranteed \(r\) to \(7/12\), but neither claims optimality nor answers the original \(2/3\) conjecture for all graphs.


## Final strengthened bound: \(r\ge 10/17\)

The 2-core tripartition proof above still applies. Here the required threshold is \(X\le 7m/17\). The orbit lemma suffices whenever \(\lfloor m_0/3-n_0/4\rfloor\le4m/17\); otherwise \(n_0/m_0<20/51\). For \(n_0\ge78\), the normalized de Caen bound on \(16\mathrm{Var}(X_0)\) is
\[
(n_0-1)/m_0+2/(n_0-1)<20/51+2/77<121/289.
\]
Adding \(4s\) for the small components still gives \(16\mathrm{Var}(X)<(121/289)m^2\), since \(m_0\ge78\) times \(51/20\) here and hence \(2(121/289)m_0>4\). This is the exact Cantelli threshold because \(7/17-1/4=11/68\).

For \(4\le n_0<78\), use the same orbit, variance and deterministic size tests with \(7/17\) in place of \(5/12\). An extra test bounds the bad proportion in each size-\(p\) layer of \(G_0\) by first/second factorial moments. Write \(K=\lfloor7(m_0+s)/17\rfloor+1-s\); bad implies \(X_0\ge K\). For \(K>0\) the first moment bound is \(m_0\binom p2/(\binom{n_0}2 K)\). For \(K\ge2\), let \(A\) upper bound the number of unordered adjacent edge pairs, and \(f_i=\binom pi/\binom{n_0}i\). Then the second moment bound on that probability is
\[
\frac{A(f_3-f_4)+\binom{m_0}{2}f_4}{\binom K2},
\]
since \(f_3\ge f_4\) and the probability that both edges are contained distinguishes union sizes three and four. Average the best of these bounds, 1, and the trivial 0 if \(\binom p2<K\), with binomial layer probabilities. The initial \(A\) is \((d-2m_0)/2\), where \(d=\lfloor m_0(n_0-2)+2m_0^2/(n_0-1)\rfloor\) upper bounds \(\sum d(v)^2\). Only \((n_0,m_0,s)=(44,114,0),(48,123,0)\) survive all these bounds. For those, the exact [Ahlswede–Katona 1978 theorem](https://real.mtak.hu/21103/1/paper_37.pdf) replaces \(d\) by the maximum of its values on the quasi-clique and quasi-star, namely 4968 and 5772 respectively. Both then pass even the straightforward variance test. The quasi-clique on \(m=\binom{k}{2}+j\), \(0\le j<k\), has square-degree sum \(j k^2+(k-j)(k-1)^2+j^2\); the quasi-star is the complement of the quasi-clique with \(\binom n2-m\) edges.

Exact arithmetic replay, with no graph census or floating-point steps:

```python
from fractions import Fraction as F
from math import comb, isqrt

def qclique(m):
    k = (1+isqrt(1+8*m))//2
    j = m-comb(k,2)
    assert 0 <= j < k
    return j*k*k+(k-j)*(k-1)**2+j*j

def layer_bound(n,m0,s,d):
    K = (7*(m0+s))//17+1-s
    if K <= 0:
        return F(1)
    A = F(d-2*m0,2)
    total = F(0)
    for p in range(n+1):
        if comb(p,2) < K:
            continue
        pr = min(F(1), F(m0*comb(p,2),comb(n,2)*K))
        if K >= 2:
            f3, f4 = F(comb(p,3),comb(n,3)), F(comb(p,4),comb(n,4))
            pr = min(pr, (A*(f3-f4)+comb(m0,2)*f4)/comb(K,2))
        total += comb(n,p)*pr
    return total/(1<<n)

counts, leftovers = [0,0,0], []
for n in range(4,78):
    for m0 in range(1,comb(n,2)+1):
        mc = (4*m0-3*n)//12
        mx = (17*mc-1)//4-m0
        d = m0*(n-2)+2*m0*m0//(n-1)
        for s in range(mx+1):
            m = m0+s
            if (m0+d+4*s)*289 < 121*m*m:
                counts[0] += 1
            elif 17*(comb(n//2,2)+s) <= 7*m:
                counts[1] += 1
            else:
                counts[2] += 1
                if layer_bound(n,m0,s,d) >= F(1,2):
                    leftovers.append((n,m0,s))
assert counts == [23596936,102,119]
assert leftovers == [(44,114,0),(48,123,0)]
for n,m,s in leftovers:
    h = comb(n,2)-m
    d = max(qclique(m), n*(n-1)**2-4*(n-1)*h+qclique(h))
    assert (m+d)*289 < 121*m*m

```

The exact optimum remains unknown in this work. The fully analytic \(4/7\) result, the compact \(7/12\) replay, and the stronger \(10/17\) result all answer the author's one explicit alternative question on improving the known lower bound, not separate problems. Searches for the exact question through Left To Solve, Hexagon and MathDB, and for the actual constants with the author/title, returned no exact prior.


## Supplemental asymptotic improvement for graphs with many edges

For every fixed \(r<3/5\), the required strict majority holds for all simple graphs with sufficiently many edges (depending on \(r\)); this improves \(10/17\) in the large-size regime, but does not show the universal bound \(3/5\). It suffices to take \(1/2<r<3/5\). Let \(v=(3-4r)^2>0\). If \(m+\sum d_i^2<v m^2\), Cantelli proves the claim. Otherwise let \(H=\{i:d_i\ge m^{3/4}\}\). The squared degrees outside \(H\) sum to at most \(2m^{7/4}\), and \(e(H)\le |H|^2/2\le 2m^{1/2}\). Thus \(D_H=\sum_{i\in H}d_i\ge\sqrt{\sum_{i\in H}d_i^2}\ge(3-4r)m-o(m)\). Put all of \(H\) in one part and assign the remaining vertices independently to the other two parts with equal probability. The expected internal-edge count is
\[
e(H)+\tfrac12 e(V\setminus H)
=\tfrac12(m-D_H+3e(H))
\le (2r-1)m+o(m).
\]
Since \(2r-1<2-3r\), a tripartition meets \(M\le (2-3r)m<m/2\) for all sufficiently large \(m\); the orbit lemma finishes. All error terms are uniform in the graph.
