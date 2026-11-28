# Bounded forward-stability defect for vexillary permutations

**Primary source:** [original statement](https://arxiv.org/html/2604.02964v2#S7.SS2).

**Scope:** Conj. 7.9(d): 2n−32≤E FS≤2n for uniform Av(2143), strengthening the requested O(√n) deficit.

**Source:** A. Hardt, R. Hodges and H. Yin, [*The record statistic and forward stability of Schubert products*, arXiv:2604.02964v2, §7.2, Conjecture 7.9(d)](https://arxiv.org/html/2604.02964v2#S7.SS2). For \(u,v\) drawn independently and uniformly from \(\operatorname{Av}_n(2143)\), the conjecture is \(\mathbb E[\operatorname{FS}(u,v)]=2n-O(\sqrt n)\). We prove the stronger \(2n-O(1)\), in fact \(2n-32\le\mathbb E[\operatorname{FS}(u,v)]\le 2n\) for every \(n\ge1\). The same bounds hold for any pair with these two marginals, independently of their coupling. This is the vexillary statement, not the separate covexillary constant assertion in (e). Preliminary exact-wording and related theorem searches did not find an existing solution of (d); no claim of priority.

## Proof

**1. Reduce records to an initial increasing run.** For a vexillary permutation \(\pi\), let \(d(\pi)\) be the length of its maximal initial increasing run, and write \(v=\pi(d(\pi))\). If \(d(\pi)=n\), \(\pi\) is the identity and it has \(d(\pi)=n\) records. Otherwise the two adjacent positions \(d(\pi),d(\pi)+1\) form a descent. All values greater than \(v\) occur after this descent, since the prefix ending at \(v\) is increasing and the next value is smaller than \(v\). They must appear in increasing order: an inversion among them, together with the initial descent, would give a 2143 occurrence. Thus every one of those larger values is a record, and no other entry beyond the initial run can be a record, since its value is less than \(v\). For all \(\pi\) we have
\[
R(\pi)=d(\pi)+n-v,
\]
where \(R\) is the number of left-to-right maxima.

Since the positions of \(v+1,\ldots,n\) increase in that order, the terminal increasing run of the inverse word \(\pi^{-1}\) has length at least \(n-v\). Pattern 2143 is invariant under inverse and reverse-complement. Reverse-complement swaps the lengths of the initial and terminal increasing runs. Hence, for uniform \(\pi\),
\[
\mathbb E R(\pi)\ \le\ 2\,\mathbb E d(\pi).
\]
No claim of invariance of the record-position vector under these symmetries is used.

**2. Bound the expected initial run by a counting ratio.** Let \(A_n=|\operatorname{Av}_n(2143)|\). For each \(\pi\in\operatorname{Av}_n(2143)\), all \(d(\pi)+1\) gaps after \(p=0,\ldots,d(\pi)\) entries are active for inserting \(n+1\). An occurrence of 2143 created by this insertion would have to use \(n+1\) as its largest (third) entry and an inversion as its first two entries, entirely before the chosen gap. That prefix is increasing, a contradiction. Different permutation-gap pairs yield different children, because deleting the maximum recovers both the old permutation and the gap. In fact every child is obtained by some active gap. It follows that
\[
\mathbb E[d(\pi)+1]\ \le\ A_{n+1}/A_n.
\]

**3. The ratio is at most 9.** The classical West equinumerosity \(A_n=|\operatorname{Av}_n(1234)|\) follows from his generating-tree isomorphism (see the historical/theorem statement and West [12] in [Gao–Hänni, *Counting signed vexillary permutations*, §1](https://kaarelh.github.io/doc/vexillary.pdf); an elementary derivation is supplied below). Complement identifies \(\operatorname{Av}_n(1234)\) with \(\operatorname{Av}_n(4321)\). By the Robinson–Schensted correspondence and its decreasing-subsequence theorem,
\[
A_n=\sum_{\substack{\mu\vdash n\\\ell(\mu)\le3}}(f^\mu)^2,
\]
where \(f^\mu\) is the number of standard Young tableaux of shape \(\mu\). Removing the largest entry gives \(f^\lambda=\sum_{\mu\nearrow\lambda}f^\mu\), with \(\mu\nearrow\lambda\) denoting removal of one corner of \(\lambda\). A shape \(\lambda\) with at most three rows has at most three such predecessors; each \(\mu\) has at most three successors with at most three rows. Therefore Cauchy–Schwarz and summation give
\[
A_{n+1}\le3\sum_{\substack{\lambda\vdash n+1\\\ell(\lambda)\le3}}\;\sum_{\mu\nearrow\lambda}(f^\mu)^2\le9A_n.
\]
Consequently \(\mathbb E d(\pi)\le8\) and \(\mathbb E R(\pi)\le16\) for every \(n\ge1\).

**4. Translate to forward stability.** In [Hardt–Hodges–Yin, equation (1.2)](https://arxiv.org/html/2604.02964v2#S1.E2), the Hardt–Wallach formula maximizes \(\Lambda_i(u)+\Lambda_i(v)+i-1\), where \(\Lambda_i\) counts nonrecords at positions at least \(i\). The term \(i=1\) gives
\[
\operatorname{FS}(u,v)\ \ge\ 2n-R(u)-R(v).
\]
Each \(i\le n+1\) term is at most \(2(n-i+1)+i-1=2n-i+1\le2n\) because positions beyond \(n\) are records under the standard embedding. Taking expectations gives \(2n-32\le\mathbb E\operatorname{FS}(u,v)\le2n\), as claimed.

## Optional direct derivation of the enumerative input (West)

This section makes the old Wilf equivalence explicit; it is not a novelty claim.

For a 2143-avoider, set \(x=d+1\) for the initial increasing run of length \(d\), and let \(y\) be the number of active insertion gaps for a new maximum. The first \(x\) gaps are active by Step 2. To describe other gaps, for a gap after \(p\) entries, a new 2143 exists precisely when an inversion in the prefix has top smaller than some entry of the suffix: the inserted maximum serves as the third entry between them. This activity test implies the following.

* Insert a new maximum in an early gap \(p=0,\ldots,d\). The new length of the initial increasing run is \(p+1\). For any later attempt to insert a new maximum, a newly created 2143 involving the earlier maximum would use it either as a top of its prefix inversion or as the suffix element. The first is impossible because the old smaller suffix entries cannot exceed that top. The second would require an inversion before the earlier maximum, which does not exist. Thus old activities persist and the chosen active gap splits into two active gaps. The new labels are \((2,y+1),\ldots,(x+1,y+1)\).
* Insert in one of the late active gaps. The old initial ascent is unchanged. All late gaps on its left, and the gap just before the insertion, become inactive for the next maximum: the initial descent is in their prefix and the just-inserted maximum is in their suffix. All gaps strictly after the inserted maximum keep the old activity criterion, since new inversions topped by that maximum cannot be exceeded by an old right-hand entry. This includes the gap right after the inserted maximum, whose corresponding original gap was active. So the new labels are \((x,x+1),\ldots,(x,y)\), one of each.

For a 1234-avoider, define \(x\) as one plus the length \(d'\) of its initial decreasing run, and \(y\) again as the number of active insertion gaps. A gap here is active precisely when the prefix has no increasing triple; in particular the active gaps are the first \(y\). Inserting after \(p=0,\ldots,d'\) entries creates no triple ending at the new maximum, because that prefix has no increasing pair; it increases \(y\) by one. Its new \(x\) is \(x+1\) if \(p=0\), and \(p+1\) if \(1\le p\le d'\). Inserting in a late active gap after \(p\ge x\) entries preserves \(x\), and the inserted maximum ends the first increasing triple (the prefix already contains an increasing pair but no triple); hence its new \(y\) is \(p+1\), and \(p\) runs from \(x\) to \(y-1\). The child labels are therefore exactly the same as for 2143. Both trees have root \((2,2)\) at length 1; their identical succession rules prove the equality \(A_n=|\operatorname{Av}_n(1234)|\) by induction.

## Further consequence: uniform exponential tails (not needed for the conjecture)

For any 2143-avoider with \(d+1\ge k\), make \(j\) successive maximum insertions using a strictly decreasing sequence of \(j\) distinct gap indices from \(p=0,\ldots,k-1\), where a gap index is the number of entries before it. After an early insertion at \(p\), the next initial run has length \(p+1\), so all the prescribed insertions are active. Deleting the \(j\) largest entries in decreasing order reconstructs all choices, so these are distinct descendants, also across parents. For \(0\le j\le k\),
\[
\mathbb P(d+1\ge k)\le \frac{A_{n+j}}{A_n\binom{k}{j}}\le\frac{9^j}{\binom{k}{j}}.
\]
For \(k\ge18\), take \(j=\lfloor k/18\rfloor\). Since \(\binom{k}{j}=\prod_{r=0}^{j-1}(k-r)/(j-r)\ge(k/j)^j\), the last bound is at most \(2^{-j}\). By the symmetry in Step 1, \(R\) has a uniform exponential tail as well (a union bound on \(d(\pi)\) and the terminal increasing run of \(\pi^{-1}\)), and the same holds for \(2n-\operatorname{FS}(u,v)\). This does not assert convergence of the bounded deficit to a limiting law or constant.
