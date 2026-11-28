# Regular zero arrows in skew RSK components

**Primary source:** [original statement](https://arxiv.org/html/2606.17525#S5.SS6).

**Scope:** Conj. 5.35: prescribed classical components contain a representative with a regular outgoing 0-arrow raising the exact source energy D by 1, under the paper's n>2 or at-most-two-nonempty-row hypothesis.

**Source:** T. Imamura, M. Mucciconi, T. Sasamoto and T. Scrimshaw, *Skew column RSK dynamics and the box-ball system*, [arXiv:2606.17525, §5.6](https://arxiv.org/html/2606.17525#S5.SS6), Conjecture 5.35. **Result:** affirmative, for all compositions in the Proposition 5.34 display. The proof uses the source's Proposition 5.21 and the standard type \(A\) KKR correspondence under the combinatorial \(R\). It does not assume the related global connectivity conjecture in Remark 5.27. Exact-source/theorem searches found no prior resolution of the target; no priority assertion.

## The exact claim and conventions

For \(\mu\in\mathbb N^\ell\), write \(H=h_\ell\otimes\cdots\otimes h_1\) for a tensor of weakly increasing rows of prescribed lengths \(\mu_j\) on the alphabet \(\{1,\ldots,n\}\). The source uses \(\ell(\mu)=\#\{j:\mu_j>0\}\). A regular 0-arrow is a defined \(H\to f_0(H)\) with \(D(f_0(H))=D(H)+1\) for the energy \(D\) of Definition 5.17, not the dual energy \(D'\). For every classically highest weight \(H_{\rm hw}\ne H_{\max}\) (the all-1 tensor), there is a representative in its classical component with such an outgoing arrow if \(n>2\) or \(\ell(\mu)\le2\). When \(M=\max(H_{\rm hw})<n\), take the same representative as the source: add \(n-M\) to every entry. When \(M=n\), the conjecture allows a different classical representative. The lower bound \(2\le\ell(\mu)\) inherited from Proposition 5.34 is automatic whenever such \(H_{\rm hw}\) exists. For zero or one nonempty row the only classical highest tensor is \(H_{\max}\), and \(n=1\) is also vacuous.

For a classical color \(i\), scan the tensor as printed, each row increasing; mark \(i\) by ')' and \(i+1\) by '('; greedily match each close to the last still open mark. Then \(f_i\) changes the rightmost unmatched \(i\) into \(i+1\), and \(e_i\) changes the leftmost unmatched \(i+1\). For color 0, reverse each row separately before scanning, use \(n\) as ')' and 1 as '('. These are precisely the source's Definition 5.2 conventions.

## 1. Energy and sorting tensor factors

The sentence before Proposition 5.34 says partition, but its display is for \(\mu\in\mathbb N^\ell\). We prove that neither choice affects the result. Empty rows are tensor identities: the signatures skip them, a combinatorial \(R\) crossing swaps an empty row and the unchanged nonempty row and has zero winding, so deleting or reinserting them preserves \(D\) as well as every arrow. We can therefore work with positive lengths.

By Remark 5.12 and (5.10), adjacent combinatorial \(R\) transformations give weight-preserving affine crystal isomorphisms between the tensors with permuted factor lengths. They preserve the source's \(D\) exactly. Indeed, for a classical highest tensor, the proof of source Lemma 5.19 identifies
\[
D_\mu(H)=\|\mu^+\|-\operatorname{cc}(\Phi_\mu(H)),\qquad
\|\mu^+\|=\sum_j(j-1)\mu^+_j,
\]
where \(\mu^+\) is the sorted length list and \(\Phi_\mu\) is the type \(A_{n-1}^{(1)}\) KKR/KSS rigged-configuration bijection. Under the combinatorial \(R\), the latter is unchanged: see Okado–Schilling–Scrimshaw, [*Rigged configuration bijection and proof of the \(X=M\) conjecture for nonexceptional affine types*](https://arxiv.org/html/1707.04876#S4), Proposition 4.6, whose introduction explicitly attributes the type A case to Kirillov–Schilling–Shimozono. This application uses the same single-row KR factors and the same multiset of lengths; the rigged-configuration multiplicity matrix counts factors, so reordering does not alter its target. If the riggings are exchanged with coriggings in one's normalization, that involution also depends only on the multiplicity matrix and does not affect the equality across \(R\). Thus both terms on the right are unchanged and there is no shift. For any \(H\), apply the identity to the highest tensor in its classical component: \(D\) is constant on each classical component by Lemma 5.18, and \(R\) commutes with every classical operator and carries highest to highest. Hence \(D\) is unchanged even on nonhighest tensors.

Consequently sorting the row lengths using adjacent \(R\), then pulling back the regular 0-arrow by the inverse isomorphism, proves the composition case from the partition case. Weight is unchanged, so the maximum letter and non-all-1 condition are unaffected. Also, for \(M<n\), the uniform shift of letters by \(n-M\) commutes with every \(R\) on this input: it preserves all strict comparisons and extrema among the letters (there is no wraparound of labels), hence all selected dots in the Nakayashiki–Yamada algorithm are identical up to that shift. It thus pulls back to the source's prescribed shifted representative. For \(M=n>2\), the construction below is just a word in the \(f_i\) with exponents determined by the content, so it too commutes with reordering of factors by \(R\).

## 2. A sufficient regularity criterion for a longest rightmost row

Work now with \(\mu_1\ge\mu_j\) for every \(j\), as in the sorted tensor. Suppose \(H\) has no \(n\) in its rightmost row \(h_1\), and \(G=f_0(H)\) exists. We prove \(D(G)=D(H)+1\).

Since \(f_0\) changes an \(n\), the rightmost row \(g_1=h_1\) is unchanged. For each \(j\ne1\), consider \(g_j\otimes g_1\). In the affine reading its left-row \(n\)'s come before its left-row 1's, and the right row contains no \(n\). Therefore all left-row 1's are unmatched openings. In particular, whenever the nonzero \(e_0\) on this pair acts on its left, \(g_j\) contains a 1. Under
\[
R(g_j\otimes g_1)=\widetilde g_1\otimes\widetilde g_j
\]
the short-left/long-right Nakayashiki–Yamada rule (Definition 5.9) places all original letters of the short \(g_j\) into the new long left factor \(\widetilde g_1\), along with any unpaired letters of \(g_1\); the new short right factor \(\widetilde g_j\) consists of the selected letters of \(g_1\). Thus \(\widetilde g_1\) has a 1 whenever \(g_j\) did, and \(\widetilde g_j\) has no \(n\). The same signature observation forces \(e_0\) to act on the new left factor. This verifies the local hypothesis of Proposition 5.21 on \(G\). Undefined pair arrows give no condition; equivalently, if the formula is read with its null convention, both images are null by crystal isomorphism. The global \(e_0(G)=H\) is defined. Proposition 5.21 gives \(D(H)=D(G)-1\), proving the criterion.

## 3. Construction in a nonmaximal classical component

Fix \(H_{\rm hw}\ne H_{\max}\), and let \(\lambda_i\) be its count of letters \(i\). Highest weight says all opening marks for each classical color \(i\) are matched. Every matched \(i+1\) is therefore matched to an \(i\) in a strictly later factor: within an increasing row that \(i\) would precede the \(i+1\). It follows that \(\lambda_i\ge\lambda_{i+1}\), and the rightmost nonempty row \(h_1\) of the sorted tensor is all 1's. We have \(M=\max(H_{\rm hw})\ge2\).

**Case \(M<n\).** Shift every letter of \(H_{\rm hw}\) up by \(n-M\) to obtain \(H\). By Lemma 5.29 this is achieved by classical arrows (indeed, first raise every old \(M\) through the unused letters to \(n\), then raise every old \(M-1\) by the same amount, and continue downwards). The result has some \(n\)'s, no 1, and the rightmost row contains just \(1+n-M<n\). All \(n\)'s are unmatched closes in color 0, so \(f_0(H)\) exists and the criterion gives regularity. There is no bound on the number of rows in this argument.

**Case \(M=n>2\).** Starting at \(H_{\rm hw}\), apply, in the indicated order,
\[
f_{n-1}^{\,\lambda_{n-1}-\lambda_n},\quad
f_{n-2}^{\,\lambda_{n-2}-\lambda_n},\quad \ldots,\quad
f_1^{\,\lambda_1-\lambda_n}.
\]
All these powers are defined, and the resulting word \(H\) has some \(n\) in a factor strictly earlier (physically left of) any fixed occurrence of 1. Here is the detailed invariant.

Before stage \(i\), the \(i\)-letters are exactly their original occurrences and the \(i+1\)-letters are exactly \(\lambda_n\) of their original occurrences. This holds for \(i=n-1\), and the later stages will retain exactly \(\lambda_n\) letters of each next color. For the \(i\)-signature, we have only deleted openings from the original highest-weight \(i\)-signature, without changing its closes. A bracket word has all openings matched exactly when every suffix contains at least as many closes as openings, so deleting openings leaves all the remaining ones matched. Hence there are exactly \(\lambda_i-\lambda_n\) unmatched closes. Applying \(f_i\) repeatedly flips exactly these unmatched closes, from right to left: when the rightmost unmatched close is read, the stack is empty; in the suffix after it there is no underflow if that suffix is scanned with an empty starting stack, so replacing the close by an opening leaves that opening unmatched and leaves all previous pairs unchanged. The flipped \(i\) is the row's last \(i\), since a sequence of consecutive closes cannot have a matched close after an unmatched one, and all \(i\)'s in a row occur consecutively before the \(i+1\)'s. Thus this is also a valid site-by-site description in the row model; the letter change preserves the sorted row. The untouched \(\lambda_n\) occurrences of \(i\) are in bijection with the \(\lambda_n\) surviving \(i+1\)'s via their matches; the \(i\) always lies in a strictly later factor. This proves the induction. The surviving original occurrences are never changed by a later stage; stage \(i-1\) may create additional letters \(i\), but these do not affect the links between the retained original occurrences.

Every final 1 is therefore linked through these original surviving occurrences to an original \(n\) in a strictly earlier row. In particular there is an \(n\) strictly before the first 1 in the affine reading (the original \(n\)'s cannot disappear, and \(\lambda_n>0\) ensures some 1 survives). That \(n\) is unmatched, so \(f_0(H)\ne\mathbf0\). The original rightmost row consisted only of 1's; the stages \(i\ge2\) never touch it and the \(i=1\) stage introduces only 2's there. Since \(n>2\), that row still contains no \(n\). The criterion proves regularity.

**Case \(n=2\) and \(\ell(\mu)=2\).** The only nontrivial highest has some 2, necessarily in the left row. In the affine reading a left-row 2 appears before any 1, since the left row is read in reverse. Thus it is unmatched and \(f_0(H_{\rm hw})\) exists. The rightmost row is all 1's, so the criterion gives regularity, with \(H=H_{\rm hw}\). This completes all the stated cases.

## 4. Derivable check and scope

For the source's example where its old representative fails, \(n=3,\mu=(1,1,1,1)\), and \(H_{\rm hw}=1\otimes3\otimes2\otimes1\), the construction applies just \(f_1\), giving \(H=2\otimes3\otimes2\otimes1\). Its regular arrow is \(2\otimes3\otimes2\otimes1\to2\otimes1\otimes2\otimes1\). In these equal singleton factors \(R\) fixes the physical pair of labels, and \(W(a\otimes b)=\mathbf1_{a\le b}\), giving \(D(H)=1\) and \(D(f_0(H))=2\) via Definition 5.17 (adjacent contributions weighted \(1,2,3\) left-to-right).

The proof supports the source's connectivity argument as a corollary when \(n>2\) or \(\ell(\mu)\le2\): classical arrows preserve \(D\); a nonmaximal component has an outgoing arrow increasing \(D\) by one; and the maximal-energy classical component is unique by Lemma 5.19. No additional claim is made for arbitrary \(n=2,\ell(\mu)>2\).
