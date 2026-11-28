# A counterexample to the multirow principal Hilbert formula

**Primary source:** [original statement](https://arxiv.org/html/2606.18895v2#S5.SS5).

**Scope:** Conj. 5.12: the proposed multirow formula fails already for a reduced irreducible site quadric xz=y² and the trivial isotype.

**Complete disproof of the main formula in Conjecture 5.12**, Henri Breloer and Cordian Riener, [“Symmetric and Isotypic Hilbert Series for Symmetric Ideals,” arXiv:2606.18895v2, §5.5](https://arxiv.org/html/2606.18895v2#S5.SS5). The example has three rows, is defined by reduced, irreducible homogeneous equations, and already fails for the trivial isotype. The argument allows arbitrary repetitions of the permitted dimensions and thus does not rely on how component multiplicity is interpreted. It does not by itself refute the last, rational-if-and-only-if clause.

## Example and stable invariant series

Over \(K=\mathbb C\), let
\[
 R=K[x_i,y_i,z_i:i\ge1],\qquad
 I=(x_i z_i-y_i^2:i\ge1).
\]
The diagonal action permutes sites \(i\); \(I\) is homogeneous and stable. At one site let \(A=K[x,y,z]/(xz-y^2)\) with standard grading. Its Hilbert series is
\[
 H_A(t)=\frac{1-t^2}{(1-t)^3}=\frac{1+t}{(1-t)^2},
 \qquad \dim A_m=2m+1\quad(m\ge0).
\]
Indeed the quadratic is a non-zero-divisor in the three-variable polynomial ring. The finite truncation quotient is \(A^{\otimes n}\) with permutations permuting tensor factors; the truncations inject into the infinite tensor product (insert the vector \(1\) in new factors), so there are no additional contractions of \(I\). The example is even a domain: the map \(x\mapsto u^2,\ y\mapsto uv,\ z\mapsto v^2\) embeds \(A\) into \(K[u,v]\), and these factors embed into the polynomial ring on disjoint pairs \(u_i,v_i\). One direct check of the single-site embedding is that reduction modulo \(y^2=xz\) leaves the monomials \(x^a z^c\) and \(x^a y z^c\), whose images are pairwise distinct.

Choose a homogeneous vector-space basis of \(A\) containing \(1\). In degree \(d\), symmetrized tensor-basis orbits are in bijection, as soon as \(n\ge d\), with finite multisets of positive-degree basis elements of total degree \(d\); all other tensor factors are \(1\). Characteristic zero guarantees invariant orbit sums, and one sum per orbit is a basis. Therefore the stable series for the trivial padded partition is
\[
 H^{\textnormal{Sym}}(R/I;t)
   =\prod_{m\ge1}(1-t^m)^{-(2m+1)}
   =\frac{P_2(t)^2}{P_1(t)}.
\]
The last equality uses exactly the source's \(P_1=\prod_{m\ge1}(1-t^m)^{-1}\) and \(P_2=\prod_{m\ge1}(1-t^m)^{-(m+1)}\).

Every value variety \(V_p\) for \(p\in V(I)\) lies in the surface \(xz=y^2\), so the only possible dimensions of its positive-dimensional components are 1 and 2. In fact dimension 2 occurs: enumerate the images of integer pairs under \((u,v)\mapsto(u^2,uv,v^2)\), which are Zariski dense in that surface. This density follows from density of \(\mathbb Z^2\subset\mathbb C^2\) (a polynomial vanishing there is zero by the univariate root bound twice) and surjectivity of the parametrization over \(\mathbb C\). Thus even the most generous reading of the claimed formula would imply \(P_2^2/P_1\in\mathbb Q(t)[P_1,P_2]\).

## Why the ratio is not a polynomial in the permitted series

Set \(t=e^{-s}\), \(s>0\). On the interval \(0<t<1\), the products converge and are positive. Using the convergent logarithm series and summing geometric series,
\[
 \log P_1(e^{-s})=\sum_{k\ge1}\frac{1}{k(e^{sk}-1)},\qquad
 \log(P_2/P_1)(e^{-s})=\sum_{k\ge1}\frac{1}{k}\,\frac{1}{4\sinh^2(sk/2)}.
\]
Now \(s/(e^{sk}-1)\le 1/k\) and \(s^2/[4\sinh^2(sk/2)]\le 1/k^2\); each tends to its respective upper bound as \(s\downarrow0\), for fixed \(k\). Dominated convergence therefore gives
\[
  s\log P_1(e^{-s})\longrightarrow\zeta(2),
  \qquad s^2\log P_2(e^{-s})\longrightarrow\zeta(3).
\]
A nonzero rational function \(f(e^{-s})\) has absolute value asymptotic to a nonzero constant times an integer power of \(s\), and its log absolute value is \(O(|\log s|)\).

More generally any nontrivial finite rational linear combination of distinct Laurent monomials \(P_2^{a}P_1^{b}\) has nonzero asymptotics from its lexicographically largest pair \((a,b)\): after dividing by that term including its coefficient, every other term tends to zero. Indeed a decrease in \(a\) dominates any fixed change in \(b\) and any rational factor at scale \(s^{-2}\), while for equal \(a\) a decrease in \(b\) dominates rational factors at scale \(s^{-1}\). In the proposed relation comparing \(P_2^2/P_1\) with a polynomial in \(P_1,P_2\), the Laurent monomial with pair \((2,-1)\) is distinct from all polynomial monomials and its coefficient cannot cancel. After merging exact duplicate exponent pairs the resulting finite Laurent combination is therefore impossible. The asymptotic argument applies to a formal rational-coefficient identity: clear rational denominators to get formal analytic power series on \(|t|<1\); their identity at zero implies equality for real \(t\) arbitrarily close to 1. This is an exact contradiction.

The conjecture permits only products of \(P_d\), not reciprocals. The failure is caused by the site's Hilbert function \(2m+1=2(m+1)-1\): dimension 2 controls the highest-degree term but does not force the lower coefficients in the binomial basis to be nonnegative. More generally, for a homogeneous finite-type site algebra \(A\), the same orbit argument yields an Euler transform with exponent \(\dim A_m\). The Hilbert polynomial of \(A\), expanded with integer coefficients in the basis \(\binom{m+j-1}{j-1}\), gives an exact finite product of integral, possibly negative, powers of the \(P_j\) times a rational function correcting finitely many degrees. Our example exhibits a necessary negative exponent already on a reduced irreducible site.

## Priority and scope

This is distinct from the affirmative single-row Conjecture 5.10. The exact-title and arXiv identifier screen for Conjecture 5.12 found no exact prior settlement in the searched sources. This is a limited screening claim, not a guarantee of priority.


## Supplement: the rationality iff dimension-zero clause is true

The formula is false as above, but the last clause of Conjecture 5.12 holds for every finite number of rows and every proper homogeneous invariant ideal over a characteristic-zero field. In fact, let
\[
R_a=K[x_{i,a}:i\ge1]\subset R=K[x_{i,a}:i\ge1,\;1\le a\le k].
\]
The following are equivalent:
1. Every stable isotypic series is rational.
2. The stable trivial-isotype series is rational.
3. \(I\cap R_a\ne0\) for every row \(a\).
4. \(\dim V(I)=0\), with value varieties defined over \(\overline K\) as in the source.

### Missing single-row equations force a nonrational trivial series

Coinvariants for the infinite group \(G=\operatorname{Sym}(\infty)\), or for the product of a tail group with a finite permutation group on fixed marks, are exact in characteristic zero, since they are filtered colimits of exact finite-group coinvariant functors. For the module \(R/I\), this graded coinvariant space is the corresponding stable block-invariant space of the finite truncations. Indeed in degree \(d\) the transition maps on coinvariants are eventually surjective: once at least \(d\) unmarked sites are present, any monomial in the next truncation can be moved by the tail group into those sites, keeping all marks fixed. Hence the dimensions stabilize to those of the direct limit. Finite-group invariants and coinvariants have equal dimensions by averaging.

If \(I\cap R_a=0\), the equivariant injection \(R_a\hookrightarrow R/I\) gives an injection on \(G\)-coinvariants. Thus the coefficients of \(H^{\mathrm{Sym}}(R/I;t)\) are at least the partition numbers \(p(d)\), the free one-row coefficients. The same exactness applied to \(R\twoheadrightarrow R/I\) bounds the coefficients above by those of \(P_k\). The latter is analytic on the unit disk, because its Euler product logarithm converges absolutely there. Therefore \(H^{\mathrm{Sym}}\) has radius of convergence at least 1. A rational series with radius at least 1 has at most polynomial coefficient growth, by partial fractions at its finitely many poles. But \(p(d)\) is not polynomially bounded: \(\sum_{d\le m(m+1)/2}p(d)\ge 2^m\), by the distinct-part partitions given by subsets of \(\{1,\ldots,m\}\). This proves \(2\Rightarrow3\).

### Nonzero equations in every row force all isotypic series to be rational

Write \(J_r^{(a)}\) for the ideal of \(R\) generated by the \((r+1)\)-variable Vandermondes of row \(a\), with \(J_0^{(a)}=R\). The alternating-exponent proof in the single-row note proves that a nonzero homogeneous symmetric ideal in one row contains \(J_r\) for some \(r\). It applies to each nonzero \(I\cap R_a\): choose a nonzero homogeneous polynomial in that row and apply the alternating sum on large finite sites within the row, all other rows absent. Thus (3) gives integers \(r_a\ge1\) with \(J_{r_a}^{(a)}\subseteq I\).

We give the all-rows extension of universal monic descent explicitly. Consider any ambient ring \(A\) formed from \(R\) by imposing a separate universal monic relation in some rows \(b\): adjoin fixed coefficient indeterminates \(c_{b,1},\ldots,c_{b,s_b}\) of degrees \(1,\ldots,s_b\), and impose \(f_b(x_{i,b})=0\) for every site, with \(f_b(T)=T^{s_b}+c_{b,1}T^{s_b-1}+\cdots+c_{b,s_b}\). Let \(U\) be the remaining rows. For a smooth graded equivariant \(A\)-module \(M\), finitely generated by finitely many orbits, assume \(J_{r_a}^{(a)}M=0\) for each \(a\in U\), where the ideals are extended to \(A\). For any fixed finite mark set \(F\) and subgroup \(P\le\operatorname{Sym}(F)\), let \(L=\operatorname{Sym}(\mathbb N\setminus F)\times P\). The assertion is that \(M_L\) has finite-dimensional degree pieces and a rational Hilbert series for all such data. We induct on \(\sum_{a\in U}r_a\), uniformly over choices of processed rows and their monic degrees.

These modules satisfy equivariant Noetherianity. To see the precise scope, before quotienting write the ambient polynomial ring as \(C[x_{i,a}]\), where \(C=K[\mathbf c]\) is a finite polynomial ring fixed by \(G\), hence Noetherian. Modules with a finite-index support for every vector and finite orbit generators are quotients of finite sums of free modules on ordered support placements. For supports of size \(s\), encode their basis vectors \((i_1,\ldots,i_s)\) by \(\prod_{j=1}^s y_{i_j}^j\) in an extra row. Every encoded monomial has the same total \(y\)-degree. For an equivariant submodule \(N\), take the invariant ideal it generates in \(C[x_{i,a},y_i]\), which is generated by finitely many \(G\)-orbits by Nagel–Römer [arXiv:1710.09247, Corollary 6.21(ii)](https://arxiv.org/pdf/1710.09247). A finite generating subset can be chosen from \(N\) by expanding any chosen finite ideal generators as finite sums of \(N\)-multiples. Its component of the fixed \(y\)-degree recovers exactly \(N\), with ordinary multipliers from \(C[x_{i,a}]\). This proves the asserted Noetherianity for finite sums and quotients, including the processed ambient rings \(A\).

If some \(r_a=0\) then \(M=0\). If \(U\) is empty, every row at each site has exponent bounded by its monic degree. Define commuting operations
\[
p_\alpha[m]=\Big[\prod_{a=1}^{k}x_{i,a}^{\alpha_a}m\Big],
\qquad
0\le\alpha_a<s_a,\quad \alpha\ne0,
\]
using an index \(i\) fresh for \(m\) and the fixed marks. As in the single-row proof, transpositions fixing the support give independence of the fresh index, enlarging the support is harmless, and pairwise distinct fresh choices give commutation. All operators descend to coinvariants and commute with the fixed coefficient variables. There are finitely many possible \(\alpha\). By monicity, every coefficient monomial can be expanded using only these bounded exponent vectors at each site. A finite orbit generating set of \(M\) yields finitely many tail-orbit representatives, because an ordered finite support has only finitely many patterns of meeting \(F\). Multiplying those representatives by the finitely many allowed monomials on their support and on \(F\), then applying fresh-site operators and coefficient multipliers, spans \(M_L\). Thus \(M_L\) is finite graded over the finite polynomial ring in the \(c_{b,j}\) and \(p_\alpha\) of positive degrees, and Hilbert–Serre applies.

Otherwise select \(a\in U\), \(r=r_a\ge1\), and let \(B\) process row \(a\) by adjoining its universal monic coefficients and equations. Put \(J=J_{r-1}^{(a)}A\), \(N=B\otimes_A M\), \(Q=M/JM\), and \(N'=B\otimes_A Q\). Let \(u:M\to N\) and \(u':Q\to N'\) be the natural maps. In row \(a\), for every \(r\)-element site set \(S\), write \(c^S\) for the coefficients of the polynomial with roots \(x_{i,a}\) for \(i\in S\). The \(A\)-linear map on \(A[c_{a,1},\ldots,c_{a,r}]\) that evaluates at \(c^S\) and multiplies by \(\Delta^{(a)}_S\) kills every defining relation of \(B\) modulo \(J_r^{(a)}A\): each new equation maps to a multiple of a Vandermonde on \(r+1\) sites, or zero when its site is in \(S\). Thus it factors to \(B\to A/J_r^{(a)}A\). Tensoring with \(M\) shows that multiplication by \(\Delta^{(a)}_S\) on \(M\) factors through \(u\). Therefore \(J\ker u=0\). On the other side, the adjugate of the \(r\times r\) coefficient Vandermonde matrix at those \(r\) sites gives \(\Delta_S^{(a)}(c_{a,j}-c^S_j)=0\) in \(B\), for every \(j\). Consequently \(\Delta_S^{(a)} b=\Delta_S^{(a)} b|_{c=c^S}\) comes from \(A\) for every \(b\in B\). So \(JN\subseteq\operatorname{im}u\), and the canonical reduction \(N\to N/JN=N'\) identifies \(\operatorname{coker}u\cong\operatorname{coker}u'\).

Every induction input is now strictly smaller. Both \(N,N'\) are finitely generated equivariantly over \(B\) and their unprocessed rows are \(U\setminus\{a\}\), with the other annihilators unchanged. The \(A\)-modules \(Q,\ker u,\ker u'\) have rank lowered from \(r\) to \(r-1\) in row \(a\), all other annihilators unchanged, and the two kernels are finitely generated by the equivariant Noetherianity just verified. Exact coinvariant Hilbert additivity computes \(h_L(\operatorname{coker}u)=h_L(N')-h_L(Q)+h_L(\ker u')\) and \(h_L(M)=h_L(N)+h_L(\ker u)-h_L(\operatorname{coker}u)\). This proves the induction without assuming that the cokernel is finite over \(A\).

Apply this to \(M=R/I\) with initially no processed rows. The rational series of marked-block coinvariants become the stable block-invariant series, as above. Young’s rule and stable Kostka inversion (source §5.4, where the linear inversion is independent of the special hypothesis \((\dagger)\)) express each stable isotypic series as a finite integer linear combination of the block series. Thus \(3\Rightarrow1\); \(1\Rightarrow2\) is immediate.

### Geometric equivalence for the stated value varieties

From (3), each row takes at most \(r_a\) distinct scalars in a point of \(V(I)(\overline K)\), since its \((r_a+1)\)-site Vandermonde vanishes. Therefore at most \(\prod_a r_a\) distinct tuples occur, proving \(3\Rightarrow4\).

For the converse, suppose \(I\cap R_a=0\) for some \(a\). Work over \(K_0=\overline K\); tensor flatness preserves the injection \(R_a\hookrightarrow R/I\) and the zero contraction. Localize \(R_{K_0}/I_{K_0}\) at all nonzero polynomials in the pure row \(a\), which gives a nonzero ring because the multiplicative set did not contain zero. Take a maximal ideal, its residue field, and then an algebraic closure \(\Omega\) of that field. The resulting \(\Omega\)-valued sequence \(p_i\in\Omega^k\) satisfies \(I\) and has pairwise distinct \(a\)-coordinates, since its entire pure row polynomial ring was injected into the field. Let \(Z\subset\mathbb A_\Omega^k\) be the closure of its sites; at least one irreducible component \(W\) has a Zariski-dense infinite subset of those sites. In detail, away from the other components \(W\) is open in \(Z\), and its nonempty relative open subsets there meet the dense set of sites. At least one component meets the sites infinitely, and that component is positive-dimensional and has infinitely many distinct \(a\)-coordinates.

Choose finitely many equivariant ideal generators \(f_1,\ldots,f_q\) of \(I_{K_0}\), possible by equivariant Noetherianity, and regard \(f_j\) as a polynomial in a fixed finite list of sites of length \(\ell_j\). The polynomial \(f_j\) vanishes on \(W^{\ell_j}\): it vanishes when the arguments are distinct sites in the dense set, since these are obtained by distinct index permutations of the original sequence. A dense subset of the positive-dimensional irreducible variety \(W\) remains dense upon deleting finitely many points. Therefore one may allow the final argument to vary over all of \(W\) with the other arguments fixed to distinct sites; repetition of this argument inductively allows all arguments in \(W\).

For clarity, descend this construction from \(\Omega\) to the stated \(K_0\) by finite algebraic data; no uncountability assumption on \(K_0\) is needed. Let \(g_1,\ldots,g_e\) be a monic Gröbner basis of the ideal defining \(W\) over \(\Omega\), for an elimination order eliminating every variable except coordinate \(a\). No basis leading monomial lies in \(\Omega[x_a]\): the elimination ideal is zero because coordinate \(a\) takes infinitely many values on \(W\). Retain the finitely many coefficients of the \(g_i\) and of Buchberger standard presentations of their S-polynomials. Retain also the coefficients of ordinary finite-variable Nullstellensatz certificates that some power of \(f_j\) belongs to the ideal generated by the \(\ell_j\) separate copies of the \(g_i\) on \(W^{\ell_j}\). These are finitely many elements of \(\Omega\). The \(K_0\)-subalgebra \(C_0\) generated by them is a nonzero finite-type algebra over the algebraically closed field \(K_0\), so a maximal ideal specializes \(C_0\) to \(K_0\). Under specialization the \(g_i\) retain their leading monomials because they are monic; the retained S-polynomial presentations remain valid within their monomial bounds, so the specialized list is a Gröbner basis. Its elimination ideal in \(K_0[x_a]\) is still zero, and its zero set \(W_0\) has infinitely many \(a\)-values: otherwise the polynomial with exactly those finitely many values as roots would have a power in the elimination ideal by the Nullstellensatz. The other retained certificates show \(f_j=0\) on \(W_0^{\ell_j}\).

Choose an infinite sequence of points in \(W_0(K_0)\) with distinct \(a\)-coordinates. The previous vanishing on every product ensures that every orbit of every \(f_j\) vanishes, so the sequence is in \(V(I)(K_0)\). Its value variety is positive-dimensional, since a zero-dimensional finite-type affine variety has finitely many geometric points. This proves the contrapositive \(4\Rightarrow3\) and establishes the exact rationality criterion claimed in the final clause of Conjecture 5.12, even though its specific formula is false.
