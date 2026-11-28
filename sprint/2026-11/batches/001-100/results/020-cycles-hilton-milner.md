# Large noncentred families of permutations with a fixed cycle count

**Primary source:** [original statement](https://arxiv.org/html/2608.20248#S7).

**Scope:** Conj. 7.1: for any fixed α>1/2 in the source sublinear regime, intersecting noncentred families attain a proportion tending to 1 of a largest star, disproving the 1−1/e cap. Serial 58 strengthens the proof of this SAME statement; use one public entry.

**Replay:** [020-proof-block-1.js](../replay/020-proof-block-1.js). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: full asymptotic disproof of [Pantangi, arXiv:2608.20248, Conjecture 7.1](https://arxiv.org/html/2608.20248#S7), not just an obstacle to the author's method.** The statement fails for every fixed exponent α in (1/2,1). The non-centred intersecting families below attain 1−o(1) times the largest star. A targeted search by title, author, and exact arXiv identifier located no prior disproof; the linked current arXiv text explicitly still proposes the universal conjecture. Not an exhaustive priority claim.

## Exact conjecture and witnesses

Write c(m,q) for the unsigned first-kind Stirling number: the number of permutations of m points with q cycles, counting singleton cycles. In Sym(n,k), a family is intersecting if each two permutations agree at at least one input, and non-centred if no common ordered pair (i,σ(i)) belongs to all of them. A star fixes a specified ordered pair (i,j), and the largest size is max(c(n−1,k),c(n−1,k−1)). The conjecture says that for every ξ>0 and fixed 0<α<1, all sufficiently large n and k≤n^α have no non-centred intersecting family of size more than (1−1/e+ξ) times this maximum.

Fix any α in (1/2,1) and let k=floor(n^α). More generally the proof below applies whenever k=o(n) and k²/(n log n)→∞. Let S={2,…,k}, with s=k−1 members, and take π to fix S pointwise and be one long cycle on its complement [n]\\S (including 1). Thus π has exactly k cycles and moves 1. Define

    F = {π} ∪ {σ∈Sym(n,k) : σ(1)=1 and σ(i)=i for at least one i∈S}.

Any two members other than π agree at 1; every such member agrees with π at a fixed point from S. Thus F is intersecting. This is a subfamily of the paper's admissible Hilton–Milner family: the paper also permits matching nonfixed pairs of π, but they are not needed here.

## Elementary Stirling facts

Let H_t=∑_{j=1}^t 1/j. The cycle recursion is c(t,j)=c(t−1,j−1)+(t−1)c(t−1,j). The generating polynomial is z(z+1)…(z+t−1), hence c(t,j)=(t−1)! e_(j−1)(1,1/2,…,1/(t−1)), where e is an elementary symmetric polynomial. For 2≤j≤t,

    c(t,j)/c(t,j−1) ≤ H_(t−1)/(j−1).

Indeed (j−1)e_(j−1) is the sum over (j−2)-subsets U of their product multiplied by the sum of all reciprocal variables outside U, which is no larger than H_(t−1)e_(j−2). Also, in j the c(t,j) form a log-concave sequence: the generating polynomial has all nonpositive real roots, so Newton's inequality applies. This can instead be proved elementarily: each multiplication by (1+xz) transforms coefficient sequence a_j to b_j=a_j+x a_(j−1), and b_j²−b_(j−1)b_(j+1) equals the sum of the three nonnegative terms a_j²−a_(j−1)a_(j+1), x(a_j a_(j−1)−a_(j−2)a_(j+1)), and x²(a_(j−1)²−a_(j−2)a_j), by log-concavity and decreasing consecutive ratios in the no-internal-zero support. A monomial factor z imparts only a shift.

## Almost all members of the fixed-1 star fix a point of S

Delete its fixed point 1. A uniform member of the star is now a uniform permutation on m=n−1 labels with q=k−1 cycles. For any two distinct labels i,j write p=Pr(i fixed) and p'=Pr(j fixed | i fixed). Deleting the fixed points and using the cycle recursion gives

    R = c(m−1,q)/c(m−1,q−1),
    p = 1/[1+(m−1)R] ≥ 1/[1+(m−1)H_(m−2)/(q−1)].

For all large n, put d=m−2 and define a=c(d,q−1)/c(d,q−2), b=c(d,q)/c(d,q−1). The sequence is log-concave, so b≤a. The recursion gives

    R=(a+d a b)/(1+d a)≤a,   and   p'=1/(1+d a).

It follows that

    p'/p = [1+(d+1)R]/(1+d a)
          ≤ [1+(d+1)a]/(1+d a) ≤ (d+1)/d.

Let X count fixed points in the specified s-element set S. Conjugation invariance makes the single- and pair-probabilities uniform; E X=s p and E[X(X−1)]=s(s−1)pp' ≤ (1+1/d)(E X)². Thus Var(X) ≤ E X+(E X)²/d, and Chebyshev gives

    Pr(X=0) ≤ 1/(s p)+1/(m−2)
            ≤ 1/s + (m−1)H_(m−2)/[s(q−1)] + 1/(m−2) = o(1).

The last equality uses s=q=k−1 and k²/(n log n)→∞. This lower bound on the relative size of the star portion can be used numerically without computing any Stirling numbers.

## Dominant star and non-centredness

By the same Stirling bound, c(m,k)/c(m,k−1) ≤ H_(m−1)/(k−1)=o(1). Therefore the star fixing 1 dominates and its size c(m,q) is the exact maximum for all sufficiently large n. The family size is (1−o(1))c(m,q), with one exceptional member outside this star.

The exceptional π moves 1, so (1,1) is not common to the family. Any other ordered pair with an endpoint 1 is incompatible with fixing 1. For i,j both outside 1, compare relative sizes among the fixed-1 star: the chance of a particular fixed point i is at most q/m (exchangeability and at most q fixed labels); for i≠j the chance of σ(i)=j is at most 1/(m−1) (the m−1 nonfixed images are equiprobable by conjugation fixing i). Both bounds are o(1), too small for any of these pairs to contain the star portion of F, which has relative size 1−o(1). Thus F is non-centred for all sufficiently large n. This proof does not assert that the largest intersecting family is non-centred; its ratio to the largest star merely tends to 1 and therefore contradicts precisely the uniform constant gap in 7.1. For instance fix α=3/4 and ξ=1/10 and take all n=t^4 and k=t^3 with t sufficiently large.

The corresponding paper bound (37) fails on the explicit triple (1,1,π) even without the one exceptional member π, since the starred portion is included in its family (13). No reliance on the paper's spread approximation extension is necessary. The established Theorems 1.2 and 1.4 in smaller ranges are unaffected.

## Exact integer sanity check

Deletion of j fixed points yields c(m−j,q−j); inclusion-exclusion over the s labels gives exact miss count ∑_{j=0}^s (-1)^j binom(s,j)c(m−j,q−j). The following JavaScript independently implements this recurrence and compares to the largest star. It defaults to the n=256, k=64 example; larger scales can be supplied as command-line integers, and may take substantially longer. The size of the full F is the computed starred numerator plus 1. This check is not used for the asymptotic proof.

```javascript
function exact(t) {
const n=t**4, k=t**3, m=n-1, q=k-1,s=q;
let row=Array(k+1).fill(0n); row[0]=1n;
const diag=Array(s+1).fill(0n);
for(let i=1;i<=m;++i){
  const prev=BigInt(i-1);
  for(let j=Math.min(k,i);j>0;--j) row[j]=prev*row[j]+row[j-1];
  row[0]=0n;
  const a=m-i,b=q-a;
  if(a>=0&&a<=s&&b>=0) diag[a]=row[b];
}
let miss=0n,bin=1n;
for(let j=0;j<=s;++j){
   miss+=(j%2?-bin:bin)*diag[j];
   if(j<s) bin=bin*BigInt(s-j)/BigInt(j+1);
}
const star=diag[0], valid=star-miss;
return {n,k, fixedStarDominant:star>row[k], counterexampleLowerRatio7Decimals:Number((10000000n*valid)/star)/10000000, exactAtLeast9Tenths:10n*valid>=9n*star, exactAtLeastFourFifths:5n*valid>=4n*star};
}
const scales = process.argv.slice(2).map(Number);
console.log(...(scales.length ? scales : [4]).map(exact));
```

Produced these rigorous downward-truncated ratios for the starred portion alone, each with the fixed-point star strictly dominant and with exact integer comparison above 9/10: (n,k)=(256,64): 0.9986666; (625,125): 0.9999049; (1296,216): 0.9999952; (4096,512): 0.9999999; (10000,1000): 0.9999999. For these finite points, q/m≤63/255<1/4 and 1/(m−1)<1/4; the same exact non-centredness proof therefore applies directly. The infinite family, not these isolated examples, disproves the 'all sufficiently large n' statement.

---

## Pantangi Conjecture 7.1: the uniform 1−1/e bound is false

**Status: rigorous infinite asymptotic counterexample.** [Pantangi, arXiv:2608.20248, Conjecture 7.1](https://arxiv.org/html/2608.20248#S7) asserts that for every ξ>0 and 0<α<1, sufficiently large n and all k≤n^α, every non-centred pointwise-intersecting subfamily of Sym(n,k) has size at most (1−1/e+ξ) times the largest star. Here k counts cycles including fixed points. This is the quantitative conjecture, separate from the structural Conjecture 7.2. The same construction is already a member of its displayed Hilton–Milner class, so no characterization theorem is needed to disprove the bound.

## Counterexample construction

Take α=3/4 and k=⌊n^(3/4)⌋, and let r=1. Let π have k−1 fixed points in a set S not containing r, and one (n−k+1)-cycle on the complement of S, including r. Define

    G = {σ∈Sym(n,k): σ(r)=r and σ(i)=i for some i∈S} ∪ {π}.

All members other than π agree at r and each shares a fixed point with π, so the family is intersecting. The proof below shows that its star portion has size (1−o(1)) times the whole largest star and is not forced into any other star. Thus G is non-centred and violates the bound for every fixed 0<ξ<1/e as n→∞. In fact the largest non-centred family size divided by the largest star size approaches at least 1 for this sequence; the result only needs the explicit lower bound.

## Exact estimates from unsigned Stirling numbers

Write c(m,j)=|Sym(m,j)| and E_s(N)=e_s(1,1/2,…,1/N), the elementary symmetric polynomial of order s on reciprocals. The product formula for unsigned Stirling numbers gives

    c(m,j)=(m−1)! E_(j−1)(m−1).

Write H_N=Σ_(i=1)^N 1/i. For 1≤s≤N, counting each s-subset s times by picking its last designated variable gives

    (H_N−H_(s−1)) E_(s−1)(N) ≤ s E_s(N) ≤ H_N E_(s−1)(N).      (1)

Indeed, for any fixed (s−1)-subset its missing variable sum is between H_N−H_(s−1) and H_N. In particular, at m=n−1,

    c(m,k−1)/c(m,k) = E_(k−2)(m−1)/E_(k−1)(m−1)
                     ≥ (k−1)/H_(m−1) → ∞.

Hence the diagonal star A={σ:σ(r)=r} is a largest star, of size M=c(n−1,k−1). Removing the fixed point r identifies its uniform law with Sym(m,j) for m=n−1 and j=k−1. In the following write s=j−1. For a specified point in the contracted permutation, and then for two distinct specified points, the exact fixed probabilities are

    p₁ = [1/(m−1)] E_(s−1)(m−2)/E_s(m−1),
    p₂ = [1/((m−1)(m−2))] E_(s−2)(m−3)/E_s(m−1).

By (1) and the one-variable identity E_(s−1)(m−1)=E_(s−1)(m−2)+(m−1)^(−1)E_(s−2)(m−2),

    E_(s−1)(m−1)/E_(s−1)(m−2)
      ≤ 1+(s−1)/[(m−1)(H_(m−2)−H_(s−2))] = 1+o(1).

Therefore p₁≥(1−o(1))s/((m−1)H_(m−1)), in particular p₁≫k/(n log n) with an absolute implied lower constant. Also E_(s−2)(m−3)≤E_(s−2)(m−1); Newton's inequality (log-concavity of E_s in s on the same reciprocal variables) now gives

    p₂/p₁²
    = (m−1)/(m−2) · E_s(m−1) E_(s−2)(m−3)/E_(s−1)(m−2)²
    ≤ (m−1)/(m−2) · [E_(s−1)(m−1)/E_(s−1)(m−2)]²
    = 1+o(1).

Let Z count the fixed positions of a star permutation among the k−1 outsider fixed positions S. Then E Z=(k−1)p₁≫k²/(n log n)→∞. Since E[Z(Z−1)]=(k−1)(k−2)p₂≤(1+o(1))(E Z)², we have Var(Z)/(E Z)²=o(1). Chebyshev implies P(Z=0)=o(1), and hence |G∖{π}|=(1−o(1))M as claimed.

Non-centredness is exact for large n: π itself omits (r,r). Conditional on σ(r)=r, any other compatible loop has probability p₁=o(1), by the upper bound in (1) and the E formula. Any compatible nonloop arc has probability c(m−1,j)/c(m,j)≤1/(m−1) by path contraction and the Stirling recurrence, and incompatible arcs have probability zero. Thus no other arc is shared by the entire (1−o(1))-fraction of star members in G.

The same proof works for every fixed exponent α∈(1/2,1) by taking k=⌊n^α⌋; more generally it works for k=o(n) with k²/(n log n)→∞. Its mechanism is the accumulation of fixed-point matches, which cannot uniformly be treated as negligible throughout the stated sublinear range.

## Relation to prior work

The exact public preprint still states both conjectures. Focused searches of its arXiv ID, author, exact title, and “Conjecture 7.1” with fixed points and counterexample found the preprint, mirrors, MathDB overview, and [MathAudit's review](https://mathaudit.org/paper/2608.20248). The audit discusses repairs to the printed weak-spread proof and its established smaller-range bounds, but was not found to give this high-k counterexample. No exact public resolution was located in this focused search. This is not a comprehensive priority claim.
