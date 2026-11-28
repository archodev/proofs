# Exact individual marking-coordinate degrees in marked order-polynomial pieces

**Primary source:** [original statement](https://arxiv.org/pdf/1206.4066).

**Scope:** Question 2: exact combinatorial coefficient and degree formula in one original marking coordinate on any fixed chamber, not a gap-coordinate approximation.

**Exact formula.** This is a signed but purely combinatorial formula on every fixed marking-order chamber, not the neighboring gap degree or a test that evaluates/interpolates \(\Omega\). Its input is the finite marked poset and the chamber order. It counts maps onto a chain of length at most \(|P|\); a specific elementary signed count diagnoses all cancellations between the two affected gaps. A second, ideal-state implementation avoids enumerating every profile and gives a polynomial-time algorithm in the number of order ideals. Exact small validation below.

**Scope/prior.** [Jochemko–Sanyal, arXiv:1206.4066, §2.4 Question 2, p. 7](https://arxiv.org/pdf/1206.4066); [catalog Q324](https://raw.githubusercontent.com/10m-u/open-problems-catalog/main/problems/mathematics/combinatorics-graph-theory-part-1.md), recorded open and citing Jochemko’s 2015 thesis §4.2.4, printed p. 73. The joint paper formulates this after the marked-chain case; a fixed relative marking order reduces the general case to a marked chain by adding that order on \(A\). [Jochemko–Menon, arXiv:2604.08394v2, Prop. 2.1/Thm. 1.3](https://arxiv.org/html/2604.08394v2#S2) gives an ideal-chain expansion and a criterion for positivity in adjacent gaps, not the original-coordinate cancellation formula below. Ordinary order-polynomial gap compression and ideal zeta matrices are known techniques (e.g. [Beck–Sanyal, Proposition 2.2 and Corollary 2.3](https://page.mi.fu-berlin.de/sanyal/teaching/crt/CRT-Book-Online.pdf)). Bounded exact-title/statement and targeted Diderot searches (homepage and Talia index did not match marked-order terms) did not locate this exact original-coordinate answer. This is not a guarantee against unindexed prior work.

## Theorem: compressed rank-profile formula

Let \(P\) be finite and \(\min P\cup\max P\subseteq A=\{a_0,\ldots,a_r\}\). Use a fixed total ordering \(x_0\le\cdots\le x_r\) on the marking values \(x_j=\lambda(a_j)\), compatible with \(P|_A\), and write \(g_j=x_j-x_{j-1}\) for \(j=1,\ldots,r\), and \(d=|P\setminus A|\). Let \(P^\sigma\) be \(P\) with the specified order adjoined on \(A\) and transitively closed. A strictly increasing assignment of marks realizes this order, and extensions on that chamber are exactly those on \(P^\sigma\). Both produce the same chamber polynomial.

For a vector \(b\in\mathbb Z_{\ge0}^r\) with \(\sum b_j\le d\), let \(C(b)\) count weakly order-preserving **surjections** \(f:P^\sigma\twoheadrightarrow [r+1+\sum b_j]\) with
\[
f(a_j)=j+1+\sum_{s=1}^{j} b_s \quad (0\le j\le r).
\]
Thus \(b_j\) is the number of nonempty levels strictly between \(a_{j-1}\) and \(a_j\). Each unmarked element may share a level with any mark consistent with \(P^\sigma\). This allowance is essential. Define \(C(b)=0\) outside the permitted range.

For \(1\le i<r\), fix nonnegative numbers \(B=(b_j)_{j\notin\{i,i+1\}}\) and \(\ell\ge0\) with \(\ell+\sum B\le d\). Define the **rank profile** \(c_{B,\ell}(k)\), \(0\le k\le\ell\), as \(C(b)\) with \(b_i=k\), \(b_{i+1}=\ell-k\), and other entries given by \(B\). Then
\[
\boxed{\deg_{x_i}\Omega_{P,A}^{\sigma}
  =\max\big\{h:\;\exists B,\ell\ge h,\quad
        \sum_{k=0}^{h}(-1)^{h-k}\binom hk\,c_{B,\ell}(k)\ne0\big\}.}
\tag{*}
\]
In words, the degree is the largest size \(h\) for which some compressed chain profile has a signed imbalance. Count pairs of a surjection of the indicated profile and a subset of \([h]\) of size \(k\), with positive sign if \(h-k\) is even and negative otherwise. The input and certificates involve chain level ranks and order relations only. A profile in which just one \(k\) is feasible, or all feasible \(k\) have the same parity, gives degree at least \(\ell\) by taking \(h=\ell\); the naive upper bound is the biggest attainable \(\ell\). More generally, take the largest nonvanishing order of the binomial differences across the count profiles, not of the original extension counts. The maximum has at least an \(h=0\) term because some weak extension exists and \(\Omega\) is not the zero polynomial.

### Proof

For strictly increasing integer marks, compress the image of any extension \(\widehat\lambda\) to its occupied levels in increasing order. Every marked level is occupied. There are no occupied levels outside the extreme marks, because every element lies above some minimum and below some maximum and those elements are marked. Compression gives precisely one surjection counted by \(C(b)\). Conversely choose \(b_j\) occupied levels from the \(g_j-1\) interior integer levels of gap \(j\); the compressed surjection then uniquely recovers the extension. Thus
\[
\Omega_{P,A}^\sigma=\sum_b C(b)\prod_{j=1}^{r}\binom{g_j-1}{b_j}.
\tag{1}
\]
Initially this holds on positive integer gaps; these are Zariski dense in the \(r\) independent gap variables. Translation by the first mark does not change counts. Hence this is the chamber polynomial, also on the closed chamber by polynomial agreement with the known polynomial piece (no assertion that the positive-gap compression continues to be a bijection on the tied walls).

Fix \(i\) interior, let \(X=g_i-1\) and \(Y=g_i+g_{i+1}-2\). Replacing \(x_i\) by \(X=x_i-x_{i-1}-1\) while holding all other \(x_j\) fixed is a translation. The variables \(Y\) and the \(g_j-1\) for \(j\notin\{i,i+1\}\), together with the irrelevant absolute translation \(x_0\), are an independent affine coordinate system on the other \(x_j\)'s. Each of the two affected binomial factors is expanded simultaneously, using auxiliary indeterminates \(s,t\):
\[
(1+s)^X(1+t)^{Y-X}
=\sum_{h\ge0}\binom Xh (s-t)^h (1+t)^{Y-h}.
\tag{2}
\]
As a formal identity the summands begin in total \((s,t)\)-degree \(h\), so coefficient extraction is finite. It follows by applying the binomial theorem to \(1+(s-t)/(1+t)\). Equivalently verify at all integers \(0\le X\le Y\) and extend the coefficient identity as polynomials. Comparing \(s^k t^{\ell-k}\) shows that the contribution at a given \(h\) is
\[
(-1)^{h-k}\binom hk\binom{Y-h}{\ell-h},
\]
with the convention it vanishes unless \(k\le h\le\ell\). Substituting in (1) gives
\[
\Omega_{P,A}^\sigma
=\sum_{h=0}^{d}\binom Xh
  \sum_{B,\,\ell\ge h}
   \Big(\sum_{k=0}^{h}(-1)^{h-k}\binom hk\,c_{B,\ell}(k)\Big)
    \binom{Y-h}{\ell-h}\prod_{j\notin\{i,i+1\}}\binom{g_j-1}{b_j}.
\tag{3}
\]
For each fixed \(h\), the products in the inner sum are independent: in each independent variable the generalized binomial polynomials have distinct consecutive degrees and nonzero leading coefficients, and their tensor products are a basis. The shift \(Y-h\) is a fixed translation for that inner sum; it does not affect independence. Thus the coefficient of \(\binom Xh\) is identically zero iff all listed signed counts are zero. Finally the degree in \(X\) is the largest \(h\) whose binomial coefficient survives, since \(\binom Xh\) has degree \(h\) and leading coefficient \(1/h!\). This proves (*), including exact cancellations.

### Endpoint and boundary scope

For \(x_0\) only \(g_1\) varies, and for \(x_r\) only \(g_r\) varies; (1) yields degrees \(\max\{b_1:C(b)>0\}\) and \(\max\{b_r:C(b)>0\}\), respectively. Those recover the known adjacent-gap count \(|P\setminus(\downarrow a_{j-1}\cup\uparrow a_j)|\), with order ideals and filters in \(P^\sigma\). No element in either of the two excluded sets can be in an interior gap level, and all other elements can occupy distinct levels there simultaneously: choose a linear extension of the three consecutive pieces \(\downarrow a_{j-1},P\setminus(\downarrow a_{j-1}\cup\uparrow a_j),\uparrow a_j\); the lower ideal and upper filter ensure this is possible. The marks at the cuts are respectively last and first in the end pieces. For a constant count the degree is zero, including the vacuous one-mark case. On a face requiring some original marks to coincide, separate variation of a tied variable is not intrinsic to the restricted polynomial; the theorem answers the ambient chamber polynomial. If a common tied-group coordinate is wanted, identify tied marks and quotient the resulting preorder by its strongly connected components before applying the formula with the ordered groups as marks.

### Structural upper bound and explicit cancellation example

Put \(S_i=P^\sigma\setminus(\downarrow a_{i-1}\cup\uparrow a_{i+1})\), so \(S_i\) contains \(a_i\) and no other mark. Denote by \(K_i\) the component of \(a_i\) in the undirected comparability graph induced on \(S_i\). Then \(\deg_{x_i}\Omega^\sigma \le |K_i|-1\). To see this, group extensions by the ideal \(I\) of elements at values \(\le x_{i-1}\) and the ideal \(J\) of elements at values \(\le x_{i+1}-1\). Pair choices are independent of \(x_i\) as a chamber range. The central assignments are precisely the extensions on \(J\setminus I\subseteq S_i\) to the fixed integer interval \([x_{i-1}+1,x_{i+1}-1]\) with \(a_i\) assigned \(x_i\); no relation crossing the cut constrains the respective numerical assignments further because the values on the blocks are strictly ordered. Components not containing \(a_i\) contribute factors independent of \(x_i\). The component containing it has polynomial degree in \(x_i\) at most its number of unmarked elements by (1), applied with artificial end marks on the central interval. Strict positive gaps for these artificial marks suffice for the polynomial identity. Every such component is contained in \(K_i\), so summing over the cuts proves the bound.

The bound is not always exact. Take the diamond \(b<l<a,z<r<c\) where \(a\) and \(z\) are incomparable, and mark \(b=0,a=t,c=N\). The connected active unmarked elements are \(l,z,r\), yet
\[
\Omega(t)=\sum_{u=0}^{t}\sum_{v=t}^{N}(v-u+1)
=\frac{N+2}{2}(t+1)(N-t+1)
\]
has degree two. For \(\ell=3\) and no outside gaps the profile of linear extensions is \((0,1,1,0)\); its order-three signed count is zero while its order-two signed count is \(-1\), agreeing with (*). This rules out a formula that just counts reachable active elements.

## Ideal-state algorithm and local witness description

For each \(j=0,\ldots,r\), let \(\mathcal I_j\) be the ideals of \(P^\sigma\) containing exactly marked prefix \(\{a_0,\ldots,a_j\}\). Put \(\mathcal I_{-1}=\{\varnothing\}\) and \(\mathcal I_r=\{P\}\) (every maximal element is marked). Write \(Z_j(I,J)=[I\subseteq J]\) for the zeta matrix on \(\mathcal I_j\), \(N_j=Z_j-\mathrm{Id}\) for strict inclusion, and \(R_j(I,J)=[I\subseteq J]\) for the marker transition from \(\mathcal I_{j-1}\) to \(\mathcal I_j\). At a marked level the transition adds \(a_j\), and may also add any unmarked elements assigned exactly that level. For every unmarked value the transfer is \(Z_j\); equality corresponds to a skipped value. This gives
\[
\Omega^\sigma= R_0\, Z_0^{g_1-1}R_1\, Z_1^{g_2-1}\cdots R_{r-1}Z_{r-1}^{g_r-1}R_r.
\]
The endpoint matrices have outer dimension one. The central transfer for changing \(x_i\) is \(Z_{i-1}^X R_i Z_i^{Y-X}\). Since the operators of multiplication by \(Z_{i-1}\) on the left and \(Z_i\) on the right commute, the same binomial identity gives
\[
Z_{i-1}^X R_i Z_i^{Y-X}=\sum_h \binom Xh D_h Z_i^{Y-h},\quad
D_0=R_i,\quad D_{h+1}=N_{i-1}D_h-D_hN_i .
\]
The entry \(D_h(I,J)\) is zero if \(I\nsubseteq J\); otherwise it is the signed count of surjections \(f:J\setminus I\twoheadrightarrow[h+1]\), weighted \((-1)^{h+1-f(a_i)}\binom h{f(a_i)-1}\). This follows by reading a strict inclusion step as a nonempty layer and the marker transition as the layer containing \(a_i\). The possible outside row/column vectors are obtained by selecting exponents of the strict-inclusion matrices in each independent binomial factor. On the left start at \(R_0\), repeatedly take the linear span of \(uN_j^q\) for each current row and \(0\le q\le d\), then apply \(R_{j+1}\), stopping at \(\mathcal I_{i-1}\) **before** the missing central factor. Analogous backward spans on the right start at \(R_r\), applying preceding matrices and powers in reverse order, finishing with closure under \(N_i\) powers for the \(Y-h\) factor. With bases \(U,V\) of these two spaces (respectively rows and columns), the degree is \(\max\{h:UD_hV\ne0\}\). One need not expand all tuples \(B\) to compute it. Enumerating ideals, exact row reduction, and the recurrence give a number of arithmetic operations polynomial in \(|P|\) and the number of ideals, which in general is exponential in \(|P|\). This is not an input-polynomial claim.

## Exact validation

Exhaustively generated comparable-edge subsets on naturally labeled interior vertices for all \(3\le |P|\le6\), added the global minimum and maximum, took transitive closure and deduplicated exact relation matrices. Marked endpoints and every nonempty choice of interior marks, first checking every interior target. 656 poset/marking cases, 1,373 interior targets. Evaluated the formula and independently counted original extensions by recursive integer assignments at 23,927 grid points. For each target with \(d\) unmarked elements also computed the actual coordinate degree by exact finite differences of those **independently brute-forced checks**: sample \(X=0,\ldots,d\), \(Y=d,\ldots,2d\), and each independent outer gap from \(1,\ldots,d+1\); bounds from total degree \(d\) guarantee this grid detects every nonzero coefficient polynomial. All agreed. A further 60 random posets of 7–9 vertices with up to four unmarked elements gave 189 additional targets and 2,079 exact point comparisons, all matching. These are crosschecks; the theorem is (1)–(3), not inferred by numerical reconstruction.

Minimal replay: for each nonnegative vector \(b\) with \(\sum b_j\le d\), enumerate integer assignments to \(P\setminus A\) in \(\{1,\ldots,r+1+\sum b_j\}\), fix each marked rank as above, reject any comparable-pair violation and assignments missing any level, and count \(C(b)\). Compute (*) with ordinary exact integer binomials; for the checking grid independently enumerate actual assignments to the interval between first and last marks and do not require surjectivity.

### Direct check on the closed chamber
For independent clarity, agreement of (1) with actual counts also holds on tied walls, without any assumption on whether a piecewise-polynomial theorem includes its boundaries. Naturally label \(P^\sigma\) with distinct labels increasing along the order. Sort any weak extension by value, breaking equalities by these labels; this is a unique linear extension of \(P^\sigma\). Conversely the value sequence on a linear extension must be weakly increasing with a strict increase at each label descent. For the block between successive mark elements in that extension, suppose \(u\) unmarked elements and \(v\) label descents (including adjacent transitions to the endpoint marks). The value difference is \(g_j\), and the number of assignments on that block is \(\binom{g_j-v+u}{u}\) by subtracting all required strict increments and distributing the remaining increments. Since the endpoint marks have increasing labels, not every one of the \(u+1\) transitions can be a descent, so \(v\le u\). Thus for **all** \(g_j\ge0\) the top index is nonnegative, and when \(g_j<v\) this binomial is zero exactly as required. The product over the blocks, summed over all linear extensions, is therefore a polynomial agreeing with actual lattice counts on the entire weakly ordered chamber. It agrees with (1) on strictly positive gaps and hence identically. (On a lower-dimensional tie face, varying one tied variable alone is still not intrinsic to the restricted polynomial.)
