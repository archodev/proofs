# Unbounded adaptable versus separation choosability gaps in uniform hypergraphs

**Primary source:** [original statement](https://arxiv.org/html/2601.06990v1#S2).

**Scope:** Problem 2.10: unbounded additive gap for every r≥2, and unbounded ratio for every r≥3. The graph case of the additive gap uses the separately linked proof.

**Full affirmative result for every intended uniformity \(r\ge2\).** The genuinely hypergraphic cases \(r\ge3\) have the explicit construction below; the \(r=2\) case was established independently in [the graph case](081-adaptable-separation-gap.md). The literal [Problem 2.10, Casselgren–Eriksson, arXiv:2601.06990v1, §2](https://arxiv.org/html/2601.06990v1#S2) also includes \(r=1\); that degenerate endpoint cannot yield a positive gap (see below), so the literal statement including 1 is false, and the positive result does not rely on that typo.

The paper's separation condition is **pairwise**: \(\lvert L(u)\cap L(v)\rvert\le 1\) for any two distinct vertices contained in a common edge (see its Proposition 2.5). Proper means no monochromatic edge. For adapted coloring, a hyperedge forbids only the case where every vertex chooses that edge's single assigned label. Problem 2.10 asks for an unbounded integer additive gap, with no linearity condition. The examples have no repeated edges but are in general not linear (the authors also use “simple” as a synonym for “linear”).

## Theorem and construction

Fix \(r\ge3\) and an integer \(t\ge1\), and let \(b=r-2\). Create \(t\) pairwise disjoint sets \(A_1,\ldots,A_t\), each of size \(bt+1\), and a set \(B\) of size \(t^t\). The edges are exactly
\[
S\cup\{v\}
\quad\text{for }1\le i\le t,\quad S\in\binom{A_i}{r-1},\quad v\in B.
\]
All edges have exactly \(r\) distinct vertices. The incidence graph is connected since every \(A_i\) vertex occurs on an edge with every \(B\) vertex. For this hypergraph,
\[
\operatorname{ch}_{ad}=\operatorname{ch}=t+1,\qquad
\operatorname{ch}_{sep}\le \lceil\sqrt t\rceil+1.
\]
Hence the gap is at least \(t-\lceil\sqrt t\rceil\), unbounded for every fixed \(r\ge3\) (indeed with a bound independent of \(r\)). For a requested \(k\ge1\), one may take \(t=2k+2\), since \(\lceil\sqrt{2k+2}\rceil\le k+2\). This furthermore yields unbounded ratios.

**Adapted lower bound.** Give every vertex of \(A_i\) the same \(t\)-list \(P_i\), choosing the \(P_i\) pairwise disjoint. Index \(B\) by tuples \(\boldsymbol c=(c_1,\ldots,c_t)\in\prod_i P_i\), and give vertex \(v_{\boldsymbol c}\) the \(t\)-list \(\{c_1,\ldots,c_t\}\). Label every edge from \(v_{\boldsymbol c}\) to an \((r-1)\)-subset of \(A_i\) by \(c_i\). In any coloring of \(A_i\), its \(bt+1\) vertices use just \(t\) available colors, so some color \(c_i\) occurs at least \(b+1=r-1\) times. Choose one such color for each \(i\). At \(v_{\boldsymbol c}\), every allowed choice \(c_i\) is now forbidden by the edge joining it to a monochromatic \((r-1)\)-subset of that color in \(A_i\). Thus there is no adapted coloring, proving \(\operatorname{ch}_{ad}\ge t+1\).

**Ordinary upper bound.** Give every vertex any \((t+1)\)-list. On each \(A_i\), use Hall's theorem with \(b\) formal slots per color. Every nonempty subfamily of lists has union of at least \(t+1\) colors, so its available slots number at least \(b(t+1)\ge bt+1=|A_i|\), satisfying Hall. Thus one can choose colors on \(A_i\) with each color used at most \(b\) times. Every \((r-1)=(b+1)\)-subset of \(A_i\) then has at least two colors, so color \(B\) arbitrarily. This is a proper coloring. Together with the standard \(\operatorname{ch}_{ad}\le\operatorname{ch}\), both invariants equal \(t+1\).

**Separated upper bound.** Put \(q=\lceil\sqrt t\rceil+1\), and take an arbitrary separated assignment of \(q\)-lists (truncate if larger). Any two distinct vertices of the same \(A_i\) occur together in an edge because \(r-1\ge2\) and \(|A_i|\ge r-1\). Thus the lists of \(A_i\) form a pairwise at-most-one-intersecting family. Consider any \(s\ge1\) of its lists, with union \(U\) and multiplicities \(d_x\) over \(x\in U\). We have \(\sum_x d_x=sq\) and \(\sum_x\binom{d_x}{2}\le\binom{s}{2}\). By Cauchy–Schwarz,
\[
(sq)^2\le |U|\sum_xd_x^2\le |U|\,s(q+s-1),
\quad\text{so}\quad |U|\ge \frac{s q^2}{q+s-1}.
\]
Because \(s\le bt+1\) and \(q^2-q\ge t\),
\[
q+s-1\le bt+q\le bq^2
\]
(the last inequality follows from \(b\ge1\)). It follows that \(b|U|\ge s\), exactly Hall's criterion on using \(b\) slots per color. Color each \(A_i\) with every color appearing at most \(b\) times; then every edge already has two colors in its \(A_i\) portion. Color \(B\) arbitrarily, proving \(\operatorname{ch}_{sep}\le q\). This proves the upper bound for all separated assignments, not only for one witness.

## Scope and prior art

For \(r=1\), if there are no singleton edges, both invariants equal 1 on a nonempty vertex set. If any singleton edge exists, separation proper coloring is impossible (as is ordinary proper coloring), while adaptable choice is 2 since one forbidden color on each singleton can be avoided from a two-element list, and a singleton list can be made to fail. Thus no positive adaptable-minus-separation gap exists at \(r=1\); if proper invariants are restricted to colorable hypergraphs, only the edge-free case is eligible. **This endpoint observation is not the mathematical contribution.**

The original paper's Propositions 2.6–2.8 provide constructions of equal invariants and degeneracy, not this growing-gap construction. Its Proposition 2.3 concerns a different pair of invariants. The previous graph join proof uses the same tuple-indexed blocking motif but not the operative hypergraph improvement, which uses the need for a monochromatic \((r-1)\)-subset and a capacitated Hall bound from pairwise list intersections. The graph proof cannot simply treat each \(A_i\) as a single input vertex when \(r\ge3\), or use private leaves. Indexed exact-title/number and concept searches found no exact prior resolution; novelty is not guaranteed.
