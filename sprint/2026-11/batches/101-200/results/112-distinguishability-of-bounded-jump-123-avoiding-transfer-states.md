# Distinguishability of bounded-jump 123-avoiding transfer states

**Primary source:** [Original problem](https://arxiv.org/html/2610.02526v1#S9.SS1).

**Verified scope:** No two active profiles merge while preserving scalar future continuation counts. No claim of unrestricted scalar rational realization minimality for every bound.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [nadler-123-minimal-transfer.py](../replay/112/nadler-123-minimal-transfer.py)
- [nadler-123-minimal-transfer-zeta.py](../replay/112/nadler-123-minimal-transfer-zeta.py)

---

# Minimal active-profile quotient for bounded-adjacency 123-avoiders

**Primary source.** Nathaniel Nadler, [123-Avoiding Permutations with an Adjacency Constraint, arXiv:2610.02526v1](https://arxiv.org/html/2610.02526v1#S9.SS1), Definition 4, Theorem 2, Corollary 4, Remark 1 and §9.1. For a fixed integer \(m\ge1\) the admissible permutations avoid 123 and adjacent jumps larger than \(m\). The author supplied \(D_m=2^{m+1}-m-1\) realizable active profiles, and explicitly left open whether two distinct profiles can have identical future counting behavior and thus merge (Remark 1; §9.1 also asks the broader minimal-state question). The result below shows **all \(D_m\) individual profiles are pairwise distinct even by their scalar future continuation counts**, resolving that precise quotient question. It does not infer minimal arbitrary rational linear-representation dimension from this pairwise distinction.

The source/priority screen verified only v1 in the [arXiv submission history](https://arxiv.org/abs/2610.02526); exact searches of the paper ID/title, minimality, recurrence, and MathDB found no same result (as of this bounded screen on 2026-11-28). This is not a priority guarantee.

## 1. Exact minimality for preserving individual future counts

After reaching length \(n\ge m+1\), the old profile records the deficits \(d_i=n-\pi_i\) corresponding to the consecutive active initial insertion sites. The active symbols are \(j=0,\ldots,\ell-1\) for a profile \(\omega=(d_1,\ldots,d_\ell)\). The dead state has length zero and no legal moves. The source transfer maps are:
* Front \(j=0\): form \(0,d_1+1,\ldots,d_\ell+1\).
* Internal \(1\le j<\ell\): form \(d_1+1,\ldots,d_j+1,0\).
* In either case discard the first occurrence of \(m\) and everything after it. (No value can exceed \(m\) before this trim.) Its remaining list is the child profile.

All realizable nondead profiles have distinct digits in \([0,m-1]\) and are either strictly increasing, or have all but their last digit increasing and their last digit equal to the mex of those preceding digits and smaller than their maximum. At the source initialization length \(m+1\), all profiles including dead occur: the initial multiplicities are 1 for increasing/dead, and a positive ballot count for terminal ascent (source Theorem 4). Thus none can be dismissed as inaccessible.

For a profile \(\omega\) let
\[
 h_\omega(t)=\max\{r:0\le r\le\ell;\ d_i+t<m \text{ for all }i\le r\}
 \quad(0\le t\le m).
\]
This is the length of its old prefix surviving \(t\) successive front insertions. At times through \(m\), every newly inserted digit has age at most \(m-1\), so it does not obstruct. The function \(h_\omega\) determines the entire profile. It gives the length from \(h_\omega(0)\) and then each running maximum \(r_i=\max_{j\le i}d_j\), from the largest \(t\) for which \(h_\omega(t)\ge i\), namely \(m-1-r_i\). Running maxima equal the actual digits through position \(\ell-1\), and the final one either is a strict increase, again equal to the actual digit, or repeats its predecessor, in which case the final digit is the forced mex.

Write \(F_k(\omega)\) for the number of valid histories of \(k\) future insertions. The number of legal next labels is \(\ell\), so differing profile lengths are detected by \(F_1\). For distinct profiles \(\omega,\eta\) of the same length, choose the first \(t\) where \(h_\omega(t)\ne h_\eta(t)\), say \(h_\omega(t)<h_\eta(t)\). Then \(1\le t\le m-1\) because at \(t=0\) they have equal length and at \(t=m\) both functions vanish.

Track each original digit by its original index and every later digit by its birth time, using symbols rather than numeric deficits. After any moves, the surviving original indices are a prefix in their original order, interspersed with the new symbols. A tentative child is formed in this symbolic list by exactly the prepend or prefix-and-append operations above; trim only depends on which digits have aged out. Through time \(s\le t\) no new symbol has aged out, so the sole possible first trim is at the original index \(h_\omega(s)+1\), if that index is present; if it is absent all remaining original indices are smaller and there is no trim. The same holds for \(\eta\). Thus, by induction, through time \(t-1\) the two lists are symbol-by-symbol identical after each common history and allow exactly the same labels. In particular they have the same set of histories through length \(t\). After each such length-\(t\) history, the tentative list is the same and the final list for \(\omega\) is a prefix (possibly equal) of that for \(\eta\), because their first possible trim positions are ordered. For the all-front history, both profiles still contain exactly \(h_\omega(t)\), respectively \(h_\eta(t)\), old symbols and exactly \(t\) new symbols. Here the inequality is strict. Taking the sum of child list lengths over all common histories of length \(t\), which counts histories of length \(t+1\), gives
\[
 F_{t+1}(\omega)<F_{t+1}(\eta).
\]
Thus the first \(m\) positive-length continuation counts distinguish all profiles, including dead. In particular the only quotient of the active state set preserving individual continuation counts is the identity, even if equivalence is defined only by the unlabelled scalar counts. An equitable weighted quotient (each source state in a block has equal total outgoing multiplicity into each target block), an unlabelled rooted-tree isomorphism quotient, and an insertion-label language DFA quotient all preserve these counts and so cannot be smaller. In the partial deterministic automaton all profiles accept stopping, including dead, and if one requires a total DFA there is additionally a nonaccepting sink for invalid insertion labels. This is an exact exponential lower and upper bound in the per-profile model.

## 2. Generating-matrix distinction

Let \(T=T_m\) count the transitions, with rows as origins, and let \(v=v_m\) be the row of start multiplicities at \(n=m+1\). The stable scalar sequence is \(s_k=vT^k{\bf1}=a_{m+1+k,m}\). The smallest arbitrary rational linear representation of this scalar sequence alone is its Hankel rank, not the number of distinct per-profile functions. With no assumption that a state represents a profile, linear combinations can potentially reduce dimension. The eventual recurrence degree is instead the denominator degree of \(\sum_{k\ge0}s_k z^k\) in lowest terms, so nilpotent/transient modes can make it smaller than the full Hankel rank. These distinctions are essential.


## 3. Exact zero-eigenvalue structure and universal eventual upper bound

For every \(m\), \(\operatorname{rank} T=D_m-1\) and the zero eigenvalue has algebraic multiplicity exactly \(m\). Its Jordan part is one block of size \(m\). In fact the first nonzero characteristic coefficient at \(\lambda=0\) has magnitude the Fibonacci number \(F_m\) (\(F_1=F_2=1\)). Therefore every aggregate stable sequence has eventual recurrence degree at most \(D_m-m\); this statement does not assume the absence of cancellations at nonzero eigenvalues.

Here is a direct proof. If \(m=1\), the active profile \((0)\) maps to itself and dead has no transitions, so all the assertions are immediate. Now \(m\ge2\). Put \(H=m-1\). Let \(U(S)\) be the increasing profile on the set \(S\subseteq\{0,\ldots,H\}\), with \(U(\emptyset)\) dead, and let \(D(S)\) denote the increasing list on \(S\) followed by \(\operatorname{mex}S\) when \(S\) is noninitial, meaning not \(\{0,\ldots,|S|-1\}\). These are precisely the terminal-ascent profiles. Define \(K=U(\{1,\ldots,H\})\), and write \(S^-\) for \(S\) with its maximum removed when \(S\ne\emptyset\). For \(Q\subseteq\{0,\ldots,H-1\}\), let
\[
 \operatorname{sh}(Q)=\{q+1:q\in Q\},\quad
 F(Q)=U(\{0\}\cup\operatorname{sh}(Q)),\quad
 J(Q)=\begin{cases}D(\operatorname{sh}(Q)),&Q\ne\emptyset,\\ U(\{0\}),&Q=\emptyset.\end{cases}
\]
Because the shifted nonempty set omits 0, its \(D\) has last digit 0. The only profiles with no 0 that can be children are the trimmed internal insertions from saturated \(D\) states (one at their final insertion sites), of type \(U(\operatorname{sh}(Q))\) for proper \(Q\subsetneq[0,H-1]\), where \(Q=\emptyset\) is allowed. This follows directly from the shift-and-trim rule: untrimmed transitions retain the new zero, front insertion retains it even if trimmed, and among internal moves the old digit \(H\) can lie before the insertion only if it is at the end of the increasing part of a \(D\) state and the insertion follows it. In particular the column \(K\) is zero. The dead row is also zero.

Let \(\widehat T=T+e_{\emptyset}e_K^\top\), so the sole dead-row equation is replaced by \(y_K=w_\emptyset\) in the system \(\widehat T y=w\). For use in differences of nondead equations, write \(w_{U(\emptyset)}^*=0\) and \(w_p^*=w_p\) otherwise, because the dead equation for the original \(T\) was zero. The full set of inverse equations can be solved by the following four groups of unit pivots.
1. For any \(Q\subseteq[0,H-1]\), subtract the \(U(Q)\) equation of \(T\) from the \(U(Q\cup\{H\})\) equation. The fronts coincide, and the extra internal site produces \(J(Q)\). For \(Q=\emptyset\), directly the only successor of \(U(\{H\})\) is \(U(\{0\})\), so the same conclusion holds. Thus \(y_{J(Q)}=w_{U(Q\cup\{H\})}-w_{U(Q)}^*\).
2. For proper \(Q\subsetneq[0,H-1]\), subtract the \(U(Q\cup\{H\})\) equation from the \(D(Q\cup\{H\})\) equation. The fronts coincide after trimming at \(H\), all but one internal site coincide, and the extra internal site trims to \(U(\operatorname{sh}Q)\). Thus \(y_{U(\operatorname{sh}Q)}=w_{D(Q\cup\{H\})}-w_{U(Q\cup\{H\})}\).
3. For nonempty \(Q\subseteq[0,H-1]\), subtract the \(U(Q^-)\) equation from the \(U(Q)\) equation to give
\[
 y_{F(Q)}-y_{F(Q^-)}+y_{J(Q^-)}
       =w_{U(Q)}-w_{U(Q^-)}^*.
\]
For singleton \(Q\), \(F(Q^-)=J(Q^-)=U(\{0\})\) cancel and the equation is still true. This solves the increasing states containing 0 in order of their size, since the singleton column \(U(\{0\})\) was handled by group 1. In particular
\[
 y_{F(Q)}=w_{U(Q)}-\sum_{\emptyset\ne P\prec Q}
       \big(w_{U(P\cup\{H\})}-w_{U(P)}\big),
\]
where \(\prec\) runs over strict initial prefixes of the sorted list for \(Q\).
4. For noninitial \(Q\subseteq[0,H-1]\), subtract the \(U(Q)\) equation from the \(D(Q)\) equation. The front of the latter is \(D(\{0\}\cup\operatorname{sh}Q)\); the only further added site produces \(J(Q)\). Thus
\[
 y_{D(\{0\}\cup\operatorname{sh}Q)}
 = w_{D(Q)}-\sum_{\emptyset\ne P\preceq Q}
      \big(w_{U(P\cup\{H\})}-w_{U(P)}\big).
\]
This includes the entire prefix \(P=Q\). The shifted base set with 0 has forced mex \(1+\operatorname{mex}Q\), so these are exactly the terminal-ascent states whose increasing part contains 0.

The pivots cover all coordinates: group 1 gives terminal-zero states plus \(U(\{0\})\); group 2 gives the \(U\) states omitting 0 except \(K\); group 3 gives the remaining \(U\) states containing 0; group 4 gives the remaining \(D\) states; and the modified dead row gives \(K\). The inverse formulas use integers, so \(\widehat T\) is unimodular and \(T\) has rank \(D_m-1\).

Put \(B=\widehat T^{-1}\). Assign each \(U(S)\) and \(D(S)\) base size \(|S|\), disregarding the final \(D\) digit. By the displayed formulas, every nonzero \(B_{pq}\) increases base size by at most one from row \(p\) to column \(q\). The same is true for row \(K\), \(y_K=w_\emptyset\). Thus \((B^j)_{\emptyset,K}=0\) for \(j<m-1\). At \(j=m-1\), paths contributing to this matrix entry must increase size on every step. Groups 3 and 4 never increase size, and neither does row \(U(\{0\})\). All increases are by groups 1 and 2 on a set \(S\) omitting 0, replacing it by \(\operatorname{sh}^{-1}(S)\cup\{H\}\). Starting from empty this follows precisely the base sets \(\{m-r,\ldots,m-1\}\) after \(r=1,\ldots,m-1\) steps. The type coefficients with rows/columns \(U,D\) along this path are
\[
 L=\begin{pmatrix}-1&1\\1&0\end{pmatrix}.
\]
Indeed a row \(U\) uses group 2 and a row \(D\) uses group 1. Even at the initial empty row, group 2 gives that same \(U\) row. All intermediate nonempty sets in this path omit 0 and are proper, so both types used in this argument exist. We start and finish in type \(U\); therefore \((B^{m-1})_{\emptyset,K}=(L^{m-1})_{UU}=(-1)^{m-1}F_m\ne0\).

Finally the elementary rank-one determinant identity gives
\[
 \det(\lambda I-T)
 =\det(\lambda I-\widehat T)
  \left(1+e_K^\top(\lambda I-\widehat T)^{-1}e_\emptyset\right).
\]
Expand the inverse as \(-\sum_{j\ge0}\lambda^j B^{j+1}\) near 0. Because \(\widehat T e_K=e_\emptyset\) and row \(K\) of \(B\) equals \(e_\emptyset^\top\), the constant in the parenthesis cancels and for \(j\ge1\) its coefficient is \(-(B^{j-1})_{\emptyset,K}\). It first appears at degree \(m\) with magnitude \(F_m\). The other determinant has constant \(\pm1\). This proves the claim, including the Jordan assertion from geometric multiplicity 1.

## 4. Exact scalar minimal dimensions through m=12; remaining all-m issue

The companion replay constructs profiles and transitions using the source formulas, and uses the explicit initial vector from Theorem 4: for \(D(S)\) with profile length \(\ell\), its coordinate is
\[
 \frac{h+1}{N+1}\binom{2N-h}{N},
 \qquad N=m+1-\ell,\quad h=\max S-\ell+1.
\]
For each \(1\le m\le12\), Berlekamp–Massey over the prime field \(\mathbb F_{1000003}\) on the first \(2D_m+2\) terms of \(s_k=vT^k\mathbf1\) gives full linear complexity \(D_m\):
\[
 (D_1,\ldots,D_{12})=(2,5,12,27,58,121,248,503,1014,2037,4084,8179).
\]
This is not merely evidence for these m: a rational Hankel matrix cannot have smaller rank than the rank of its integer entries modulo a prime (lift a nonzero minor). The Hankel-rank/linear-complexity equivalence, or direct Hankel-minor verification, then gives the lower bound \(D_m\) over \(\mathbb Q\) and hence over \(\mathbb R\). The source representation gives the matching upper bound. A full-rank realization has both controllability and observability of dimension \(D_m\), so its scalar minimal characteristic polynomial is the full characteristic polynomial of \(T\). Using the zero structure proved above, the exact eventual recurrence orders are
\[
 (D_m-m)_{m=1}^{12}=(1,3,9,23,53,115,241,495,1005,2027,4073,8167).
\]

These dimensions refer to the source's stable initialization \(s_k=a_{m+1+k,m}\). If a single rational linear matrix is required to reproduce the entire sequence \(a_{n,m}\) from \(n=0\), the first \(m+1\) entries cannot simply be omitted. For the same twelve m, the exact full-sequence Hankel dimension is \(D_m+m+1=2^{m+1}\). Indeed for reduced \(P/Q\), with \(Q(0)=1\), the global Hankel dimension is \(\max(\deg Q,\deg P+1)\): a recurrence from its first possible step is precisely a polynomial recurrence whose product with the GF has degree below the order. The stable GF has denominator degree \(D_m-m<D_m\), so its numerator has degree \(D_m-1\). The full GF is its shift by \(z^{m+1}\) plus the polynomial of degrees 0 through m; multiplying this latter polynomial by \(Q\) has degree at most \(D_m\), so cannot cancel the shifted numerator's top coefficient at degree \(D_m+m\). The reduced denominator is unchanged because adding a polynomial and multiplying by a monomial cannot cancel a factor of \(Q\).

For arbitrary m, the scalar rank upper bounds \(D_m\) (stable Hankel), \(D_m-m\) (eventual order), and \(D_m+m+1\) (full Hankel) are proved; the finite replay confirms equality through 12. Showing absence of all nonzero spectral cancellations for every m, or an exponential lower bound for an unrestricted scalar representation without preserving individual profile continuations, is a separate unresolved part of the broader interpretation. The all-m exact minimal quotient preserving individual future extension counts, the unlabelled and labeled quotients based on profiles, and the eigenvalue-zero theorem are unconditional.


## 5. The scalar always sees the entire nilpotent part; restrictions on cancellation

The earlier finite dimensions can be related for **every** \(m\), even without excluding nonzero spectral cancellations. Let \(d_m\) denote the actual eventual recurrence order of the aggregate scalar sequence. Then the stable Hankel rank is \(d_m+m\), and the full \(n\ge0\) Hankel rank is \(d_m+2m+1\). Also, every canceled monic factor of the nonzero characteristic polynomial must have constant term \(\pm1\).

To prove this, let \(P_0\) be the rational spectral projection to the generalized zero eigenspace. The rank-one map \(T^{m-1}P_0\) is
\[
 T^{m-1}P_0 = \frac{(-1)^{m-1}}{F_m}e_K e_\emptyset^\top .
\]
Indeed \(e_K\) spans the right zero eigenvectors, and the only left zero eigenvector direction is \(e_\emptyset^\top\). The normalization comes from \(z=B^{m-1}e_K\): for \(i=1,\ldots,m-1\), \(T B^i e_K=B^{i-1}e_K\), because the correction is scalar \((B^i)_{K,K}=(B^{i-1})_{\emptyset,K}=0\). Thus \(z\) lies in the generalized zero eigenspace and \(T^{m-1}z=e_K\); by the shortest-path computation \(e_\emptyset^\top z=(-1)^{m-1}F_m\). For \(m=1\), both \(K\) and the zero eigenspace are just dead, giving the same claim.

The scalar polynomial contribution of the nilpotent block to \(v(I-zT)^{-1}\mathbf1\) therefore has degree exactly \(m-1\), with top coefficient \((-1)^{m-1}/F_m\): the initial coordinate \(v_K\) is 1, as is the output at dead. The invertible part of the transfer gives a strictly proper rational function (its resolvent tends to zero at infinity), so cannot cancel this polynomial coefficient. If \(P/Q\) is the actual reduced stable GF, then \(\deg P=\deg Q+m-1=d_m+m-1\). Adding the finite beginning and shifting by \(z^{m+1}\) gives numerator degree \(d_m+2m\) with the same reduced denominator; the extra polynomial's product with \(Q\) has lower degree. This proves the dimensions stated above.

Finally \(Q\) divides \(\det(I-zT)\) and, normalized by \(Q(0)=1\), has integer coefficients by Gauss's lemma; \(P=Q\sum s_kz^k\) has integer coefficients too. Since the leading coefficient ratio \(P_{\mathrm{top}}/Q_{\mathrm{top}}\) is \((-1)^{m-1}/F_m\), the coefficient \(Q_{\mathrm{top}}\) is divisible by \(F_m\). On the other hand it divides (up to sign) the top coefficient of the full \(\det(I-zT)\), whose magnitude is \(F_m\). Thus canceling factors of the reciprocal characteristic polynomial have top coefficient \(\pm1\), or equivalently canceling monic factors in the characteristic polynomial's nonzero part have constant term \(\pm1\). This observation narrows but does not eliminate possible cancellations.


As one consequence for the broad scalar model, the product of the magnitudes of the \(d_m\) nonzero roots of its minimal recurrence polynomial is \(F_m\), by this constant-term result (with algebraic multiplicities). They are eigenvalues of the source transfer and have modulus at most its spectral radius \(<4\), as proved in the source. Thus \(F_m\le4^{d_m}\) and \(d_m\ge\log_4 F_m\), a universal linear lower bound \((\log_4\varphi)m-O(1)\), with \(\varphi=(1+\sqrt5)/2\). It is not an exponential lower bound for arbitrary scalar linear realizations.


**Guaranteed procedure for a given m (not a closed all-m growth law).** Let \(D=D_m\). Generate the first \(2D\) terms of \(s_k\) from the source transition formulas. The \(D\times D\) leading Hankel matrix has the rank of the infinite one: Cayley–Hamilton expresses all later rows and columns in their first \(D\) counterparts. Each entry is at most \(U=4^{m+2D}\) by Catalan domination. By Hadamard, every minor has absolute value at most \(D^D U^D\). Thus reducing modulo any prime larger than that explicit bound preserves the rank exactly; Berlekamp–Massey over that field gives the stable minimum dimension \(r_m\) from the \(2D\) terms. Then the exact eventual order is \(r_m-m\) and the exact full minimum dimension is \(r_m+m+1\). This algorithm can certify any specified \(m\) with no unproved spectral assumption, but it still runs on the exponential-size transfer and does not prove \(r_m=D_m\) universally. Replay with argument 12 to include both additional exact checks above.

## 6. Exact linear minimum for preserving labeled extensions

The full labeled residual functions are linearly independent over every field. Thus \(D_m\) is the minimum arbitrary linear dimension when one must recover acceptance of any specified insertion-site word from any specified initial profile. This differs from the univariate count.

For profile \(\omega\) let \(e_i=m-\max_{j\le i}d_j\) for its indices \(i\), then pad to \(m\) positions with zeros. The deadline vector is nonincreasing, positive before padding, and strictly decreasing there except for a possible repeat of the final two positions (terminal ascent). It determines the profile. Order these vectors componentwise.

For a target \(\omega\), construct its test word by testing its positive positions from right to left at times \(t=e_i-1\), where time means the number of actions already performed. If two deadlines repeat, skip the left one. The scheduled times strictly increase. Fill intervening actions with front insertion. To test original position \(i\), use insertion label \(f+i-1\), where \(f\) is the number of preceding time-filling fronts and \(i\) is one-based. For the dead target take the empty word.

The test word is legal from a candidate \(\eta\) iff its deadline vector dominates that of \(\omega\). Indeed before a test at \(i\), every earlier test concerned a larger index and cuts at that larger index, retaining all original positions before it and placing its own fresh symbol after the new target \(i\). The \(f\) time-filling fresh symbols are always at the front. Through the duration of the word no fresh symbol expires. Thus if original position \(i\) survives, it is the \((f+i)\)th symbol, and the test label exists. If it does not, there are at most \(f+i-1\) symbols: either an earlier original index expired, trimming away all earlier test-created symbols along with the suffix, or the initial list had length less than \(i\), in which case a larger-index test would already have failed if there was one. A legal internal test then cuts at \(i\), retaining all still-alive smaller original positions. If the label is 0 then \(i=1\) and this is the final test, so no later cut is needed. Hence each test succeeds exactly when the candidate deadline at its position exceeds the scheduled time. A time-filling front does not fail on any candidate meeting the inequalities because the original symbol needed for the next test still survives. Skipping a repeated deadline is valid by monotonicity. This proves the equivalence.

The matrix of residual evaluations at these words is therefore a poset zeta matrix, triangular with diagonal ones in a linear extension; it has rank \(D_m\) over every field. Any linear realization preserving all profile-specific labeled histories factors this matrix through its state dimension. The source transfer attains that minimum. The companion replay checks the test against all profile pairs for \(m\le8\).

## 7. Exact linear minimum for the aggregate labeled series; primitive core

For the matrices \(T_j\) of individual site labels, the aggregate noncommutative series \(L(w)=vT_w{\bf1}\) with the actual source initial vector also has minimum dimension \(D_m\) over \(\mathbb Q\). Its observability was proved by the zeta tests. For reachability, \(m\) front labels send all nondead states to the full increasing profile \(U_*=U(\{0,\ldots,m-1\})\), while killing the dead state. The resulting row is a positive multiple of \(e_{U_*}^\top\).

From \(U_*\) we can reach every profile except \(K\) explicitly. Start with an old descending permutation \((n,n-1,\ldots,1)\) for \(n\ge m+1\), and add high values \(n+1,\ldots,n+m\). For target \(U(S)\), put the desired highs \(L\) decreasing, then \(n\), then the remaining highs \(R\) decreasing, then \(n-1,\ldots,1\). This avoids 123 (it is two decreasing blocks followed by smaller decreasing values), and obeys the adjacency bound unless \(R=\{n+m\}\), exactly the excluded \(K\). The first low value \(n\) stops the profile after \(L\). For a terminal-ascent target \(D(S)\), put the first desired highs \(L\) decreasing, then the desired terminal value \(p=n+m-\operatorname{mex}S\), then the remaining highs \(R\) decreasing, then all old entries descending. As \(p\) exceeds all highs in \(R\), by the mex property, the high portion is two decreasing blocks, and the lower decreasing suffix cannot create a 123. All jumps hold, and the required ascent stops the profile at \(p\). In either construction, deleting the new maxima in descending order preserves the constraints: the neighbors of a deleted maximum are both among its preceding \(m\) values, so replacing their two incident gaps by their mutual gap is legal. This yields the desired insertion word. For \(m=1\), \(U_*\) is the only reachable state and \(K\) is dead instead.

Thus the label-reach rows from \(v\) include a nonzero multiple of each coordinate row except \(K\); the empty word gives \(v_K=1\). These rows span all dimensions, and pairing them with the zeta observability words proves that the noncommutative Hankel rank is \(D_m\). This also works over fields in which the total initial nondead weight is nonzero. Over every field the individually initialized result in §6 is unchanged. This result does not infer univariate Hankel rank.

The same construction proves that all nondead states except \(K\) (for \(m\ge2\)) form one primitive SCC: they are reached from \(U_*\), return there by front synchronization, and \(U_*\) has a self-loop. The dead vertex has zero outdegree and \(K\) zero indegree. This verifies the source's primitive-core criterion for every \(m\), independently of possible univariate spectral cancellations.
