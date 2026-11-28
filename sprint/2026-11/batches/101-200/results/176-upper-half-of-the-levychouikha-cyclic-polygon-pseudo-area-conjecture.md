# Upper half of the Lévy–Chouikha cyclic polygon pseudo-area conjecture

**Primary source:** [Original problem](https://arxiv.org/html/2609.00963v1#S1).

**Verified scope:** For all convex cyclic polygons with n≥5, A<P, both positions of the circumcenter; n=3,4 equality; sharp limit 1. Not the conjecture's lower half.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Paul Lévy's upper pseudo-area inequality for every convex cyclic polygon

**Theorem (full upper half of Conjecture (L)).** Let \(a_1,\dots,a_n>0\) be the edge lengths of a nondegenerate convex cyclic \(n\)-gon, let \(s=\frac12\sum_i a_i\), set \(P=s^2\sqrt{\prod_i(1-a_i/s)}\), and let \(A\) be its area. For every \(n\ge5\), \(A<P\). For \(n=3,4\), respectively, Heron's and Brahmagupta's formulas give equality. A regular \(n\)-gon with \(n\ge5\) satisfies this strict upper inequality; it is the lower comparator of (L), not an upper equality exception. No new lower claim is made here. The upper bound is sharp as a supremum for each \(n\), via cyclic polygons tending to a nondegenerate quadrilateral with \(n-4\) duplicate vertices.

**Sources and prior scope.** The exact assignment is the right-hand inequality of [A. R. Chouikha, *Isoperimetric Problems on cyclic polygons*, arXiv:2609.00963v1, §1](https://arxiv.org/pdf/2609.00963) (September 2026), building on [arXiv:2607.07095](https://arxiv.org/pdf/2607.07095). His new [HAL preprint hal-05883261v1](https://hal.science/hal-05883261v1), *On a conjecture about cyclic polygons* (26 November 2026), explicitly describes its lower-side solution and its upper-side solution as subject to a side-length condition; see the [indexed abstract](https://research.draconitic.com/paper/2e1pwq24gy81g). The HAL landing page, document endpoint, and search API were inaccessible from the current web tool, so the precise printed side-length condition has not independently been recovered here. No unconditional right-hand proof appeared in the author/title, generalized Heron, pseudo-area, or direct inequality searches. The 2019 [experimental thread](https://math.stackexchange.com/questions/3059753/generalizing-herons-formula-for-cyclic-n-gons) did not prove it. This proof makes no subsidiary side-length assumption; no novelty guarantee.

## 1. Area derivative in side coordinates

Scale to \(s=1\). Write \(R\) for circumradius and \(\theta_i\in(0,\pi)\) for half the positively traversed central gap of edge \(i\), so \(\sum_i\theta_i=\pi\). Put
\[
 S=\sum_i\sin\theta_i,\qquad T=\sum_i\sin\theta_i\cos\theta_i
\]
so \(a_i=2R\sin\theta_i\), \(s=RS\), \(A=R^2T\). The cosines are signed: if the center lies outside, the one gap with \(\theta_i>\pi/2\) makes its correct negative area contribution. Also the ordering of the \(\theta_i\)'s is the ordering of the sides. In the only subtle case, when a half-angle equals \(\pi-\gamma>\pi/2\), all the other half-angles are strictly smaller than \(\gamma\) (their sum), so their sines are strictly smaller than its sine.

On the open region of positive side lengths satisfying the strict polygon inequalities, the cyclic shape is unique (e.g. [Kouřimská–Skuppin–Springborn, Theorem 1.1](https://link.springer.com/chapter/10.1007/978-3-662-50447-5_5)). The side coordinates are smooth even if an edge is a diameter. Indeed differentiate \(a_i=2R\sin\theta_i\) with \(\sum d\theta_i=0\). If one cosine is zero, the corresponding zero-side-variation condition first gives \(dR=0\), then \(d\theta_i=0\) for the other edges, then for that edge too. Otherwise a vector in the kernel must satisfy \(d\theta_i=-\tan\theta_i\,dR/R\). Here \(\sum_i\tan\theta_i\ne0\): it is positive when every angle is acute; for an obtuse angle \(\pi-\gamma\) it is negative because the remaining positive angles sum to \(\gamma<\pi/2\), and their tangent sum is strictly smaller than \(\tan\gamma\) by the tangent addition formula. The inverse function theorem thus applies.

Differentiating the area gives the especially convenient formula
\[
 dA=\sum_i R\cos\theta_i\,da_i. \tag{1}
\]
Indeed the right side equals \(2RT\,dR+2R^2\sum_i\cos^2\theta_i\,d\theta_i\); subtracting the differential of \(R^2T\) gives \(R^2\sum_i d\theta_i=0\). In the hyperplane \(\sum_i a_i=2\), differentiation of \(\log(A/P)\) gives coefficient \(R\cos\theta_i/A+1/[2(1-a_i)]\) for \(da_i\). At this fixed polygon, for the short sides which have acute gaps this coefficient is the value at \(a=a_i\) of
\[
 f(a)=\frac RA\sqrt{1-a^2/(2R)^2}+\frac{1}{2(1-a)}. \tag{2}
\]
We will show that \(f\) is strictly increasing from 0 through the second-smallest side of every positive \(n\)-gon, \(n\ge5\). Here \(A\) and \(R\) in \(f\) are held at the polygon being differentiated; it is only a comparison of the differential coefficients.

## 2. A short-angle lemma

Let \(t\) be the second-smallest \(\theta_i\). At least four angles are at least \(t\), so \(0<t\le\pi/4\). We claim
\[
 S\ \ge\ 3\sin t+\sin3t=6\sin t-4\sin^3t,\qquad
 Q_t:=T-\tan t(S-2\sin t)^2>0. \tag{3}
\]

For the first inequality, impose lower bound \(t\) on four of the angles and zero on the others. The feasible polytope for the remaining masses is a simplex of total mass \(\pi-4t\). The concave sum of sines has minimum at some vertex, allocating the whole residual to one angle. Putting it on an angle whose lower bound is \(t\) cannot give a larger sum than putting it on a zero-bound angle: \(\sin t+\sin v\ge\sin(t+v)\) for \(t,v\ge0,\ t+v\le\pi\). This gives the first inequality as stated, including ties.

**Quadrilateral starting point for \(Q_t\).** If the four angles are \(t,x,y,z\), with \(t\le x,y,z\), put \(r_i=\tan((t+i)/2)\) for \(i=x,y,z\). For each index \(j\),
\[
 S-2\sin\theta_j=4\prod_{k\ne j}\cos((\theta_j+\theta_k)/2).
\]
This is the identity \(\sin u+\sin v+\sin w-\sin(u+v+w)=4\sin((u+v)/2)\sin((v+w)/2)\sin((w+u)/2)\) for the other angles, using complementary pairs. Taking the product of the four equations and applying the quadrilateral formula \(T^2=\prod_j(S-2\sin\theta_j)\) at radius 1 gives \(T/(S-2\sin t)^2=r_xr_yr_z\), since complementing the three pairs not containing \(t\) swaps cosine to sine. With \(k=\tan t\), the three arguments \((t+i)/2\) add to \(\pi/2+t\), so sine and cosine addition give \(\sum_{i<j}r_i r_j-1=k(\sum_i r_i-\prod_i r_i)\). Expanding yields
\[
 (1+k^2)(r_xr_yr_z-k)=(r_x-k)(r_y-k)(r_z-k)\ge0,
\]
because each argument is at least \(t\) and below \(\pi/2\). Thus \(Q_t\ge0\) for the quadrilateral.

**Splitting any admissible other angle strictly increases \(Q_t\).** Keep \(t\) fixed. Split an angle \(z<\pi\) into two positive angles \(x,y\) with \(x+y=z\). Write \(\delta=\sin x+\sin y-\sin z>0\), and let \(S_0,T_0\) be the old sums. The change of \(T\) is \(2\sin x\sin y\sin z\), which also equals \(\delta[2(1+\cos z)+\delta\cot(z/2)]\). For the latter identity set \(u=\cos((x-y)/2)\), \(v=\cos(z/2)\), use \(\delta=2\sin(z/2)(u-v)\) and \(\sin x\sin y=u^2-v^2\). Therefore
\[
 Q_{t,\mathrm{new}}-Q_{t,\mathrm{old}}
 =\delta\left[
 2(1+\cos z)-2\tan t(S_0-2\sin t)
 +\delta(\cot(z/2)-\tan t)\right]. \tag{4}
\]
Suppose \(z\le\pi-3t\), and write \(\psi=\pi-z\). The last term in brackets is nonnegative. Also \(S_0\le\sin\psi+\psi\), since the other angles sum to \(\psi\). Define
\[
 B(\psi)=1-\cos\psi-\tan t(\sin\psi+\psi-2\sin t).
\]
For \(\psi\ge2t\) and \(\psi\le\pi\), \(B'(\psi)=\sin\psi-\tan t(1+\cos\psi)\ge0\). Moreover a direct trig simplification gives
\[
 B(3t)=\tan t\,G(t),\qquad G(t)=4\sin t-\tan(t/2)-3t>0.
\]
The last inequality follows because \(G\) is concave on \([0,\pi/4]\), \(G(0)=0\), and \(G(\pi/4)=1+\sqrt2-3\pi/4>0\). The first two terms of the bracket in (4) are at least \(2B(\psi)\), so the whole change is strictly positive.

Among angles other than the distinguished second-smallest \(t\), choose three angles at least \(t\), one for each of three groups, then distribute all other angles arbitrarily among those groups. Replace each group by its sum to obtain the quadrilateral just considered. Refine the groups back to the original angles by binary splits. At every split, the other two whole groups and the distinguished angle \(t\) have total at least \(3t\); thus the split angle is at most \(\pi-3t\), so (4) strictly increases \(Q_t\). At least one split occurs for \(n\ge5\). This proves both parts of (3).

## 3. A perimeter-preserving operation decreases the number of sides and increases \(A/P\)

In (2) put \(M=2R\). Then \(f'(a)>0\) is equivalent to
\[
 h(a):=\frac{a(1-a)^2}{\sqrt{1-(a/M)^2}}<2AR.
\]
The sign of \(h'(a)\) on the positive short-side range is the sign of \(M^2(1-3a)+2a^3\). With \(s=1\) and \(a=M d\), this is nonnegative exactly when \(S\ge6d-4d^3\), since \(M=2/S\). For \(0\le a\le a_2=2R\sin t\), we have \(0\le d\le\sin t\le1/\sqrt2\), where \(6d-4d^3\) is nondecreasing. The first part of (3) therefore gives \(h(a)\le h(a_2)\). The second part of (3) is precisely \(h(a_2)<2AR\), because \(A=T/S^2\), \(a_2=2\sin t/S\). This proves the claimed strict increase of \(f\) up to the second-smallest side.

Order the initial lengths \(a_1\le\cdots\le a_n\), and transfer all the length of side 1 to the other currently shortest sides, sharing evenly between ties. Concretely for \(u\in[0,a_1]\) set \(a_1(u)=a_1-u\), \(a_i(u)=\max(a_i,\ell(u))\) for \(i\ge2\), where \(\sum_{i\ge2}(\max(a_i,\ell)-a_i)=u\) and \(\ell(0)=a_2\). This path is piecewise linear; at finite break points another side joins the group sharing the gain. Total length remains 2. All increasing sides are at a common minimum among the \(n-1\) receiving sizes and hence are at most their average \(2/(n-1)\le1/2\). Non-increasing sides are below 1 initially. Thus every intermediate length vector has strict polygon inequalities; at final time the donor alone is zero, while the remaining lengths are strictly positive with maximum below 1.

For \(0<u<a_1\) away from the break points, the donor is strictly shorter than each receiving side, each receiving side is a second-smallest side of the current polygon, and precisely a unit of length is transferred per unit \(u\). By (1)–(3), the derivative of \(\log(A/P)\) along this path is \(f(\ell(u))-f(a_1-u)>0\). The possible equality at the starting instant, if tied initially, does not affect strict increase. Thus the original ratio is strictly smaller than the ratio of the final cyclic \((n-1)\)-gon. At the endpoint the ratio genuinely converges to the latter: \(P\) continuously drops its factor \(1-a_1(u)\to1\), and the area formula continuously extends by inserting \(\theta_1=0\) at the unique cyclic \((n-1)\)-gon. More explicitly, the same Jacobian test in §1 is nonsingular at that zero angle (its cosine is 1 and tangent is 0); the local inverse for small positive first length gives the same unique positive-angle cyclic polygon and hence the limit of \(A\). No possible two-side collapse is being passed over.

The final cyclic quadrilateral has \(A/P=1\). Iterating the strict transfer proves \(A/P<1\) for every \(n\ge5\), with no restrictions on the circumcenter or relative sizes beyond the original polygon inequalities. For sharpness, choose a nondegenerate cyclic quadrilateral and replace one of its vertices by an \(n-3\) point cluster on its circle converging to that vertex; \(A,P\) converge to the positive, equal quadrilateral values. No numerical certificate is required.

## 4. Historical scope and immediate broader corollary

[Chouikha's 1999 journal article / 2001 arXiv copy](https://arxiv.org/pdf/math/0103210), Conjecture 1(b) and its following remark, explicitly pose the non-strict upper bound for arbitrary (n)-gons, while identifying triangles and cyclic quadrilaterals as equality cases. Its Section 5 already records Lévy's observation that the ratio extends continuously when a side is zero; the new argument above is the strict monotone transfer to such a nondegenerate boundary, not the boundary identity by itself. Its examples and conditional Theorem 1 are not an unconditional upper proof. The July 2026 paper's Section 2.4, (C1) and Proposition 2.1, gives an upper estimate under a bound (a_i<kL_n/n), and its Section 3 explicitly identifies generalization of this restriction as future work. This is evidence of the earlier conditional scope, not a claim that exactly (C1) is the condition in the inaccessible November HAL PDF.

As a corollary of the same proof, the strict upper inequality also holds for any nondegenerate simple (n)-gon with (nge5): a cyclic polygon with the same side lengths maximizes area (the classical fixed-side-length theorem, stated and used for simple polygons in [A. Siegel, Theorem A](https://cs.nyu.edu/~siegel/Weights4.pdf)), and (P) depends only on those lengths. This is not a second independent result; it gives the older Conjecture 1(b) version as well. Neither the associated lower inequality nor Zhang's pseudo-perimeter conjecture was part of this task.
