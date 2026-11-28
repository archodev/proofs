# Exactly 22 possible individual p²q-sided dice

**Source:** [Original problem](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/nonstandarddice.pdf).

**Status: complete**, for any positive number n of dice and all distinct primes p,q in the p²q branch. The original asks two branches (p²q and pqr); the arbitrary-n pqr branch is not claimed here. Gallian–Rusin, [Cyclotomic polynomials and nonstandard dice](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/nonstandarddice.pdf), Discrete Mathematics 27 (1979), pp. 245–259, ask at the end for the number of individual solution dice and the number of entire games; they speculate that p²q counts are independent of the prime choices. See [Chao–Gabel–Larson–Nasr, arXiv:2408.10331v2, Question 1.3](https://arxiv.org/html/2408.10331v2) and [Fiore–Nasr–Stone, arXiv:2606.20311v1 §1](https://arxiv.org/html/2606.20311v1) for the reprisal. Chao et al. §4 Theorem 4.6 treat n=2 only (8 unordered pairs and 15 constituent dice). The unequal square-sided games in the latter source and its Sections 5 and 6 are different. The 1979 result for prime powers does not cover p²q. Exact-title and source-specific searches found no prior identical arbitrary-n p²q result. This note answers both the individual-die and entire-game versions, and gives both ordered and unordered game counts.

## 1. Complete local classification

Let A=Φ_p=S_p(x), B=Φ_(p²)=S_p(x^p), C=Φ_q=S_q(x), U=Φ_(pq), and V=Φ_(p²q)=U(x^p), where S_m(x)=1+x+⋯+x^(m−1). For a nonstandard die its polynomial is Σ x^j over face labels j, with multiplicities. For a game of n dice with positive integer face labels having unchanged sum frequencies, the product is
\[
 x^n\bigl(ABCUV\bigr)^n.
\]
At zero each polynomial has order at least one, and their orders sum to n. Hence each has order exactly one. Their leading coefficients are positive integers with product one, so each is monic. Irreducibility of the cyclotomic factors over the integers applies factor by factor. At x=1 the values of A,B,C,U,V are p,p,q,1,1 respectively. Thus every candidate die of size p²q is
\[
 D_{i,a,b}=x A^i B^{2-i} C U^a V^b,\qquad i\in\{0,1,2\},\quad a,b\in\mathbb Z_{\ge0}.
\]
Dividing through by x, the exact nonnegativity criterion, independent of p,q, is
\[
 0\le a\le i+1,\qquad 0\le b\le 2-i+\mathbf 1_{a>0}. \tag{*}
\]
This gives twenty-two types: seven at i=0, eight at i=1, seven at i=2. Conversely each type occurs in a finite game (see Section 3).

**Sufficiency.** If b≤2−i, pair the b copies of V with B. Pair the a copies of U one each with i available A and one C, using AU=A(x^q), CU=C(x^p). The pair BV is B(x^q). If b=3−i, criterion (*) says a>0: instead pair one V with one U and C, since CUV=C(x^(p²)), then pair the remaining V with B and remaining U with A. Every factor in the resulting expression is a nonnegative geometric polynomial.

**Necessity of the bound on a.** The first coefficients of A,C,U are respectively +1,+1,−1, while B and V have zero degree-one coefficient. Thus [x](D/x)=i+1−a.

**Necessity of the bound on b when a≥1.** Set e=b−(2−i). Pair one U with C and the remaining a−1 U with A, giving
\[
 D/x=W(x)J(x^p),\quad
 W(x)=A(x)^{i-a+1}A(x^q)^{a-1},\quad
 J(y)=C(y)A(y)^{2-i}U(y)^b .
\]
Now J(0)=1 and [y]J=1−e. Suppose the bound fails, so e≥2. We find in some residue mod p a first nonzero monomial of W whose coefficient c_0 is strictly larger than the next coefficient c_1 at the p-step successor. Then the product's coefficient at the successor is c_1+(1−e)c_0<0, since there are no earlier W terms from this residue.

* If i=0 or 1, W is 1 or a single S_p(x^d), d=1 or q, so one may select the constant term, unique in its residue. If i=2 and both factors have the same shift d, select the central coefficient p of S_p(x^d)² at degree (p−1)d. It is unique in its residue: the index j of an exponent jd runs from 0 to 2p−2, and only j=p−1 is congruent to p−1 mod p.
* The remaining i=2 case is W=S_p(x)S_p(x^q). If q>p, the residue 0 has coefficients c_0=1 and c_1=0 at x^0 and x^p. If q<p, write p=kq+s, 0<s<q, and take j=kq<p. At x^j and x^(j+p), W counts v with 0≤qv≤j and j+1≤qv≤j+p, respectively. The counts are k+1 and k because floor((p+j)/q)=2k, and the cutoff v≤p−1 does not remove any of these (since (p+j)/q≤(2p−1)/2<p). Hence c_1<c_0 also in this case.

**Necessity of the bound on b when a=0.** Here we must exclude e=b−(2−i)≥1. Write T(x)=A(x)^i C(x), so D/x=T(x)(A(y)^{2-i}U(y)^b)|_(y=x^p). In a residue j with 0≤j<p, the coefficients of T at the first two indices j,j+p will be denoted c_0,c_1. The product's coefficient at j+p is c_1−e c_0.

For e≥2 we show there is always a residue with c_1<2c_0. If q>p choose j=p−1. Here c_0=binom(p−1+i,i) (the upper cutoffs of the S_p and S_q factors are not reached for such a coefficient), and c_1≤p^i (sum over the i bounded variables independently, with at most one contribution from the S_q coordinate). For i=0,1,2, p^i<2 binom(p−1+i,i). If q<p and i=0 choose j=0, giving (1,0). If q<p and i=1 choose j=p−1, as c_0=q>0 and the degree is less than 2p−1. If q<p and i=2 choose j=p−1. Reciprocity of T gives c_1=[x^(q−2)]T<[x^(p−1)]T=c_0: coefficients strictly increase up to p−1, since S_p² has coefficient j+1 in degree j≤p−1, and convolution with S_q preserves this strict increase throughout the same interval. Thus c_1−e c_0 is negative in every case.

It remains to exclude e=1. The identities for U reduce the expression to
\[
 D/x=\frac{(1-x^q)A(x)^{i+1}}{1-x^{p^2}}\,S_p(x^{pq})^b.
\]
Indeed A(y)^{2-i}U(y)^b=(1−y)S_p(y^q)^b/(1−y^p) when e=1, and (1−x^p)C(x)=(1−x^q)A(x). Write H=(1−x^q)A^(i+1), whose degree is q+(i+1)(p−1). We have H(1)=0 and H does not vanish at a primitive p²-th root (neither factor does). Therefore the sums of its coefficients in residue classes modulo p² are not all zero, and sum to zero; some residue sum is negative. At the last index through deg H in that residue, this sum equals the coefficient of H/(1−x^(p²)). If q>i+1, deg H<pq (the difference is (p−1)(q−i−1)>0), so the multiplier S_p(x^(pq))^b cannot affect it. Otherwise q≤i+1. If q<p, the strict inequalities c_1<c_0 in the preceding paragraph (i=1,2) already apply to e=1. The only remaining case is i=2,p=2,q=3; at x^4, before the first shift x^6 of the last multiplier, the coefficient of (1−x³)(1+x)³/(1−x⁴) is −3+1=−2. This completes the proof of (*).

## 2. Exact number of games for all n

Define
\[
 {\cal T}=\{(i,a,b): i=0,1,2,\ 0\le a\le i+1,\ 0\le b\le 2-i+\mathbf 1_{a>0}\}.
\]
For any n≥1, the complete list of games up to permuting the dice is given by the 22 nonnegative integer multiplicities m_(i,a,b) satisfying
\[
 \sum m_{i,a,b}=n,\qquad
 \sum i m_{i,a,b}=\sum a m_{i,a,b}=\sum b m_{i,a,b}=n.
\]
Indeed the product of dice has total exponent n in each of A, B, C, U, V if and only if these balances hold; the three corresponding remaining balances follow from Φ_p plus Φ_(p²) totaling two per die and Φ_q once per die. Irreducibility ensures separate triples are separate die multiset labelings. Therefore the exact unordered count is
\[
 g_n=[t^n u^n v^n w^n]\prod_{(i,a,b)\in{\cal T}}(1-t u^i v^a w^b)^{-1}. \tag{1}
\]
If the n dice are distinguished, the count is instead
\[
 \widehat g_n=[u^n v^n w^n]\left(\sum_{(i,a,b)\in{\cal T}}u^i v^a w^b\right)^n. \tag{2}
\]
For original Gallian–Rusin games the unordered convention applies, as in Chao et al. Table 4. Both (1) and (2) are explicit prime-independent formulas, using a fixed list of monomials and no trial of coefficient signs. For fixed n they can also be evaluated via a four-index O(n⁴) dynamic program, processing the 22 types by unbounded knapsack for (1), or ordered sequences for (2). The univariate series Σ g_n t^n is rational by Gordan's lemma and Hilbert–Serre: the nonnegative integer multiplicities satisfying the three homogeneous zero-offset balances form the affine semigroup of lattice points in a rational polyhedral cone, and grading by total multiplicity has finite-dimensional graded pieces. Formula (1) already specifies its exact coefficients without generating a Hilbert basis.

## 3. Every valid local type occurs in an actual finite game

For each of the three coordinates (i,a,b) independently, the set of offsets (i−1,a−1,b−1) realized by the 22 types includes the positive and negative standard unit vectors. They are (0,1,1),(2,1,1), (1,0,1),(1,2,1), (1,1,0),(1,1,2) in unshifted coordinates. Given any one die type, add copies of these types to balance its three offsets to zero. Each added die is valid, and zero total offset is precisely the frequency condition. Thus exactly 22 individual solution dice occur across all game sizes. Equations (1) and (2) give the genuinely arbitrary-n game statement, not just individual possibilities.

## 4. The exact 1979 conjecture and independent replay

The especially precise independent target appears at printed p. 259 (zero-index PDF page 14) of Gallian–Rusin's [1979 paper](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/nonstandarddice.pdf): they establish at least 22 individual solution dice of size p²q, and conjecture there are no others, with n unrestricted. Sections 1 and 3 above prove this exact conjecture. Section 2 additionally addresses the arbitrary-n game enumeration reprised in Chao et al. The two outputs are facets of a single result, not independent tallies. Subsequent exact searches for “22 solution dice,” the author pair and p²q yielded the original statement, but no matching proof; adjacent coefficient-convexity work concerns divisors of just x^(p²q)−1, not arbitrary powers or arbitrary n.

An independent pure Python replay compared every coefficient sign (using exact integer rational expansion through the reciprocal midpoint) with (*) for all 30 ordered distinct prime pairs p,q∈{2,3,5,7,11,13}, all i=0,1,2, 0≤a≤5, 0≤b≤8, totaling 4,860 exact comparisons; all passed. It then computed the following values for n=0,…,12 using independent dynamic programming:
- unordered: 1, 1, 8, 33, 136, 465, 1520, 4490, 12563, 32859, 81924, 194275, 442557;
- ordered: 1, 1, 15, 193, 2839, 44331, 730971, 12478845, 218929383, 3922160719, 71459232205, 1319972997795, 24663356441395.

The unordered sequence is an Ehrhart quasipolynomial of degree 18 for every n≥0: define the rational polytope by the 22 nonnegative multiplicities with sum 1 and three zero-offset balances; its nth dilation is exactly the game-count polytope. Its four equations are independent (the types include zero and plus/minus standard directions). It has a point with every multiplicity positive, since the sum of all 22 type vectors can be balanced by adding copies of the six opposite-coordinate types and scaling the resulting positive vector to have sum 1. Thus its affine dimension is 22−4=18.
