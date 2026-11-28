# When adjacent seasonal-risk probability determinants grow

**Source:** [Original problem](https://mathoverflow.net/questions/217457/is-this-2x2-determinant-sequence-positive-and-increasing).

**Complete for the stated adjacent determinant question**, November 28, 2026: the printed scope is false for nondegenerate dependent variables; in the intended independent-claims setting, the determinants are always positive and nondecreasing and are strictly increasing whenever all three distributions are nondegenerate. No net-profit or finite-moment assumption is needed.

Primary question: [MathOverflow 217457](https://mathoverflow.net/questions/217457/is-this-2x2-determinant-sequence-positive-and-increasing), 2015, lines 32–41. The current text assumes \(s_0>0\) but does not state independence; a visible commenter asks whether independence is intended. Another visible comment notes the trivial all-zero equality case, distinct from the genuinely decreasing Bernoulli example below. The same recurrences appear verbatim in Grigutis–Korvel–Šiaulys, [Ruin probability in the three-seasonal discrete-time risk model](https://www.vmsta.org/journal/VMSTA/article/50/read), equation (4), with independent claims in its model and a net profit assumption for survival probability. The theorem below does not address the separate numerical aside about determinants with a skipped row. No publication.

Let \(a_k,b_k,c_k\) denote the given probability masses, \(s_k=\Pr(X_1+X_2+X_3=k)\), and let \(\alpha,\beta,D_n\) have the exact definitions of the source. In particular \(D_n=\alpha_n\beta_{n+1}-\beta_n\alpha_{n+1}\), \(D_0=1\), \(D_1=1/(b_0c_0)\).

## 1. Dependent laws refute the literal strict inequality

Let \(X_1=X_2=X_3=Z\) with \(\Pr(Z=0)=p\in(0,1/2)\), \(\Pr(Z=1)=1-p\). Then \(s_0=p\), \(s_1=s_2=0\), so direct substitution into the posted recurrences gives
\[
 \alpha_2=-1/p^2,\quad \beta_2=-(2-p)/p,\quad
 \alpha_3=1,\quad \beta_3=-p(1-p).
\]
Therefore \(D_1=1/p^2\), \(D_2=(3-2p)/p\) and
\[
 D_2-D_1=(1-p)(2p-1)/p^2<0.
\]
In particular \(p=1/3\) gives \(D_1=9>D_2=7\), with all three marginals nondegenerate and \(\mathbb E(X_1+X_2+X_3)=2<3\). Independently, the literal independent scope without nondegeneracy has ties: if \(X_2=X_3=0\) almost surely, \(D_0=D_1=1\), even if \(X_1\) is nondegenerate.

## 2. A finite reflected kernel representation under independence

Assume from now on that the claims are independent and \(s_0=a_0b_0c_0>0\). Write \((ab)_k=\sum_{i=0}^k a_i b_{k-i}\).
For reserves \(u\ge0,v\ge1\), let \(P_{u,v}\) be the probability the forward three-step path started at \(u\), with increments \(1-X_1,1-X_2,1-X_3\), remains strictly positive at each step and ends at \(v\); put \(P_{u,0}=0\). With the convention \(s_j=0\) if \(j<0\),
\[
\begin{aligned}
 P_{u,v}&=s_{u+3-v} &&(v\ge3),\\
 P_{u,2}&=s_{u+1}-a_{u+1}b_0c_0,\\
 P_{u,1}&=s_{u+2}-a_{u+1}b_0c_1-c_0(ab)_{u+2}.
\end{aligned}
\]
For \(v\ge3\), a prior nonpositive reserve cannot recover in the at most two remaining steps. For \(v=2\), the sole excluded case is first reserve 0 followed by two claim-free steps. For \(v=1\), the excluded cases are second reserve 0 with \(X_3=0\), or first reserve 0, second reserve 1 with \(X_2=0,X_3=1\); these disjoint cases have the weights subtracted.

Interpret this kernel instead in reverse, with a column giving the distribution of the next reserve \(u\) from current \(v\). From \(v\ge1\), draw the same independent claims and take increments \(X_3-1,X_2-1,X_1-1\), requiring each of the first two intermediate reserves to be at least 1; the third reserve \(u\) is then automatically at least 0. Failure at either intermediate step kills, and \(v=0\) kills immediately. This reversal proves exactly the column probabilities \(P_{u,v}\) and shows the missing column masses are
\[
 \ell_0=1,\quad \ell_1=c_0+b_0c_1,\quad \ell_2=b_0c_0,
 \quad \ell_v=0\ (v\ge3).
\]
Indeed from \(v=1\), kill if \(X_3=0\) or if \(X_3=1,X_2=0\); from \(v=2\) kill iff \(X_3=X_2=0\).

For \(n\ge2\), let \(Q_n\) be the finite substochastic kernel on \(\{0,\ldots,n-1\}\) which makes this reverse transition and replaces the result \(u\) by \(\min(u,n-1)\) if it survives. Thus its rows \(0,\ldots,n-2\) equal those of \(P\) restricted to the first \(n\) columns, and its last row sums the rows \(u\ge n-1\). Use column-vector convention throughout. Every bounded number of consecutive all-zero-claim triples, with the number depending only on \(n\), forces killing from every state: at any \(v\ge3\) decrease by 3, and from 0, 1 or 2 die on the next such triple. This event has a common fixed positive probability. Consequently \((I-Q_n)^{-1}=\sum_{j\ge0}Q_n^j\) exists and \(\det(I-Q_n)>0\) (continuous nonzero determinant of \(I-tQ_n\) for \(0\le t\le1\)).

The exact identity is
\[
 \det(I-Q_n)=b_0c_0\,s_0^{n-1}D_n\qquad(n\ge2).
\]
To prove it, use formal variables \(f_0,\ldots,f_{n+1}\) and forms
\[
 L=f_0+(c_0+b_0c_1)f_1+b_0c_0 f_2,\qquad
 R_u=f_u-\sum_{v=0}^{u+3}P_{u,v}f_v\quad(0\le u\le n-2).
\]
The linear map to \((f_0,f_1,L,R_0,\ldots,R_{n-2})\) is triangular of determinant \(b_0c_0(-s_0)^{n-1}\), since \(P_{u,u+3}=s_0\). Solving in that order, with \(L,R_u\) fixed, the coefficients of \(f_0,f_1\) in \(f_j\) are exactly \(\alpha_j,\beta_j\): for \(f_2\) this follows from \(L\); in \(f_{u+3}\) substitution of \(f_2\) into its early-ruin correction gives \(-a_{u+1}\) in \(\alpha\) and \(-a_{u+1}(c_0+b_0c_1)+a_{u+1}b_0c_1+c_0(ab)_{u+2}=-a_{u+1}c_0+c_0(ab)_{u+2}\) in \(\beta\), in addition to the common convolution. The determinant of the map to \((L,R_0,\ldots,R_{n-2},f_n,f_{n+1})\) is consequently \(b_0c_0(-s_0)^{n-1}D_n\), moving its first two input coordinates to the end with even sign. Expand the last two identity rows. In the remaining \(n\)-square replace the top row \(L\) by \(L-\sum R_u\), then move it to the bottom with sign \((-1)^{n-1}\). Each coefficient of \(L\) is the full infinite column sum of \(I-P\), as verified from the missing masses. The new row is therefore precisely the last row of \(I-Q_n\). This proves the identity, and positivity of all \(D_n\).

## 3. Monotonicity by a cap enlargement

When changing the cap from \(n-1\) to \(n\), write \(e=e_{n-1}\), let \(r_v\) be the probability of an unreflected surviving transition to \(u\ge n\) from \(v\le n-1\), let \(p\) be the new state \(n\)'s column restricted to the old states, and \(t\) its self-loop probability. Then
\[
 Q_{n+1}=\begin{pmatrix}Q_n-er^\mathsf T & p\\ r^\mathsf T &t\end{pmatrix}.
\]
With \(A=I-Q_n\) and \(h^\mathsf T=r^\mathsf T A^{-1}\), add the last row of \(I-Q_{n+1}\) to the preceding row, then take the Schur complement of \(A\). This gives
\[
 \frac{\det(I-Q_{n+1})}{\det(I-Q_n)}
 =1-t+(1-t)h_{n-1}-h^\mathsf T p.
\]
The reverse transition is monotone pathwise in its initial reserve with common claims: survival and the unreflected destination are nondecreasing, so are the reflected destination and the event of overflow. Treat the cemetery as below 0. It follows that \(h_v\), the expected total number of overflow events before death under cap \(n-1\), is nonnegative and nondecreasing in \(v\). (Its expression as \(r^\mathsf TA^{-1}\) follows by summing the single-step expected counts.) Since \(p\ge0\) and \(\sum p_v\le1-t\), the determinant ratio is at least \(1-t\). Unreflected final reserve from state \(n\) is \(n-3+S\), so a self-loop requires \(S\ge3\), even at \(n=2\) where killing can occur first. Therefore
\[
 \frac{D_{n+1}}{D_n}
 \ge \frac{1-t}{s_0}\ge\frac{s_0+s_1+s_2}{s_0}\ge1\qquad(n\ge2).
\]
For the remaining steps, \(D_1\ge D_0=1\), and direct recurrence substitution gives
\[
 s_0D_2=\frac1{b_0}+
 \frac{c_1}{c_0}\left(1+\frac{a_0b_1}{b_0}\right)+\frac{a_0c_2}{c_0}.
\]
Thus \(D_2/D_1\ge 1/(a_0b_0)\ge1\).

## 4. Strictness when all three independent marginals are nondegenerate

The initial inequalities \(D_1>D_0,\ D_2>D_1\) follow because \(a_0,b_0,c_0\in(0,1)\). If \(s_1+s_2>0\), the lower bound in Section 3 is already strict thereafter. Otherwise each claim only has possible positive values at least 3, by independence and positive atom 0 for the other two claims.

For \(n\ge3\), from the new state \(n\) killing cannot occur in its first three-step transition, and the only way to land strictly below \(n\) is the all-zero triple. Thus \(p=s_0e_{n-3}\), \(1-t=s_0\), and
\[
 D_{n+1}/D_n=1+h_{n-1}-h_{n-3}.
\]
We show \(h_{n-1}>h_{n-3}\). Couple two chains at these states using the same claims. Choose finitely many all-zero triples until the lower chain is at \(w\in\{0,1,2\}\) and the upper is at \(w+2\); both remain within the cap so far. If \(w=1\) or 2, next choose \(X_2=X_3=0\) and a fixed positive value of \(X_1\). The lower chain dies during the first two reverse steps and the upper survives from \(w+2\ge3\), with reserve still positive. If \(w=0\), choose one fixed positive value of each claim; the lower is killed immediately, while the upper survives from reserve 2. Thereafter, with positive probability take enough repetitions of an all-positive triple to force an overflow in the surviving chain, since every repetition increases the unreflected reserve by at least 6. Every choice used has positive probability; by pathwise monotonicity the upper overflow count is never less than the lower count, and it is strictly greater on the event just constructed. This establishes strictness at every remaining step.

## 5. Exact when the entire independent sequence is strictly increasing

The condition “all three nondegenerate” can be weakened and characterized:
* If \(s_1+s_2>0\), all inequalities are strict iff \(b_0c_0<1\).
* If \(s_1+s_2=0\), all inequalities are strict iff at least two of the three marginals are nondegenerate.

For the first claim use \(D_1=1/(b_0c_0)\), the displayed formula for \(D_2\), and the strict Schur bound thereafter. If \(a_0b_0=1\), the positive mass at \(S=1\) or 2 is all in \(X_3\), making the \(c_1,c_2\) terms strictly positive.

For the second claim all positive claim values are at least 3. The first two inequalities require respectively that one of \(X_2,X_3\), and one of \(X_1,X_2\), be nondegenerate. This excludes having only \(X_1\) or only \(X_3\) nondegenerate. If only \(X_2\) is nondegenerate, then at the cap change \(n=2\) one has \(p=0\) and \(1-t=s_0\): from 2 the zero triple kills, and any positive claim in season 2 survives to at least 2. From 1 the first reverse step (with \(X_3=0\)) kills immediately, so \(h_1=0\). Hence \(D_3=D_2\).

Conversely suppose at least two marginals are nondegenerate. The first two inequalities are then strict. For the \(n=2\) cap change, if \(X_1\) is nondegenerate, the event \(X_1>0,X_2=X_3=0\) is an additional killing event from 2, giving \(1-t>s_0\). Otherwise \(X_2,X_3\) are both nondegenerate: \(p=0,\ 1-t=s_0\), and \(h_1>0\) because choosing both positive survives from 1 and overflows cap 1 immediately. For \(n\ge3\), use the coupling of Section 4, starting the final separation at lower reserve \(w\in\{0,1,2\}\) and upper reserve \(w+2\). If \(X_1\) is nondegenerate, for \(w=1,2\) choose \(X_1>0,X_2=X_3=0\); for \(w=0\) choose a positive value in one nondegenerate season among \(X_2,X_3\), which makes the upper reserve 2 survive. The upper reserve thereafter is at least 2. If \(X_1=0\) surely, both \(X_2,X_3\) are nondegenerate: for \(w=0\) take \(X_3>0\); for \(w=1\) take \(X_2>0,X_3=0\); for \(w=2\) take an all-zero triple, leaving the surviving upper chain at 1 while killing the lower. From the resulting upper state, repeatedly choosing fixed positive values in both nondegenerate seasons then survives and increases the unreflected reserve by at least 3 at each step; if the upper state is 1 here, season \(X_3\) is one of those positive seasons. Thus overflow occurs with positive probability after separation. This proves strictness for all \(n\).

## Priority check

Exact MO title/ID and independent seasonal-determinant searches found no exact prior theorem. The original 2016 paper discusses using finite differences of the recurrences for approximating survival probability, but does not prove monotonicity or even use the word “determinant.” [Grigutis–Jankauskas–Šiaulys, Multi seasonal discrete time risk model revisited](https://arxiv.org/abs/2207.03196) has no determinant statement, and [Gervė–Grigutis, Distribution of shifted discrete random walk generated by distinct random variables and applications in ruin theory](https://www.vmsta.org/journal/VMSTA/article/296/text) discusses different determinants: Vandermonde-like root systems and a generating-function system with determinant \(s^{\kappa N}-G_{S_N}(s)\), not \(D_n\) or its monotonicity. The visible 2015 thread supplies only all-zero equality; four collapsed comments were not retrieved in the web view. Priority is not asserted exhaustively.

## Separate skipped-row aside: negative sign proved, monotonicity not claimed

Let \(\widetilde D_n=\alpha_n\beta_{n+2}-\beta_n\alpha_{n+2}\). Under independence, \(\widetilde D_n<0\) for every \(n\). For \(n\ge2\), let \(\widetilde Q_n\) use states \(\{0,\ldots,n-1,n+1\}\), with the same reverse transition but every surviving destination \(u\ge n\) mapped to \(n+1\). All-zero triples still force killing after a uniform finite number (from \(n+1\) the next all-zero destination is \(n-2<n\)), so its determinant \(\det(I-\widetilde Q_n)>0\). In the Section 2 Jacobian proof use recurrence rows \(R_0,\ldots,R_{n-1}\) and boundary rows \(f_n,f_{n+2}\), rather than consecutive boundary rows. The triangular pivot product is \(b_0c_0(-s_0)^n\); expanding the two boundary rows now contributes an extra minus sign because the column \(n+1\) lies between the boundary columns. Subtract the recurrence rows from the mean row and move it to the bottom of the \((n+1)\)-square, with sign \((-1)^n\). The aggregate final row now sums destinations \(u\ge n\), and its sole identity entry on the remaining columns is at \(n+1\). Thus
\[
 \det(I-\widetilde Q_n)=-b_0c_0s_0^n\widetilde D_n.
\]
For \(n=0\), \(\widetilde D_0=\beta_2<0\). For \(n=1\), \(\widetilde D_1=-\alpha_3\) and \(\alpha_3=(1+a_0b_1/b_0+a_0c_1/c_0)/s_0>0\). This does not settle whether the skipped-row sequence is strictly decreasing, even under nondegenerate independence.
