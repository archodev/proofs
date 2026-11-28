# All two-prime square-sided dice allocations

**Source:** [Original problem](https://arxiv.org/html/2606.20311v1).

**Status: complete classification for all distinct primes p and q.** Fiore–Nasr–Stone, [Dice Relabeling using Square-Sided Dice, arXiv:2606.20311v1](https://arxiv.org/html/2606.20311v1#S5), Problem 5.13 asks, literally, “Can one find a pair of [p²q²]- and [p²]-sided dice which are [(2,p²q)]-solution?” Its next sentences propose classifying two families of 18 cyclotomic allocations. The literal existence alone is already a corollary of the paper's Theorem 4.1 with a=p, b=pq. The new content here is determining exactly which allocations work, for every p,q: there are precisely ten pairs. The text misses a third family of nine candidate allocations, four of which work, and its displayed factors need complementary exponents to multiply to the desired frequency polynomial. Our proof covers all 27 candidates.

No earlier exact classification was found in targeted searches for the source/title/Problem 5.13 and the unequal sizes; scope verified against Chao–Gabel–Larson–Nasr [arXiv:2408.10331v2](https://arxiv.org/html/2408.10331v2), which treats two dice each of size p²q and other special unequal-size problems. The distinct later work of Alex Chengyu Li, [Nonnegative Cyclotomic Products and Square-Sided Dice](https://crabresearch.com/research/cyclotomic-dice-positivity?lang=en), resolves Fiore–Nasr–Stone Conjecture 5.7, not the Problem 5.13 classification.

## Exact statement

Write A=Φ_p, B=Φ_(p²), C=Φ_q, U=Φ_(pq), V=Φ_(p²q), all at x unless explicitly substituted. Every solution consists of the p²-sided die and p²q²-sided die
\[
 D_{i,a,b}=x A^iB^{2-i}U^aV^b,\qquad
 \widetilde D_{i,a,b}=xA^{2-i}B^iC^2U^{2-a}V^{2-b},
\]
for one triple (i,a,b)∈{0,1,2}³. It is a solution exactly when
\[
 0\le a\le i,\qquad 0\le b\le 2-i.
\]
Thus i=0 gives (a,b)=(0,0),(0,1),(0,2); i=1 gives all four (a,b)∈{0,1}²; i=2 gives (a,b)=(0,0),(1,0),(2,0). The first and last groups are the families flagged in the paper, while the middle group is absent there.

## Proof

The frequency polynomial for the original pair is
\[
 x^2\left(\frac{1-x^{p^2q}}{1-x}\right)^2=x^2(ABCUV)^2.
\]
Since labels are positive integers, both die polynomials are divisible by x; the order of the product at zero is exactly two, so both have order one. Both die polynomials are monic since their leading coefficients are positive integers with product one. The five cyclotomic factors are distinct and irreducible over the integers and therefore must be allocated with complementary exponents in {0,1,2}. Their values at x=1 are p,p,q,1,1, respectively. Unique prime factorization therefore forces C entirely into the larger die and exactly two A/B factors into the smaller die, giving precisely the displayed 27 distinct pairs. Conversely all these pairs have the desired product and evaluations at 1, so only coefficient nonnegativity remains.

Write S_p(x)=1+x+⋯+x^(p−1)=A(x), S_q(x)=C(x). The cyclotomic identities
\[
 A(x)U(x)=A(x^q),\quad B(x)V(x)=A(x^{pq}),\quad
 C(x)U(x)=C(x^p),\quad C(x)U(x)V(x)=C(x^{p^2})
\]
are immediate from the quotient formulas or from Φ_(p²q)(x)=Φ_(pq)(x^p). They show sufficiency: in D/x pair each U with an A and each V with a B. In the larger die, pair i copies of V with all i copies of B; 2−b−i copies of V remain. For each such V form a CUV block: enough U are available because 2−a≥2−b−i by a≤i; enough C are available because there are two and at most two V remain. Every remaining U can be paired with a remaining C since their counts started at 2−a and 2 and were reduced equally. All paired blocks and leftover A and C factors have nonnegative coefficients.

For necessity it suffices to show every excluded smaller die has a negative coefficient. At small degrees A=1+x+O(x²), B=1+O(x^p), U=1−x+O(x²), and V(x)=U(x^p). Thus [x](D/x)=i−a, always negative when a>i. It remains to exclude b>2−i with a≤i.

* For i=0 there is nothing left. For i=1 the only issue is b=2, with a=0 or 1. Then D/x=A(x^(q^a))·[A U²](x^p). In A(x^(q^a)) there is exactly one monomial in each residue mod p, since p does not divide q, and the one in residue zero is its constant monomial. The coefficient of x^p in D/x is therefore [y]A(y)U(y)²=−1.
* For i=2, b≥1, the smaller die divided by x is
\[
 W(x) U(x^p)^b,\qquad W(x)=A(x)^{2-a}A(x^q)^a .
\]
If a=0 or 2, put d=1 or q, respectively. The central monomial x^((p−1)d) of A(x^d)² has coefficient p and is alone in its mod-p residue class: any other potential index k∈[0,2p−2] with kd congruent to (p−1)d would satisfy k≡p−1 mod p, impossible. Since [x^p]U(x^p)^b=−b, the coefficient at x^((p−1)d+p) is −bp.
* For i=2, a=1, W=Σ_(0≤u,j<p)x^(u+qj). In the residue r∈[0,p−1], the coefficients at x^r and x^(r+p) count, respectively, the integers 0≤j<p with 0≤qj≤r and with r+1≤qj≤p+r. If q>p take r=0, giving counts (1,0). If q<p write p=kq+s with 0<s<q and take r=kq=p−s; the first count is k+1, and the second is k since floor((p+r)/q)=2k. These counts are unaffected by the cutoff j<p, because for both r choices floor((p+r)/q)≤floor((2p−1)/2)=p−1. In both cases the coefficient at x^(r+p) in W(x)U(x^p)^b equals the second count minus b times the first count, and is strictly negative.

This exhausts all allocations and proves the theorem. In particular the existence corollary is (i,a,b)=(2,0,0), already accessible from source Theorem 4.1, but the source's broader exploration is closed completely.

## Exact independent replay

An independent check computes every coefficient of each polynomial directly using products of (1−x^j)^e, multiplying descending if e>0 and summing ascending if e<0, and checks whether each pair has only nonnegative coefficients. A first run covered all 55 distinct pairs with p≤11, q≤37 and found exactly the ten triples above in every case. A larger script range extends to p≤29 and q≤113, and the analytic proof does not depend on either finite test.
