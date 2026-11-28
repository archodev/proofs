# Complete bipartite components uniquely maximize the UNI coupon cover time

**Primary source:** [Original problem](https://arxiv.org/html/2611.11345v1#S4).

**Verified scope:** All positive degrees d whenever 2d divides n: union of K_(d,d) uniquely maximizes discrete mean via Poissonized stochastic order. Nonmultiples not covered.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# The uniform graph coupon collector is maximized by complete bipartite components

**Status: full all-order solution of the cubic target, in fact for every regular degree.** For each \(d\ge1\), every finite simple \(d\)-regular \(n\)-vertex graph \(G\), and every \(t>0\), in the rate-one-per-source Poisson model of the actual uniform uncovered-neighbor process,
\[
 \Pr(T_G\le t)\ \ge\
 \left(1-e^{-dt}\sum_{j=0}^{d-1}\frac{(dt)^j}{j!}\right)^{n/d}.
\]
Equality at any positive \(t\) holds if and only if every component is \(K_{d,d}\). In particular, whenever \(2d\mid n\), disjoint unions of \(K_{d,d}\) uniquely maximize the expected original discrete cover time, up to isomorphism. This settles all \(6\mid n\) in degree three, not just large orders or bounded component sizes. For orders not divisible by \(2d\) the display still supplies a strict bound, not an exact maximizing graph classification.

**Source and scope.** Xingchao Deng and Guoqing Wang, *Extremal graphs for Alon's graph coupon-collector conjecture*, arXiv:2611.11345v1 (8 November 2026), https://arxiv.org/html/2611.11345v1. They prove complete degree-two classifications in Theorem 1.1 and Corollary 3.4, general-degree sufficiently-late survival extremality at each fixed admissible order in Corollary 4.3, and eventual expected-time extremality over uniformly bounded connected-component orders in Theorem 4.4. This document proves the exact unrestricted admissible-order result, for the original uniformly chosen uncovered neighbors (UNI), not rank rules. Focused searches for the exact title/ID, “complete bipartite graph coupon collector stochastic extremality,” and Poisson-geometric-mean generators found no exact prior statement or proof beyond those limited results. General-degree extension is one strengthening of the same result, not separate tally per degree. No publication or contact.

## A comparison valid from every partial state

Let \(S\) denote the current set of uncovered vertices. Each vertex \(a\) has an independent rate-one clock, and at its ring covers one uniformly chosen vertex of \(N(a)\cap S\) if that set is nonempty. Put \(\ell_a=|N(a)\cap S|\). The rate of deleting a coupon \(u\in S\) is
\[
 q_S(u)=\sum_{a:u\in N(a)}\frac1{\ell_a}.
\]
All denominators in this sum are positive. Future hitting times depend only on \(S\); write \(P_S(t)\) for the probability of completing by time \(t\) when starting in state \(S\).

Let \(F_j(\lambda)=\Pr(\operatorname{Poisson}(\lambda)\ge j)\) for \(j\ge0\). Thus \(F_0=1\), and \(F_j'(\lambda)=F_{j-1}(\lambda)-F_j(\lambda)\) for \(j\ge1\). Define
\[
 \Phi_S(t)=\prod_a F_{\ell_a}(dt)^{1/d}.
\]
For \(S=\varnothing\) it is 1; for every nonempty \(S\) it tends to zero at \(t=0\). We prove \(P_S(t)\ge\Phi_S(t)\) for all \(S,t\).

### Scalar Poisson ratio fact

Fix \(\lambda>0\) and let \(a_j=F_{j-1}(\lambda)/F_j(\lambda)\) for \(j\ge1\). The sequence \(a_j\) is strictly increasing: \(a_j=1+\Pr(\operatorname{Poisson}(\lambda)=j-1)/F_j(\lambda)\), and its last ratio's reciprocal is
\[
 \frac{F_j(\lambda)}{\Pr(\operatorname{Poisson}(\lambda)=j-1)}
 =\sum_{m=1}^{\infty}\frac{\lambda^m}{j(j+1)\cdots(j+m-1)},
\]
which is strictly decreasing in \(j\).

Also \(a_j/j\) is nonincreasing. Indeed write
\[
 F_j(\lambda)=e^{-\lambda}\frac{\lambda^j}{j!}S_j,\qquad
 S_j=\sum_{m=0}^\infty
 \frac{\lambda^m}{(j+1)(j+2)\cdots(j+m)} .
\]
With the empty product equal to 1 this is valid also at \(j=0\). For each fixed \(m\) its summand is log-convex in the index \(j\) because each reciprocal positive affine factor is log-convex. Summing the pointwise geometric-mean inequalities and applying Cauchy–Schwarz proves \(S_j^2\le S_{j-1}S_{j+1}\). Therefore \(a_j/j=S_{j-1}/(\lambda S_j)\) is nonincreasing.

For any list of positive integers \(\ell_1,\ldots,\ell_d\), let \(b_i=a_{\ell_i}\). The arithmetic mean of these \(b_i\) with weights \(1/\ell_i\) is no more than their mean with weights \(1/b_i\): dividing the former weights by the latter gives \(b_i/\ell_i\), which is nonincreasing in \(b_i\). In detail, for \(p_i=(1/b_i)/\sum_j(1/b_j)\), the covariance under \(p_i\) of \(b_i\) and \(b_i/\ell_i\) is nonpositive, since its symmetric pair expansion consists of products of oppositely signed differences. Dividing the covariance inequality by \(\sum_i p_i b_i/\ell_i>0\) gives the claimed order of weighted means. The second mean is the harmonic mean, at most the geometric mean. Thus
\[
 \frac{\sum_i a_{\ell_i}/\ell_i}{\sum_i1/\ell_i}
 \ \le\ \frac d{\sum_i1/a_{\ell_i}}
 \ \le\ \left(\prod_i a_{\ell_i}\right)^{1/d}.
\]
The last inequality is strict if the \(\ell_i\) are not all equal, because the \(a_j\) increase strictly.

### Markov comparison and strictness

Use \(a_j\) at \(\lambda=dt\). Differentiating \(\Phi_S\) and accounting for deleting \(u\) gives
\[
 \frac{\Phi_S'(t)}{\Phi_S(t)}
 =\sum_{a:\ell_a>0}(a_{\ell_a}-1),\qquad
 \frac{\Phi_{S\setminus\{u\}}(t)}{\Phi_S(t)}
 =\left(\prod_{a:u\in N(a)}a_{\ell_a}\right)^{1/d}.
\]
The list in this last product has length \(d\) because \(G\) is \(d\)-regular. For each \(u\in S\), the scalar inequality proves
\[
 q_S(u)\left(\frac{\Phi_{S\setminus\{u\}}}{\Phi_S}-1\right)
 \ge \sum_{a:u\in N(a)}\frac{a_{\ell_a}-1}{\ell_a}.
\]
Summing over \(u\) cancels each positive denominator \(\ell_a\) by its \(\ell_a\) occurrences. Therefore \(\Phi_S'\le\sum_{u\in S}q_S(u)(\Phi_{S\setminus\{u\}}-\Phi_S)\) for all positive times. For \(S\ne\varnothing\), put \(\lambda_S=\sum_{u\in S}q_S(u)>0\). Multiplying by the integrating factor \(e^{\lambda_S t}\) and using \(\Phi_S(0)=0\) gives
\[
 \Phi_S(t)\le\sum_{u\in S}q_S(u)\int_0^t
 e^{-\lambda_S(t-v)}\Phi_{S\setminus\{u\}}(v)\,dv .
\]
One may first integrate from any positive \(\epsilon\) and then pass to zero by continuity. The true \(P_S\) satisfies equality in the same formula with \(P\) replacing \(\Phi\), by conditioning on the exponential holding time and which coupon is covered first. Starting with \(P_\varnothing=\Phi_\varnothing=1\), induction on \(|S|\) proves the comparison.

If two distinct vertices \(u,w\) have partially overlapping neighborhoods, \(0<|N(u)\cap N(w)|<d\), then in \(S=V\setminus\{u\}\) the sources incident with \(w\) have a mixture of remaining sizes \(d-1\) and \(d\). The scalar step for \(w\) is strict at every \(t>0\). Integrating yields \(P_{V\setminus\{u\}}(t)>\Phi_{V\setminus\{u\}}(t)\) at all positive times. From \(S=V\), the first deletion is \(u\) with positive probability; applying the first-step formula propagates the strict inequality to \(P_V\) at every positive time.

Conversely if all neighborhood intersections are empty or full, choose an equality class \(C\) of vertices with common open neighborhood \(D\), \(|D|=d\). For every \(a\in D\), its neighbors are exactly \(C\): any neighbor \(w\) of \(a\) has \(N(w)\cap D\ne\varnothing\), hence \(N(w)=D\). It follows that \(|C|=d\), and \(C\cap D=\varnothing\) because no vertex is its own neighbor. All edges incident to either class are exactly those of a connected \(K_{d,d}\) component. Thus the graphs without a strictness witness are precisely unions of these components.

At the initial state \(\Phi_V(t)=F_d(dt)^{n/d}\). In \(K_{d,d}\), the two classes each have total clock rate \(d\) and cover the other class in exactly \(d\) rings. Their completion times are independent \(\operatorname{Gamma}(d,\mathrm{rate}\ d)\) variables (consider the independent clocks on the two classes); across components all clocks are independent too. Thus the displayed bound is attained for the union. Finally superposing the \(n\) clocks gives total rate \(n\) and independent uniform labels, independent of waiting times, so \(\mathbb E N_G=n\mathbb E T_G\). Integrating the strict survival inequality proves the exact expected discrete-cover extremum and uniqueness. This is a continuous-time CDF dominance result; no unpoissonized discrete-time CDF comparison is claimed here.

For a numerical check at \(n=6,d=3\), the extremum equals \(63/8\): with \(s(t)=e^{-3t}(1+3t+9t^2/2)\), one has \(\int_0^\infty s=1,\ \int_0^\infty s^2=11/16\), so \(6\int(2s-s^2)=63/8\).
