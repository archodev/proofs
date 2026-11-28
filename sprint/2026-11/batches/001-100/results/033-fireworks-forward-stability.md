# Sharp forward-stability asymptotics for fireworks permutations

**Primary source:** [original statement](https://arxiv.org/html/2604.02964#S7).

**Scope:** Conj. 7.9(c): E FS=2n−2n/W(n)+O(log n), with W the Lambert function.

Primary source https://arxiv.org/html/2604.02964#S7. Exact proof for the fireworks class, independent from the other cases. We obtain the sharper estimate E FS = 2n - 2n/W(n) + O(log n), with W(n) exp(W(n)) = n.

Write a set partition of [n] by arranging its blocks in increasing order of maxima and writing each block in decreasing order. There is an ascent at each boundary since the new head is larger than every previous head. Conversely, exactly the maximal decreasing runs of a fireworks permutation give those blocks. Thus uniform fireworks corresponds bijectively to a uniform partition, and the records (left-to-right maxima) are exactly the block heads.

For a fireworks permutation w let K(w) be its number of blocks, S(w) its singleton blocks, and R_w(j) its number of heads in the first j positions. Any complete run of length l pays 2-l into 2 R_w(j)-j: only singleton blocks are positive. The one possibly unfinished run adds at most 1. Hence 2 R_w(j)-j <= S(w)+1 for every j. Hardt–Wallach, as given by equation (1.2) in the source, yields exactly FS(u,v) = 2n-K(u)-K(v)+max_j(R_u(j)+R_v(j)-j), with integer 0<=j<=max(FS(u),FS(v)) <= n. This follows by subtracting the nonrecords in the prefix of length j from each total nonrecord count. The maximum is between 0 and 1+(S(u)+S(v))/2 (zero-length prefix allowed).

With Bell numbers B_n, E S=n B_{n-1}/B_n by marking a singleton, and E K=B_{n+1}/B_n−1 by adding a new element to an existing block or giving it a new singleton block. Thus the correction from the maximum is at most 1+n B_{n-1}/B_n. Grunwald–Serafin Theorem 5.2, https://arxiv.org/html/2408.14182#S5, gives |B_n/B_{n-1}−n/W(n)| <= 8/(7W(n)). Consequently E S=O(log n) and E K=n/W(n)+O(1); replacing n+1 in that estimate changes (n+1)/W(n+1) by O(1), since the derivative of x/W(x) is 1/(1+W(x)). Finally W(n)=log n−log log n+O(log log n/log n) by W+log W=log n, so the sharper estimate implies the exact stated 7.9(c).

Independent exact replay generated all fireworks permutations up to n=7 by filtering all permutations, Bell counts 1,2,5,15,52,203,877. It checked singleton and block means and the correction inequality with the source’s actual cutoff over all pairs of distinct prefix-vector patterns (64 possible at n=7). This finite replay corroborates, not substitutes for, the proof.

Bounded priority screening: paper current arXiv version still states the conjecture; public index and targeted exact resolution searches showed the exact conjecture as a listed question and literature on Grothendieck pipe dreams, not this theorem. Checked exact terms against MathDB, CrabResearch, TruReTuring, aiXiv, Zenodo, EvidencePress, plus ledger and earlier repo entries for neighboring Conj.7.7 and 7.9(a,b). Full proof checked; novelty remains provisional, not peer review.
