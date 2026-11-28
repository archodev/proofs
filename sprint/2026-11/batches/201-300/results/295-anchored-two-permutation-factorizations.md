# Anchored two-permutation factorizations

**Source:** [Original problem](https://mathoverflow.net/questions/228710/factorization-of-permutations-into-two-factors-with-fixed-number-of-cycles-plus).

**Complete:** all pairs are given by a bijective cut/join recurrence, and the number has an explicit skew-character/content formula over partitions, not a search through permutations. The source's \(n=3,m=5\) example has exactly **150** valid ordered pairs.

Primary [Marcel, MSE 1636071](https://math.stackexchange.com/questions/1636071/factorization-of-permutations-into-two-factors-with-fixed-number-of-cycles-plus), crossposted earlier [MO 228710](https://mathoverflow.net/questions/228710/factorization-of-permutations-into-two-factors-with-fixed-number-of-cycles-plus) (2016); the visible original pages show no direct answer. Exact title, source IDs, author, and special-placement-constraint searches did not locate an earlier solution. Marcel’s adjacent [MO 228811 answer](https://mathoverflow.net/questions/228811/generalized-cycle-index-polynomial-for-the-symmetric-group) gives the usual character approach for counting by cycle numbers **without** the distinguished-label constraint; this is different. The relevant classical parent methods are unique strictly monotone Jucys factorization ([Matsumoto–Novak](https://arxiv.org/abs/1005.0151)), [Vershik–Okounkov content diagonalization](https://arxiv.org/abs/math/0503040), and the [Littlewood–Richardson restriction theorem](https://dmtcs.episciences.org/en/articles/12812/download), not claims of novelty here. “\(A\)-rooted two-factorization” is descriptive terminology, not a priority claim.

## Definitions

Let \(A=[n]\), \(B=\{n+1,\ldots,N\}\), \(N=n+m\). All permutations act on all available labels, including singleton cycles. Call a permutation rooted if every cycle contains exactly one member of \(A\). Use right-to-left composition, which reproduces Marcel's displayed example. We count ordered pairs \((\tau_1,\tau_2)\) of rooted permutations with \(\tau_1\tau_2=g\), especially \(g=\pi_1\pi_2\) with \(\pi_1\in S_A,\pi_2\in S_B\). The recurrence works for any \(g\), including mixed cycles.

## Explicit bijective recursion: strip the largest \(B\) label

For a target \(g\) on \([b]\), \(b>n\), let \(\bar g\) mean delete \(b\) from its cycle (bridge its predecessor to its successor when not fixed), leaving a permutation of \([b-1]\). A rooted pair \((\tau_1,\tau_2)\) is uniquely expressible as
\[
 \tau_1=\sigma_1(a\,b),\qquad \tau_2=(c\,b)\sigma_2,
\]
with \(\sigma_i\) the rooted permutations obtained by deleting \(b\), extended to fix \(b\), and \(a,c\in[b-1]\). Indeed \(a\) is the predecessor of \(b\) in \(\tau_1\), \(c\) the successor of \(b\) in \(\tau_2\); \(b\) is not a singleton in either rooted factor. Conversely both operations simply insert \(b\) into the cycle bearing the corresponding neighbor, so rootedness is preserved.

Write \(h=\sigma_1\sigma_2\), \(p=\sigma_2^{-1}(a)\), \(r=\sigma_2^{-1}(c)\). Then the condition is
\[
 g=h(p\,b)(r\,b). \tag{1}
\]

* If \(g(b)=b\), then \(p=r\), equivalently \(a=c\); \(h=\bar g\). For each rooted factorization of \(\bar g\), select any \(a=c\in[b-1]\) and attach as above. There are \(b-1\) choices.
* If \(g(b)\ne b\), then \(p\ne r\); \(g^{-1}(b)=p\) is forced and \(\bar g=h(p\,r)\). To find all factorizations, choose any \(r\in[b-1]\setminus\{p\}\), find a rooted factorization \(\sigma_1\sigma_2=\bar g(p\,r)\) recursively, then set \(a=\sigma_2(p),c=\sigma_2(r)\) and attach. Equation (1) reconstructs \(g\) since it inserts \(b\) after \(p\) in the cycle of \(\bar g\). No duplication is possible: stripping the pair recovers \(a,c,\sigma_1,\sigma_2\), and hence \(r\).
* At \(b=n\), the sole rooted permutation is the identity (all points are anchors); there is one pair when the target is the identity and none otherwise.

Thus if \(F_n(g)\) denotes the count, the two recursive branches are respectively \((b-1)F_n(\bar g)\) and \(\sum_{r\ne p}F_n(\bar g(p\,r))\), with the indicated base. Multiplying by \((p\,r)\) splits or joins two cycles in the smaller target. Retaining choices on successful recursion branches lists all solutions, not merely their number. Equivalently (1) at every level yields a bijection between all rooted pairs and products with one slot at each \(b=n+1,\ldots,N\): each slot is an oriented 3-cycle with largest label \(b\) (unique ordered distinct \(p,r\)) or an identity carrying one of the \(b-1\) decorations \(p=r\). Recover each rooted pair by recursively attaching using the two current factors as above.

## Closed enumeration by skew characters

For a partition \(\lambda\), write \(f^\lambda\) for its Specht dimension, \(\chi^\lambda\) for the ordinary irreducible character, \(c(i,j)=j-i\) for the content of a cell, and \(\chi^{\lambda/\mu}=\sum_{\nu}c^\lambda_{\mu\nu}\chi^\nu\) for the skew character. Then
\[
 \boxed{\displaystyle
 F_n(\pi_1\pi_2)=
 \frac1{N!}\sum_{\lambda\vdash N}\;
 \sum_{\substack{\mu\vdash n\\\mu\subseteq\lambda}}
 f^\lambda\,\chi^\mu(\pi_1)\,\chi^{\lambda/\mu}(\pi_2)
 \prod_{u\in\lambda\setminus\mu}c(u)^2.}
\]
This entails a finite sum of partition terms; the usual hook-length and skew Murnaghan–Nakayama rules give an exact implementation. Only shapes with unchanged Durfee size can contribute, since an added main-diagonal cell kills the product. The formula confirms that only the separate cycle types of \(\pi_1,\pi_2\) matter; this also follows by relabeling anchors and nonanchors separately.

Proof: write the young Jucys–Murphy element \(J_b=\sum_{a<b}(a\,b)\). If \(R_{b-1}\) is the sum of the rooted permutations on \([b-1]\), extension to fix \(b\) followed by the right multiplication by \((a\,b)\) inserts \(b\) after the unique possible predecessor \(a\). Thus \(R_b=R_{b-1}J_b\), with \(R_n=1\), so
\[
 R_N=\prod_{b>n}J_b,\qquad F_n(g)=[g]R_N^2.
\]
If desired, commuting the \(J_b\)'s gives \(\prod_{b>n}J_b^2\), whose \(b\)-factor is \((b-1)\,1\) plus all oriented 3-cycles of maximum \(b\), consistent with the independent constructive bijection. The group-ring coefficient is
\[
 [g]R_N^2=\frac1{N!}\sum_{\lambda\vdash N}f^\lambda
 \operatorname{Tr}_{V^\lambda}(g^{-1}R_N^2).
\]
Indeed it is the coefficient of identity in \(g^{-1}R_N^2\), or its regular trace divided by \(N!\). In the Young branching basis, the tableaux whose labels \(1,\ldots,n\) form \(\mu\) are exactly a basis of the \(S_A\)-isotypic \(\mu\)-summand. On that summand \(R_N^2\) acts by the scalar \(\prod_{u\in\lambda/\mu}c(u)^2\), since the \(J_b\)-eigenvalue is the content of the cell of \(b\). The commuting \(S_B\)-action preserves this isotypic summand. The restriction theorem gives \(S_A\times S_B\)-modules \(V^\mu\boxtimes V^\nu\) with multiplicities \(c^\lambda_{\mu\nu}\), so the trace of \(g^{-1}\) on this summand is \(\chi^\mu(\pi_1)\chi^{\lambda/\mu}(\pi_2)\) (permutations are conjugate to their inverses). Substitute to get the displayed formula.

## Checks and small consequences

* Every rooted permutation has \(n\) cycles, so its sign is \((-1)^m\); every target with odd sign has count zero.
* For \(g=1\) any rooted \(\tau_1\) has rooted inverse \(\tau_2\), giving \(n(n+1)\cdots(n+m-1)\) pairs, agreeing with the fixed-label recurrence.
* Fixed points of \(\pi_2\) can be removed in any order by relabeling them as successive largest \(B\)-labels. If there are \(s\), their contribution is the factor \((N-1)(N-2)\cdots(N-s)\) multiplying the residual count. Thus padding by fixed \(B\)-labels cannot create a solution. After deleting them, each moved anchor \(a\) must have distinct \(\tau_2(a)\in B\), since \(\tau_2(a)\in A\) would imply it equals \(a\), and then \(g(a)\in A\) would also force \(\tau_1(a)=a\). Hence there are no solutions if \(\pi_1\) moves more labels than \(\pi_2\).
* The original example's 150 solutions were found by the recursion, by direct membership inspection of its 2520 possible rooted first factors, and by the partition/character formula independently. The generated list had 150 distinct valid pairs. Skew-character evaluation and the recurrence agreed for all 271 separate cycle-type pairs tested with total size at most 8 and \(1\le n\le5\).

Portable positive counting replay (0-based image tuples, right-to-left composition):

```python
from functools import cache

def count_rooted(n, target):
    @cache
    def f(g):
        b = len(g)-1
        if b < n:
            return int(g == tuple(range(n)))
        h = list(g[:-1])
        if g[b] == b:
            return b*f(tuple(h))
        p = g.index(b)
        h[p] = g[b]
        ans = 0
        for r in range(b):
            if r != p:
                h[p], h[r] = h[r], h[p]
                ans += f(tuple(h))
                h[p], h[r] = h[r], h[p]
        return ans
    return f(tuple(target))

assert count_rooted(3, (1,2,0,4,5,6,7,3)) == 150
```
