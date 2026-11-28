# All three-prime square-sided dice allocations

**Source:** [Original problem](https://arxiv.org/html/2606.20311v1#S6).

**Status: complete**, every allocation, for every triple of distinct primes. Target: Fiore–Nasr–Stone, [arXiv:2606.20311v1 §6](https://arxiv.org/html/2606.20311v1#S6), explicitly studies when two standard pqr-sided dice can be replaced by dice on (pq)² and r² faces, and provides Table 2 and Conjecture 6.8 as its proposed classification. The literal negativity conjecture was previously disproved by a single odd midpoint example (3,5,11), [TruReTuring computerized proof](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Factorization/Cyclotomic/FioreNasrStoneMidpointRefutation.html), October 11, 2026. That proof explicitly does not give the corrected classification. This note does not claim the prior refutation as novel. The complete parameter classification below is distinct, including the exact midpoint numerical semigroup criterion and the two other conditional allocations, as well as rejection of every other allocation. Targeted exact searches found no prior full classification. The distinct Li work on Conjecture 5.7 is not a three-prime classification.

## 1. Statement, indexing, and automatic cases

Write S_j(x)=1+x+⋯+x^(j−1). Suppress the leading x in each die polynomial throughout the proof, so the target product is S_(pqr)(x)². **Index by the r²-sided die B**, as opposed to source Table 2's A index. In formulas below B_abcd=Φ_r² Φ_(pq)^a Φ_(pr)^b Φ_(qr)^c Φ_(pqr)^d and A denotes its complementary factor, with Φ_p²Φ_q² and the complementary mixed exponents. All primes are distinct, all exponents 0,1,2.

Each valid pair is one of the following:

| B exponent tuple (a,b,c,d) | Condition |
| --- | --- |
| 0000, 0010, 0020, 0100, 0110, 0111, 0121, 0200, 0211, 0222 | Always |
| 0011 | p=2 and r≡1 mod 2q |
| 0101 | q=2 and r≡1 mod 2p |
| 1111 | r∈⟨p,q⟩, i.e. r=up+vq for nonnegative integers u,v |

There are exactly ten unconditional allocations; the source Table 2 repeats A2112. Conditions for B0011/B0101 imply the midpoint condition, but identify additional distinct allocations. Since p and q cannot both be 2, there are 10, 11, or 12 total pairs, with exact conditions above.

To see all possible dice are allocations, compare their monic positive-integer polynomials against the cyclotomic factorization of x² S_(pqr)²; both vanish to order exactly one at zero. At x=1 the three prime factors Φ_p,Φ_q,Φ_r have values p,q,r, all mixed-index factors have value 1. Hence the square size of each die forces exactly the specified prime factors. Unique factorization then gives complementary exponents.

In the rational product for B, exponents of the factors 1−x^j at j=1,p,q,r,pq,pr,qr,pqr are, respectively,
\[
 e=(s-2,\ d-a-b,\ d-a-c,\ 2+d-b-c,\ a-d,\ b-d,\ c-d,\ d),\qquad s=a+b+c-d.
\]
The corresponding exponents for A are e_A=(−2,0,0,0,0,0,0,2)−e. In particular s must lie in [0,2] for both linear coefficients to be nonnegative. Exactly 45 of 81 tuples survive; modulo the symmetry that exchanges p↔q and b↔c, take b≤c without imposing any order on the numerical primes. The 29 representatives are
\[
0000,0010,0011,0020,0021,0022,0110,0111,0112,0121,0122,0222,
1000,1001,1010,1011,1012,1021,1022,1111,1112,1122,
2000,2001,2002,2011,2012,2022,2112.
\]
These are individually settled below.

The ten unconditional allocations follow by taking B=S_r(x^u)S_r(x^v) for the ten unordered pairs with repetition from {1,p,q,pq}. For either u or v, writing S_(pqr)(x)=S_u(x) S_r(x^u) S_(pq/u)(x^(ur)) shows that its complementary quotient is also nonnegative. The resulting exponent tuples are precisely those listed.

## 2. Period lemma and both conditional families

**Residue lemma.** Let H be a real polynomial of degree D with H(1)=0 and H not divisible by 1−x^m. Then H/(1−x^m) has a negative coefficient by degree D. If H is reciprocal then the same holds for H/(1−x^m)². Indeed the sums of coefficients by residue classes mod m are not all zero, add to zero, and hence one is strictly negative. In the first quotient this sum is the coefficient at the last index of its residue at most D. In the squared quotient use the last indices in the chosen and reflected residue classes under j↦D−j; reciprocity makes their two coefficients the sums of the same H-coefficients with respective weights (k−i+1) and (i+1), where the residue has k+1 indices and i=0,…,k. Their sum is (k+2) times the negative residue sum. Nondivisibility is often witnessed by evaluating at a root of unity whose order divides m.

**Midpoint B1111.** A1111 is nonnegative since it equals Φ_p(x) Φ_q(x) Φ_p(x^r) Φ_q(x^(pr)). For B,
\[
 B_{1111}=S_r(x^{pq})\,K,\qquad
 K=\frac{(1-x^r)(1-x^{pq})}{(1-x^p)(1-x^q)}.
\]
If r=up+vq, split 1−x^r=(1−x^(up))+x^(up)(1−x^(vq)); cancel each factor with its corresponding denominator, and pair 1−x^pq with the other denominator. This writes K as the sum of two products of geometric polynomials, so B is nonnegative. Conversely if r is not in the semigroup, then r<pq: for any integer n≥pq choose the representative 0≤v<p with vq≡n mod p, and n−vq≥0. At x^r in B the shifted factor S_r(x^(pq)) does not contribute; the coefficient is N_(p,q)(r)−N_(p,q)(0)=−1, where N counts nonnegative representations. This gives exactly the stated condition, correcting source Lemma 6.6's claimed restriction to even p or q.

**B0011.** Its complementary A2211 is A2211=Φ_p(x^r) Φ_q(x^p) S_(pq)(x^r), nonnegative. Directly,
\[
 B_{0011}=S_r(x^{pq})\frac{S_r(x)^2}{S_r(x^p)}
 =\frac{(1-x^p)S_r(x)^2}{1-x^{pq}}\frac{1-x^{pqr}}{1-x^{pr}}.
\]
If p>2, the numerator H=(1−x^p)S_r² has degree p+2r−2<pr and does not vanish at a primitive pq-th root. H(1)=0. The unweighted residue lemma produces a negative coefficient before pr, so the last factor cannot affect it.

If p=2, let L=2q. Since r is odd,
\[
 B_{0011}=S_r(x^L) F(x),\qquad
 F=\frac{(1+x)(1-x^r)}{(1-x)(1+x^r)}.
\]
The coefficients of F are f(0)=1; f(jr)=0 for j>0; and on the interval jr+1,…,(j+1)r−1 they are 2(−1)^j. This follows from expanding the second factor as 1+2Σ_(j≥1)(−1)^j x^(jr). If r<L, coefficient x^(r+1) is −2, or −1 at r+1=L. Assume r>L. In degrees through 2r−1, the finite multiplier S_r(x^L) acts as 1/(1−x^L). At the last index of each residue mod L at most 2r−1, the coefficient is twice the difference of its counts in [1,r−1] and [r+1,2r−1], plus 1 only in residue 0. Any negative difference stays negative; since the differences sum to 0, positivity forces equality of the count vectors. They differ by a cyclic shift of r, coprime to L, so the first vector must be constant. This holds only when L divides r−1. Conversely suppose L divides r−1. Each whole positive and following negative block has the same number of terms in each residue mod L. Thus all running sums in each residue starting at 0 are nonnegative, since they rise and then fall back to zero in each pair of blocks (with the constant term contributing an extra 1 in residue zero). Before the window of r terms in S_r(x^L) is full, coefficients are exactly those running sums. After the initial term exits, each coefficient is a sum of one full r-term period of the signed sequence in that residue: progression step L cycles through all r residues of its parity mod 2r, with equally many +2 and −2 and one zero. This sum is zero. Therefore B is nonnegative exactly when p=2 and r≡1 mod 2q. Exchanging p and q proves the B0101 line.

## 3. Twenty rejected representatives: witnesses

Throughout set L=pq when used and N(n)=[x^n]1/[(1−x^p)(1−x^q)]. The equality N(n+L)=N(n)+1 for n≥0 follows by counting the integers v in one fixed residue class mod p up to floor(n/q), that upper bound rising by exactly p. In particular N(0)=1 and N(s)≤1 for 0≤s<L. If the target coefficient is in degree <2r, integral powers of 1−x^(pr), 1−x^(qr), and 1−x^(pqr) do not affect it.

### 3.1 Small-degree witnesses for ten representative B polynomials

* B1021, B1122, B2022 have [x^r]B<0 directly from e: among the denominator shifts at degrees ≤r, all exponents are multiples of q and there is no factor 1−x. Since r is not divisible by q, their base contributes zero, and the numerator (1−x^r) to a positive power contributes its negative linear term at x^r.
* B1001 and B2002 agree through degrees <2r with S_r²(1−x^r)^j, j=1 and 2 respectively. At x^(2r−1), this is −jr, since S_r² has degree 2r−2 and its middle coefficient is r.
* B1011, B1112, B2012 agree through degrees <2r with (1−x^r)^j/[(1−x)(1−x^M)], for (j,M)=(2,q),(2,L),(3,q), respectively. Write r=kM+s, 0<s<M, and evaluate at r+kM<2r, giving (2k+1)−j(k+1)<0.
* B2112 agrees through degrees <2r with (1−x^r)^2/[(1−x^p)(1−x^q)]. Write r=kL+s, 0<s<L, and evaluate at r+kL<2r, giving 2k+N(s)−2(k+1)<0.
* B1012 agrees through degrees <2r with (1−x^r)^3 W, W=S_p/[(1−x)(1−x^L)]. If r<p, use t=r−1 and compare W[r+t]≤2r and W[t]=r. Otherwise write r=kL+s with 0<s<L. If s≥p, choose t=kL+p−1<r; then W[t]=p(k+1) and W[r+t]≤p(2k+2), by counting at most 2k+2 geometric translates of S_p/(1−x), each with coefficient ≤p. If s<p and k≥1, choose t=kL; then W[t]=kp+1, W[r+t]=2kp+s+1≤(2k+1)p. In each case W[r+t]−3W[t]<0.

### 3.2 Five rejected pairs where a complementary A witness helps

* For B1000 and B2001, if r<min(p,q) then [x^r]B is 1−j<0, with j=2 or 3 from e_r. Otherwise assume p=min(p,q)<r. By e_A the two complementary A polynomials are
\[
 \frac{(1-x^q)S_p(x)}{1-x^{pq}} \, T(x^r),
\]
where respectively T=S_(pq)^2 and T=S_p S_q S_(pq). In either case T has nonnegative coefficients and constant 1. Choose j∈[0,p−1] such that (q+j) mod r is outside [0,p−1]. It exists because a nonempty proper interval modulo prime r cannot be invariant under the nonzero shift q. The degree q+j<pq sees no denominator shift by pq, the unshifted term vanishes there, and the subtracted x^q term is at least 1, proving negativity.
* For B1010 and B2011, if r∉⟨p,q⟩ we know r<pq; then [x^r]B is respectively −1 and −2 directly from the rational exponents, since r has no nonnegative representation by p,q. Otherwise r≥p+q, because primality and distinctness require both generators in a representation. The two complementary A polynomials agree through n=p+q−1 with S_p S_q(1−x^q), so at n their coefficient is −[x^(p−1)]S_p S_q<0. All other shifts in the rational expression are at least min(r,pq)>n.
* For B2000, if r∉⟨p,q⟩ then [x^r]B=−2 as it is K² with K from the midpoint above. Otherwise r≥p+q and take p<q by symmetry just for this case. Its complementary A agrees through n=p+q−1 with S_p²(1−x^q)². At n the unshifted term is zero, the double shift is absent, and the x^q shift gives −2p.

### 3.3 Five remaining universal rejections

**B0122.** Its formula is
\[
 B_{0122}=\frac{(1-x^r)S_p}{(1-x^L)^2}\frac{(1-x^{pqr})^2}{1-x^{pr}} .
\]
Choose j∈[0,p−1] such that (r+j) mod L lies outside [0,p−1]. The interval is not invariant under shift by r, coprime to L. Since r+j<pr, the coefficient is negative: the unshifted term is zero in that residue, while the shifted term is minus the positive coefficient at j.

**B0021.** Its formula is
\[
 B_{0021}=\frac{(1-x^r)S_p(x)S_r(x^q)}{1-x^L}\,S_q(x^{pr}).
\]
If p>q+1, deg H<pr for H=(1−x^r)S_p(x)S_r(x^q), the difference being (r−1)(p−q−1). At a primitive pq-th root all three factors of H are nonzero (the input to S_r has order p), and H(1)=0. The residue lemma gives negativity before pr. If p<q, choose j∈[0,p−1] with (r+j) mod q outside [0,p−1]. The unshifted term has support only in those residues, hence coefficient at r+j<pr is negative as in B0122. The only remaining p>q case is p=3,q=2. Set f=S_3/[(1−x²)(1−x⁶)], so at 2r+1<3r, B's coefficient is f[2r+1]−f[r+1]−f[1]. For n=2h+1 one has f[n]=floor(h/3)+1, and for n=2h it is floor(h/3)+floor((h−1)/3)+2. Since r=6k±1, this coefficient is −2 in both classes.

**B0022.** Write
\[
 B_{0022}=\frac{H}{(1-x^L)^2}S_q(x^{pr})^2,\qquad H=S_p^2(1-x^r)^2.
\]
If p,r≥3, their distinctness gives deg H=2(p+r)−2<pr. H is reciprocal, vanishes at 1, and is nonzero at a primitive pq-th root. The squared residue lemma gives negativity. If r=2, use H=(1+x)^2(1−x^p)^2; at p+1<min(pr,L) the coefficient is −4. If p=2, write r=kL+s (L=2q, s odd) and W=(1+x)²/(1−x^L)². For s≠1, take t=kL<r, giving W[r+t]=0 and W[t]>0 by residues. For s=1 we have k≥1; take t=(k−1)L+1<r. Then W[r+t]=W[t]=2k. In either case the coefficient of B at r+t<2r=pr is W[r+t]−2W[t]<0.

**B0112.** This tuple is symmetric in p,q, so take p<q. Set
\[
 B_{0112}=\frac{H}{(1-x^L)^2}S_q(x^{pr})S_p(x^{qr}),\qquad H=S_p S_q(1-x^r)^2.
\]
If r<p<q, use H=S_r²(1−x^p)(1−x^q). At n=max(p,2r−1), the unshifted term is zero, the x^p shift is strictly negative, the x^q shift is nonpositive, and the joint shift is absent as p+q>n. This exponent is below min(pr,qr,L). If p<r<q, take n=2r−1<min(pr,qr,L) and use H=S_p S_q(1−x^r)²: the unshifted term is ≤p and [x^(r−1)]S_p S_q=p, giving a negative coefficient. If p<q<r and p≥3, deg H=2r+p+q−2<pr (for p=3 use distinct odd q,r, so r≥q+2); now use the squared residue lemma, as H is reciprocal, vanishes at 1 and is nonzero at a primitive pq-th root. Finally let p=2<q<r and write r=kL+s, L=2q, s odd. Put W=(1+x)S_q/(1−x^L)², with basic support [0,q] in each block, coefficients 1 at the two endpoints and 2 in the interior before multiplication by the block weight. If s>q choose t=kL; if 3≤s≤q choose t=q+1−s. In either case t<r, W[t]>0, and W[r+t]=0. If s=1 choose t=(k−1)L+(q−1), valid since k≥1; then W[r+t]=W[t]=2k. Thus r+t<2r=pr gives W[r+t]−2W[t]<0.

**B1022.** Here
\[
 B_{1022} = (1-x^r)^2 W S_q(x^{pr})^2,\qquad
 W=\frac{S_p}{(1-x^q)(1-x^L)}
 =\frac{S_p(x)S_p(x^q)}{(1-x^L)^2}.
\]
If r<q, choose t=0, with W[r]≤1 and W[0]=1. If r>q and p<q, take t∈[0,p−1] such that (r+t) mod q is outside [0,p−1]; then t<r, W[t]>0, W[r+t]=0. Now assume p>q and r>q. If r<p, write r=kq+s with 0<s<q and choose t=kq<r, so both t and r+t are below L. Then W[t]=k+1 and W[r+t]≤2k+1. If p<r<L, write p=kq+s₀ with 0<s₀<q. For residues z∈[0,s₀−1], S_p has k+1 terms of residue z modulo q, while for other residues it has k. Choose z in that interval such that (r+z) mod q is outside, and take t=kq+z<p<r. Then W[t]=k+1, and W[r+t]≤2k since r+t<2L and each of the at most two contributions from 1/(1−x^L) uses a residue with at most k terms. All these cases give W[r+t]−2W[t]<0 before the first remote exponent pr. If r>L, use H=(1−x^r)^2 S_p(x)S_p(x^q), which is reciprocal and has degree 2r+(p−1)(q+1)<pr: indeed p>q≥2, so (p−2)pq≥(p−1)(q+1), with equality only at p=3,q=2. H does not vanish at a primitive q-th root (there S_p(x^q)=p and the other factors are nonzero), so the squared residue lemma gives negativity before pr. This finishes the table.

## 4. Exact replay and priority

A coefficientwise replay can expand each product via its eight rational exponents through the reciprocal midpoint using integer arithmetic, retaining the first negative coefficient or reporting a solution. An independent JavaScript replay checked all 360 prime choices with p<q and p,q,r≤29 (no order restriction on r), and all 81 allocations in each case, finding exactly the stated pattern. The finite replay is not needed for the proof.

Known exact prior is the TruReTuring refutation of the midpoint universal assertion only; it explicitly leaves all other cases and corrected classification outside its theorem. The source's duplicated unconditional row and lone conditional midpoint row do not give this table. This is one complete classification for the already disproved C6.8.

Final independent C++ integer replay confirmed all 360 triples: 299 with exactly 10 pairs, 55 with exactly 11, and 6 with exactly 12. The [TruReTuring problem page](https://the-omega-institute.github.io/trureturing-mdbook/Problems/fiore-nasr-stone-2026-midpoint-negativity.html) explicitly labels a corrected necessary-and-sufficient midpoint condition and the classification of the other exponent tuples as open after its counterexample. These are exactly the two gaps the proof here closes.
