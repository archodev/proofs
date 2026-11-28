# Decomposing type A root systems: the affine-plane obstruction and the first failed ranks

2026-11-28; private note. [Yuanjiu Lyu, MathOverflow 480950, October 2024](https://mathoverflow.net/questions/480950/a-question-about-decomposing-root-system-a-n) asks for the minimum s(n) of a nontrivial partition of A_n into root subsystems Φ_i that are closed under taking every ambient root in their real span. The post conjectures s(n)=floor(n/2)+2 and says it checked through n=7. The proposed equality is false, including at n=6 and 7. In fact it holds exactly at n=2,3,4,5 and is false at every rank n≥6.

## Exact reduction to a classical design problem

Write N=n+1, Φ={e_u−e_v : u,v∈[N], u≠v}. A span-saturated subsystem Φ' consists exactly of the roots e_u−e_v for pairs in the same block of a set partition Π of [N]. For proof, form the undirected graph having edge uv when ±(e_u−e_v) are in Φ' (a root subsystem contains each negative). Along a path, telescoping the edge roots yields the difference of its endpoints in the real span, hence in Φ' by saturation. Thus the connected components are cliques. Conversely the roots inside blocks give a direct union of A systems, and the span consists of vectors whose coordinate sum on each block is zero. No between-block root can then enter the span, so these are valid saturated subsystems. Singletons carry no roots.

As a result, s(n) is the least number of partitions Π_1,…,Π_s of [N] such that every pair of distinct points lies in a common block in exactly one partition, with no partition having the whole set as a single block. A partition of all singletons is superfluous and cannot occur in an optimum. This is a resolvable pairwise-balanced design allowing singleton fillers, or, equivalently, a decomposition of the complete graph into nonspanning-clique cluster graphs. The design name and the finite-field construction below are standard; the counterexample is their application to the exact primary conjecture.

## Universal lower bound and exact affine construction

In any such system with s≥2, each block B has |B|≤s−1: choose z outside B and give each point of B the unique other partition in which it shares a block with z. These partitions must be distinct for different points of B, or their own pair would be repeated. For each x the neighbor sets of its blocks in the s partitions partition all N−1 other points. Counting gives
   N−1 ≤ s(s−2),   i.e. N≤(s−1)^2,
so s(n)≥1+ceil(√N).

For a prime power q, take X to be any N-point subset of F_q², with N≤q². Let the partitions be fibers of x and y−a x for each a∈F_q. For two points with the same first coordinate only the first partition applies; otherwise their differences determine the single slope a. Thus every pair is covered exactly once. When N>q these partitions are all proper, and after dropping any all-singleton partition we have s(n)≤q+1. In particular, for each prime power q and (q−1)²<N≤q² (with N≥3), the upper and lower bounds give the exact value
   s(n)=q+1.

Explicit first counterexample N=7, n=6, from (0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0) in F_3² with labels 1,…,7:
   {123,456,7}; {147,25,36}; {15,267,34}; {16,24,357}.
These are four valid pieces; every unordered pair of labels is in exactly one of the displayed blocks. The lower bound gives 4, not the proposed 5. Adding (2,1) yields s(7)=4, not 5, contradicting both asserted finite checks. N=3,4 give 3, and N=5,6 give 4, so the proposed formula is correct exactly for n=2,…,5: N=7…9 use q=3, N=10…16 use q=4, and for N≥17 use the smallest dyadic prime power q=2^k≥√N. Then N≥4^(k−1)+1 for k≥3, so ceil(N/2)≥2^(2k−3)+1≥q+1. In each case n≥6 we have s(n)≤ceil(N/2)<ceil(N/2)+1=floor(n/2)+2. For rank n=1 the only nonempty saturated subsystem is the entire A_1, and no nontrivial partition exists.

For all n, choose the first prime q≥√N and use the same construction. The prime number theorem gives q=(1+o(1))√N, hence s(n)~√n, not linear.

## Exact lower-bound threshold and completion near it

At N=q², achieving s=q+1 is equivalent to the existence of an affine plane of order q (q≥2 not necessarily prime power). Equality in the counting bound forces every block to have size q, so each class has q blocks. A line in one class meets each block in another class exactly once, since its q points have to lie in different blocks. Same-class blocks are disjoint and every pair of points determines a unique line; this is an affine plane. Conversely its q+1 parallel classes are exactly a qualifying decomposition. Thus an exact numerical formula for every n would decide the classical open plane-order questions, e.g. s(143)=13 iff an affine plane of order 12 exists. Affine/projective existence at the same order is equivalent by adding/removing the line at infinity. See the current primary paper [Tomar, arXiv:2611.00389, §1](https://arxiv.org/abs/2611.00389) for order 12 staying open.

The equivalence extends to N=q²−δ whenever 0≤δ and δ²<q; in fact any q+1-class design of this size completes uniquely up to labels of the missing points. The following is a direct proof, not needed for falsifying the original conjecture.

Let d_B=q−|B| for each block. At a given point x, the sum of d_B over its q+1 blocks equals δ by counting its N−1 partners; hence 0≤d_B≤δ. Each class has at least q blocks because |B|≤q and N>q(q−1). If a class has more than q blocks, the total missing seats over all classes is at least (q+1)δ+q. Since |B|≥q−δ, counting the pointwise deficit over all incidences then gives
   Nδ = Σ_B |B|d_B ≥ (q−δ)[(q+1)δ+q] = Nδ + q²−qδ²,
which is impossible. Thus every class has exactly q blocks and each class has total deficit δ. It now follows that
   Σ_B d_B(d_B−1) = (q−1)(q+1)δ−Nδ = δ(δ−1).
A class without δ distinct blocks of deficit 1 contributes at least 2 to this sum (for δ=0 the complete case was addressed above); since q+1>δ(δ−1)/2, some anchor class has just δ deficit-one blocks.

Here is the completion. In a real inner-product space of dimension (q+1)(q−1)+1=q², use q+1 centered coordinate spaces, each a copy of 1^⊥ in R^q with one coordinate per block of that class, and one extra scalar coordinate. Represent each existing point x by
   w_x = (e_{B_i(x)}−(1/q)1)_{i=1}^{q+1} ⊕ (1/√q).
The w_x are orthogonal and of squared norm q: for distinct points there is exactly one matching coordinate class, so the dot product is 1−(q+1)/q+1/q=0. For each block B in class i, let f_B have e_B−(1/q)1 in only class i and 1/√q in the last coordinate. Then <f_B,w_x> is the indicator that x∈B. The vectors f_B in one class are orthonormal; vectors in different classes have dot product 1/q.

Let P be the orthogonal projector onto the complement of the span of all w_x, of dimension δ. Residual vectors z_B=√q P f_B have squared norms d_B. For distinct B,B' in the same class the dot product is 0. For different classes it is 1−|B∩B'|∈{0,1}, by the projection formula and orthogonal norms of w_x. The δ nonzero anchor vectors are orthonormal and form a basis. Every other z_B is a sum of basis vectors with coefficients 0/1 (these are its dot products with the anchor vectors). Moreover the sum of the z_B in each class is the same, since the sum of f_B in each class is the same scalar vector; its anchor expression is the sum of all basis vectors. Thus each basis vector specifies one block in every class. Add one new point per basis vector to precisely these blocks. The block sizes are now q by the squared norms, and any different-class pair of blocks intersects exactly once, because the added intersection is z_B·z_B'. Two distinct points can therefore appear together in at most one block. They appear together at least once by counting the (q+1)(q−1)=q²−1 partners of each point. We have obtained the q+1 parallel classes of an affine plane. The missing points are uniquely identified by the short anchor blocks, and their memberships in any other class are forced by its missing intersections with the anchor, proving uniqueness. Conversely deleting δ points of a plane gives such a decomposition. The lower bound still forces at least q+1 classes.

For example, the classical nonexistence of planes of orders 6 (Bruck–Ryser) and 10 (Lam–Thiel–Swiercz) gives s(n)=8 at N=34,35,36 and s(n)=12 at N=97,98,99,100 (upper bounds from planes of orders 7 and 11). This is not a claim to compute the entire sequence or settle plane existence.

## Replay and status

```javascript
const parts = [[[1,2,3],[4,5,6],[7]], [[1,4,7],[2,5],[3,6]],
               [[1,5],[2,6,7],[3,4]], [[1,6],[2,4],[3,5,7]]];
for (const P of parts) {
  const pts = P.flat().sort((a,b)=>a-b);
  if (pts.join(',') !== '1,2,3,4,5,6,7') throw Error('not a partition');
}
for(let a=1;a<=7;a++) for(let b=a+1;b<=7;b++) {
  const r=parts.filter(P => P.some(B => B.includes(a) && B.includes(b))).length;
  if(r!==1) throw Error([a,b,r]);
}
```

Exact priority screening: canonical [MO480950](https://mathoverflow.net/questions/480950/a-question-about-decomposing-root-system-a-n) has no answer; author’s [nearby MO476447](https://mathoverflow.net/questions/476447/a-question-about-decomposition-of-irreducible-root-system) uses the same saturation convention but asks additional scope (general type ADE, geometry and sums of ranks), not this specific A_n minimum conjecture. Searches for exact ID/title, author with resolution terms, affine plane counterexamples, MathDB/LeftToSolve and private notes did not locate a prior counterexample to the stated root-system conjecture. The finite-field designs and extremal affine-plane identities are classical; related completion literature concerns nets/MOLS deficient in parallel classes or arrays with holes. Exact history of the optional small-point-deficit stability lemma was not exhaustively checked; no separate novelty credit asserted for it.
