# Factorial coefficient divisibility in Schur Hankel determinants

**Source:** [Original problem](https://mathoverflow.net/questions/261707/further-aspects-of-a-hankel-matrix-of-involution-numbers).

**Complete**, November 28, 2026. Exact source: Richard P. Stanley, [MathOverflow 261707](https://mathoverflow.net/questions/261707/further-aspects-of-a-hankel-matrix-of-involution-numbers), February 2017, Conjecture 2 and the following coefficient question. The sole public answer (Pietro Majer) explicitly handles Conjecture 1 only, with references to the earlier numerical involution determinant. Exact URL, title, power-sum/factorial wording, arXiv, and settlement-tracker searches did not find an exact prior proof of Conjecture 2. This is a bounded priority check, not a priority claim. The present proof is joint private analysis: the parent proposed the Appell and mixed-cycle group action, independently checked here; the red-permutation and gap formula below removes the quotient action explicitly.

Let \(J_r=r!\sum_{\lambda\vdash r}s_\lambda\), \(J_0=1\), and let \(M_n=[J_{i+j}]_{0\le i,j\le n}\). Stanley's notation \(n!!\) here means \(\prod_{j=0}^n j!\), not the usual double factorial. We prove every coefficient of \(\det M_n\) in the power-sum basis is an integer divisible by \(\prod_{j=0}^n j!\). In fact this product is the exact gcd of the coefficients.

## 1. An integral, determinant-preserving change of basis

The classical [Littlewood identity](https://people.smp.uq.edu.au/OleWarnaar/pubs/Bounded-Littlewood.pdf), equation (1.1.1) in Chapter 1, gives
\[
 \mathcal J(z)=\sum_{r\ge0}J_r\frac{z^r}{r!}
 =\prod_a(1-x_a z)^{-1}\prod_{a<b}(1-x_ax_bz^2)^{-1}.
\]
Its formal logarithm is
\[
 \log\mathcal J(z)=\sum_{r\ge1}p_rz^r/r
             +\sum_{r\ge1}(p_r^2-p_{2r})z^{2r}/(2r)
             =\sum_{\ell\ge1}t_\ell z^\ell/\ell,
 \quad
 t_{2r}=p_r^2,\quad t_{2r+1}=p_{2r+1}.
\]
This is equivalent to specializing independent variables \(t_\ell\) after the proof, which works over \(\mathbb Z[t_1,t_2,\ldots]\). All formal operations are performed over the rational coefficient ring degree by degree, and all of the exponential moments of \(\mathcal J\) and \(\mathcal J^{-1}\) are actually integral. Indeed, the cycle expansion of \(\exp(\sum t_\ell z^\ell/\ell)\) gives moments \(\sum_{\pi\in S_r}\prod_{C\in\pi}t_{|C|}\), and the inverse exponential gives \(\sum_{\pi\in S_r}(-1)^{\#\operatorname{cycles}(\pi)}\prod_Ct_{|C|}\). The cycle expansion follows by partitioning labels into cycles, of which \((\ell-1)!\) are possible on a fixed \(\ell\)-set.

Define monic Appell polynomials through
\[
 \sum_{i\ge0} P_i(X)\frac{s^i}{i!}=\frac{\exp(Xs)}{\mathcal J(s)}.
\]
Their coefficients are integral since they are binomial multiples of the inverse moments; their leading term is \(X^i\). Let \(\mathcal L(X^r)=J_r\). The matrix \(G_{ij}=\mathcal L(P_iP_j)\) is obtained from \(M_n\) by integral unitriangular congruence, so \(\det G=\det M_n\).

## 2. The free action proves the divisibility

The bivariate exponential series is
\[
 \sum_{i,j\ge0}G_{ij}\frac{s^i u^j}{i!j!}
 =\frac{\mathcal J(s+u)}{\mathcal J(s)\mathcal J(u)}
 =\exp\left(\sum_{a,b\ge1}
       (a+b-1)!t_{a+b}\frac{s^a u^b}{a!b!}\right).
\]
This is the labeled exponential formula for permutations on \(i\) distinctly labeled red points and \(j\) distinctly labeled blue points, with every cycle containing both colors and cycle weight \(t_\ell\) for length \(\ell\). Each chosen red/blue label set of sizes \(a,b\) yields \((a+b-1)!\) cyclic orders. Relabel the blue points by conjugation with \(S_j\), fixing each red point and preserving the weight. If such a relabeling commutes with a mixed-cycle permutation, it fixes every iterate of each red point, hence every point of every cycle. Thus the action is free, including the vacuous cases \(i=0\) or \(j=0\). In particular \(G_{ij}=j!Q_{ij}\) with \(Q_{ij}\) the integral weight sum of blue-label orbits. Factoring the \(j!\) from each column proves the conjecture.

## 3. Explicit coefficient formula without orbits

In a mixed-cycle permutation, erase the blue points but keep the labeled red points in their cyclic order. This leaves a permutation \(\sigma\in S_i\). The orbit is determined uniquely by \(\sigma\) and a nonnegative count of blue points in each red-to-next-red gap. The total \(b\) in any red cycle \(C\) must be positive; for a red cycle of length \(\ell\), there are \(\binom{\ell+b-1}{b}\) ways to allocate these \(b\) counts among its distinct red gaps. Conversely, restoring the gaps reconstructs one and only one blue-label orbit. Therefore
\[
 Q_{ij}=[v^j]\sum_{\sigma\in S_i}
       \prod_{C\in\sigma}\left(
           \sum_{b\ge1}\binom{|C|+b-1}{b}\,t_{|C|+b}v^b
       \right),
 \qquad
 \frac{\det M_n}{\prod_{j=0}^n j!}=\det[Q_{ij}]_{0\le i,j\le n}.
\]
The first identity includes \(Q_{00}=1\) and \(Q_{i0}=Q_{0i}=0\) for \(i>0\). For a power-sum monomial, the coefficient in the normalized determinant is a signed count: choose an outer permutation \(\tau\in S_{\{0,\ldots,n\}}\) and a red permutation and gap allocation for each \((i,\tau(i))\), with the stated monomial weight after \(t_{2r}\mapsto p_r^2,\ t_{2r+1}\mapsto p_{2r+1}\), then sum the signs \(\operatorname{sgn}(\tau)\). Negative coefficients really occur: \(n=2\) yields
\[
 t_2^3+3t_2t_4-2t_3^2=p_1^6+3p_1^2p_2^2-2p_3^2.
\]
Thus an unrestricted unsigned interpretation for those coefficients is impossible. When all \(t_\ell\) except \(t_2\) vanish, only red-blue transpositions survive, and \(Q_{ij}=\mathbf1_{i=j}t_2^i\). Consequently the coefficient of \(p_1^{n(n+1)}\) in the normalized determinant is exactly 1, proving sharpness of the factorial divisor.

A further formal consequence: every \(r\)-by-\(r\) minor at any row and column index sets of the full original Hankel matrix \([J_{i+j}]\) is divisible in the same power-sum ring by \(\prod_{j=0}^{r-1}j!\). On any sufficiently large leading square, solve the integral congruence as \(M=UQ\operatorname{diag}(0!,1!,\ldots)U^{\mathsf T}\) with integral \(U\). Cauchy–Binet expands any minor using distinct indices \(j_0<\cdots<j_{r-1}\), so every term contains \(\prod j_s!\), divisible by the displayed product. The leading \(r\)-square shows this uniform factor cannot be enlarged.
