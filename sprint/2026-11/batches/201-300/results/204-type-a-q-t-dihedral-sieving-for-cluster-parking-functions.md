# Type-A q,t dihedral sieving for cluster parking functions

**Source:** [Original problem](https://arxiv.org/html/2607.04999v1#S1.SS3).

Status: **complete proof of the original type-A claim, all rotations and both reflection geometries, for every label permutation.** The new component is the all-order, all-cycle-type reflection argument. The author credits A/B rotations to Pouillart; this note also proves type-A joint rotation traces directly, without needing to infer them from Pouillart's refined unlabelled result. No type B or other type result is claimed.

Primary target: Matthieu Josuat-Vergès, [Cluster parking functions II, arXiv:2607.04999v1](https://arxiv.org/html/2607.04999v1), Conjecture 1.4, §6 type-A labelled polygon model, Definition 8.1 and Proposition 8.4 for the twist and rotation character, §8.3 for the reflection specialization. Conjecture 1.3 is the same type-A condition in bigraded-character language, not a separate count. In the author's prose the type-A rotation result is credited to Pouillart [arXiv:2603.28242](https://arxiv.org/abs/2603.28242). The source verifies the type-A statement through n=11 and treats the unlabelled/sigma-identity reflection specialization. Targeted exact-title, identifier, reflection and nabla searches did not locate an earlier full all-cycle-type reflection proof. Ingredient for modified Macdonald polynomials at t=1: François Bergeron [AIM notes](https://bergeron.math.uqam.ca/wp-content/uploads/2022/08/AIM_notes.pdf), equation (3.3).

## 1. Geometry and signs

Write n for the S_n permutation degree (the root-system rank is n−1). The polygon has n+2 corners. A face of the cluster parking complex consists of a noncrossing dissection and a partition of [n] among the cells, with k labels on every (k+2)-gon. A polygon symmetry transports the label sets while σ permutes label names. Only reduced homology in degree n−2 can contribute, by the homology theorem used in the source. For a fixed dissection with d diagonals and j orbits of diagonals under the symmetry, its orientation trace in the reduced chain complex is (−1)^(d−j). Multiplying by the Euler sign (−1)^(d−1) and solving for the top degree gives (−1)^(n−1+j). This also works for the empty dissection and reduced chains. Its twist is the source's sign character Σ on the polygon symmetry.

For one orbit of a cells of equal label size k, invariance requires union of σ-cycles of lengths divisible by a. A cycle of length ar has a choices of which phase occupies a specified cell. Thus the Frobenius factor of this orbit is h_k[p_a], since z_(aλ)=a^ℓ(λ) z_λ. Products of these factors allocate disjoint labelled cycles among the distinguishable cell orbits; equivalently this follows directly from multinomial induction. A fixed cell gives h_k and a swapped pair gives h_k[p_2]. We will put sign − on each distinct diagonal orbit in geometric generating series, supplying the global factor (−1)^(n−1)Σ afterward.

Put H(u)=Σ_(k≥0) h_k u^k=exp(Σ_(j≥1)p_j u^j/j), and let H_e(B)=Σ_(j≥0)h_(2j)B^j and H_o(B)=Σ_(j≥0)h_(2j+1)B^j.

## 2. Geometric reflection traces, both geometries

When n=2r+1, every reflection has a fixed boundary edge and Σ=(−1)^r. When n=2r, there are two geometries. The edge–edge axis has Σ=(−1)^r and the vertex–vertex axis has Σ=(−1)^(r−1). Here is an intrinsic check from the color classes of the simple roots in the source. The simple reflections of one class swap disjoint pairs of coordinates in type A. For n=2r, the class of size r leaves zero fixed coordinates, so the corresponding involution on almost-positive roots fixes only the r−1 negatives of the other color. The class of size r−1 leaves two fixed coordinates, and in addition to the r fixed negatives has their difference as its single fixed positive root. The number of fixed diagonals is r−1 for an edge axis, r+1 for a vertex axis, so these sign identifications follow from Definition 8.1. For odd n both color classes have r elements. The n=1 case fits the same geometric calculation.

A cell rooted at one incoming edge has two or more ordered outgoing branches. With r outgoing branches its label size is r−1. Count the original boundary edges on outgoing branches by x. For one pair of mirror-swapped branches let B=B(x) be the signed weight. A pair of leaves contributes x²; otherwise the pair of incoming edges constitutes one diagonal orbit, giving
\[
 B=x^2-\sum_{r\ge2}h_{r-1}[p_2]B^r,\qquad
 B\,H[p_2](B)=x^2.
\]
For a reflection-invariant branch let A=A(x); its incoming edge has sign − when there is a cell rather than a leaf. An even arity has only paired branches, odd arity one middle invariant branch. Thus
\[
 A=x-\sum_{j\ge1}h_{2j-1}B^j-\sum_{j\ge1}h_{2j}B^j A
   =\frac{x-BH_o(B)}{H_e(B)}.
\]
When an external fixed edge roots the entire polygon, the fictitious incoming edge has no actual sign, so x−A gives the signed dissected polygon series. The x^(n+1) coefficient has n labels. For even n=2r use the odd-x part −x/H_e(B) and the global sign (−1)^(r−1); for odd n=2r+1 use the even-x part BH_o(B)/H_e(B) and global (−1)^r. Equivalently the twisted Frobenius series for these reflections, with dummy n=0 coefficient 1, is
\[
 F(z)=\frac{1-B_*(z)H_o(B_*(z))/z}{H_e(B_*(z))},
 \qquad B_* H[p_2](B_*)=-z^2. \tag{1}
\]
Indeed B_* is B with x² replaced by −z², and in the odd-degree contribution its coefficient carries the extra negative sign and the extra power from division by z.

For the even-n vertex–vertex axis, root at one fixed corner. If the axial diameter itself is a diagonal, there are two exchanged ordinary halves. Their contribution is B−x²: the one incoming orbit is the actual axial diameter and an empty half is inadmissible. If the diameter is not used, the unique cell crossed by the axis immediately after departing from the initial fixed corner is invariant. It either contains both fixed corners, in which case it has 2j+2 corners and j+1 paired branches (j≥1), or contains only the root corner, in which case it has 2j+1 corners and j paired branches as well as one central transverse fixed diagonal (j≥1). This central edge is internal, since no external edge is fixed, and its following branch has series A−x. The cases are exhaustive because an axial line departing the fixed corner cannot run along a dissection edge unless it is the diameter. Summing gives the signed series
\[
 W_v = B H_e(B)-x^2+BH_o(B)(A-x).
\]
Only even x powers occur in this complete polygon. For the required even part, insert the expression for A and use H[p_2](B)=H_e(B)^2−B H_o(B)^2, obtained by multiplying H(s)H(−s) at s²=B. The result is exactly x²(1/H_e(B)−1). Extract x^(n+2) and multiply by the global sign (−1)^(n−1+r−1)=(−1)^r. In (1), the z^n coefficient for even n comes from 1/H_e(B_*), giving exactly the same coefficient. Thus (1) works for both reflection geometries.

Set B_* = −Y², with Y=z+O(z²), and let
\[
 R=\log(Y/z),\qquad
 \Omega(Y)=\sum_{\substack{j\ge1\\j\,\mathrm{odd}}}(-1)^{(j-1)/2}p_jY^j/j.
\]
Then B_* H[p_2](B_*)=−z² says
\[
 R=-\sum_{\substack{j\ge1\\j\,\mathrm{even}}}(-1)^{j/2}p_jY^j/j. \tag{2}
\]
Using H(iY)=(z/Y) exp(iΩ) and H(−iY)=(z/Y) exp(−iΩ) in (1) yields
\[
 F(z)=\frac Yz(\sec\Omega+\tan\Omega). \tag{3}
\]

## 3. Independent algebraic reflection character

The target reflection eigenvalues in C1.4 are (1,−1). Symmetry between q and t permits setting t=1 and q=−1. At t=1, each modified Macdonald polynomial indexed by μ is a nonzero scalar multiple, for generic q, of h_μ[X/(1−q)]. Therefore nabla_(q,1) is an algebra endomorphism, sending h_j[X/(1−q)] to q^binom(j,2) h_j[X/(1−q)], as follows from its Macdonald eigenvalue at t=1. The h_j in this plethysm freely generate the symmetric functions over Q(q), and the scalar is immaterial. Let
\[
 \mathcal H_q(z)=\sum_{k\ge0}q^{\binom{k}{2}}h_k[X/(1-q)]z^k.
\]
Taking the ratio of ordinary complete-function series at −qz and −z before applying the endomorphism gives
\[
 \sum_{n\ge0}\left(\nabla e_n\right)_{t=1}z^n
 =\mathcal H_q(-qz)/\mathcal H_q(-z).
\]
The log coefficient of z^k is consequently (−1)^(k−1)(1−q^k)[z^k]log ℋ_q(z). We explicitly take q→−1 coefficientwise next, so all cancellations are justified without evaluating a singular eigenbasis.

To expand ℋ_q use labelled sets of vertices of types j≥1. A vertex of type j has weight q^binom(j,2) p_j z^j/[j(1−q^j)]. Each unordered pair of vertices of types i,j receives either no edge or edge weight q^(ij)−1. The exponential formula holds because q^binom(sum j,2) is the product of the individual q^binom(j,2) weights and all q^(ij) factors. Hence log ℋ_q weights connected graphs. Each fixed z coefficient has only finitely many types and graphs.

Put q=−exp(ε) and x_j=(−1)^floor(j/2) p_j z^j/j. As ε→0 an odd vertex has limiting weight x_j/2, an even vertex has leading weight −x_j/(jε), any edge touching an even vertex has leading weight ijε, and an odd–odd edge has limiting weight −2.

* If all vertices are even, to cancel the negative order in ε there must be at least e−1 edges when there are e vertices. The outside factor is (−1)^(k−1)(1−q^k)∼kε with k the total type sum. Only trees survive. Interpret k=Σ j as a choice of a root carrying its type j as weight. Direct edges away from the root; the child index in each edge cancels its denominator, and the root index supplied by k cancels its denominator. A vertex of type j has factor −x_j, with an extra factor j for every child. The labelled rooted tree series therefore satisfies R=−Σ_(j even)x_j exp(jR), exactly (2) with Y=z exp R.
* If there is at least one odd vertex, contract the connected components of the induced odd subgraph. With c such components and e even vertices, at least e+c−1 edges touching even vertices are needed. Thus there are no negative powers of ε in the connected summand. For even total type k the outside factor of order ε forces all such contributions to vanish. For odd total type the multiplier tends 2, and surviving graphs have a connected odd core and exactly e other edges; after contracting the odd core, those other edges form a tree. Equivalently an unordered forest of rooted even trees is attached to every odd vertex. The same weight cancellation as before gives total dressed weight x_j exp(jR)/2 at an odd-core vertex of type j. The sum over its type is Ω(Y)/2.
* The odd core in the surviving odd total type terms has odd cardinality. The connected labelled graph series with every edge weight −2 is log(sum_(o≥0)(−1)^binom(o,2) v^o/o!)=log(cos v+sin v). Extract its odd part and multiply by 2 for the outside factor. Exponentiating gives (cos v+sin v)/(cos v−sin v)=sec(2v)+tan(2v), at v=Ω(Y)/2.

We have now proved that the algebraic Frobenius series at the reflection point is exp(R)(sec Ω+tan Ω), identical to (3). Since Frobenius characteristics encode the full class function, this proves the asserted joint reflection traces for every σ∈S_n, not only the dimension or the trace at the identity.

## 4. Independent proof of all rotations

For a rotation F of order d>1, let N=n+2=dM. Let m_d(σ) be the number of cycles of σ whose length is divisible by d. Proposition 8.4 gives the algebraic trace Σ(F)(−1)^(n−1)(−(n+1))^{m_d(σ)}: its root-of-unity phase is precisely the twist Σ(F) by Lemma 8.5, and is not always 1. Thus the required *untwisted* geometric trace is (−1)^(n−1)(−(n+1))^{m_d(σ)}, as stated by Conjecture 8.6. The signed geometric calculation below omits Σ until the final comparison.

A noncrossing dissection invariant under the rotation has a unique cell containing the center unless the center lies on a diameter diagonal. The diameter case is possible only for d=2, since distinct diameters intersect. A central cell has dj actual vertices for some j≥1 with dj≥3, and a fixed label block of size dj−2. There are j outlet branches in each cyclic sector, repeated d times. In one sector, let B solve B H[p_d](B)=y, with y counting the boundary edges of the sector: a leaf has y, and an internal cell with r children contributes −h_(r−1)[p_d]B^r, because its d incoming edges form one diagonal orbit. Mark one actual central vertex to order the j sector branches beginning at it. There are N choices of marked polygon corner; unmarking divides by the actual dj choices of distinguished central vertex, even if the dissection has additional symmetries. Thus the sector contribution is
\[
 \frac Mj h_{dj-2}[y^M]B^j
  =h_{dj-2}[u^{M-j}]H[p_d](u)^{-M}
\]
by Lagrange inversion. If d=2 then j=1 does not represent a polygon but does represent exactly the diameter case: choose one of M diameters, the two halves are exchanged and their common incoming-edge orbit is the actual diameter. Its weight is M[y^M]B, the same formula with h_0=1 (M≥2). Hence summing allows every j≥1.

For a fixed λ⊢n, in the resulting p_λ/z_λ coefficient every cycle has the option of entering the central block with weight 1; only cycles divisible by d have an additional exterior option. The exterior generating factor for types divisible by d is
\[
 H[p_d](u)^{-M}=\exp\left(-M\sum_{a\ge1}p_{da}u^a/a\right)
                  =\exp\left(-dM\sum_{a\ge1}p_{da}u^a/(da)\right),
\]
so each exterior cycle has weight −dM. For any choice of exterior cycles, their total length determines j=M−(exterior length)/d; j≥1 follows from n=dM−2. This makes the total normalized coefficient (1−dM)^{m_d(λ)}=(−(n+1))^{m_d(λ)}. Inserting the homology factor (−1)^(n−1) proves the untwisted target C8.6. Inserting also Σ(F) gives exactly Proposition 8.4 and hence C1.4 for the rotation.

For d=1, root an arbitrary external edge, use the ordinary signed branch series C H(C)=x, and take [x^{n+1}](x−C), again dropping the fictitious root sign. Its Frobenius characteristic is −[u^n]H(u)^{−(n+1)}/(n+1), whose normalized p_λ coefficient is (−(n+1))^{ℓ(λ)−1}. After the global factor this is the source's identity-rotation target. This completes type-A C1.4.

## Audit boundaries

The independent equality uses actual traces of the source's labelled dissections, the chain-orientation sign and reduced degree; an unlabelled fixed-face count cannot substitute for these. The original reflection difficulty is resolved by the exact coefficientwise q→−1 connected-graph expansion, not a conjecture about diagonal coinvariants. The two class-size signs for even n are separately justified from the truncated simple reflections, and the axial-diameter case is included. This is a single type-A problem resolution; no duplicate credit for C1.3, rotations already credited by the source, or the elementary specializations.
## Independent exact replay

The independent check enumerates all noncrossing diagonal sets directly, recovers their cells by polygon cutting, counts diagonal orbits and makes an exact cycle-capacity count of invariant label assignments. It checks all 2(n+2) polygon symmetries and all cycle types for n=1,…,8, totaling 1,096 comparisons. The polygon dissection counts were 1, 3, 11, 45, 197, 903, 4,279, 20,793. The independent algebraic evaluation for reflections computes the normalized p_λ coefficient of ℋ_q(−qz)/ℋ_q(−z) as a polynomial numerator over ∏_(j∈λ)(1−q^j): for nonempty λ, the numerator is (q^n−1)(−1)^n q^binom(n,2) minus the convolution over nonempty proper multiset subpartitions μ of (−1)^|μ| q^binom(|μ|,2) times the remainder's numerator, with multinomial choices of cycles. Taking the exact Taylor coefficient at q=−1 through the number of even cycles cancels the denominator and produces the desired trace, without using the connected-graph proof. All checks passed.
