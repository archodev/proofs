# Rational-sided equal-perimeter tiling of the plane

**Source:** [Original problem](https://mathoverflow.net/questions/460569/to-tile-the-plane-with-mutually-non-congruent-rational-triangles-of-equal-area?noredirect=1).

2026-11-28. **Complete constructive positive answer to the rational-side strengthening** posed as the further question in [Nandakumar, MO460569 (2023)](https://mathoverflow.net/questions/460569/to-tile-the-plane-with-mutually-non-congruent-rational-triangles-of-equal-area?noredirect=1), and cited in [MO512164](https://mathoverflow.net/questions/512164/tiling-the-plane-with-mutually-non-congruent-triangles-all-of-the-same-perimeter). In fact all tile vertices can have rational coordinates, all side lengths can be rational, and areas can be uniformly bounded below. No edge-to-edge requirement. Normalize perimeter to 2, or scale by \(1/2\) for unit perimeter.

**Exact previous work.** The unrestricted real equal-perimeter statement of MO512164 is already [Kupavskii–Pach–Tardos, arXiv:1712.03118v2, Theorem 2](https://arxiv.org/html/1712.03118v2), *Tilings of the plane with unit area triangles of bounded diameter*, Acta Math. Hungar. 155(1) (2018), 175–183. Their abstract gives the positive area lower bound; Theorem 2 line accidentally says “above”, which is automatic for fixed perimeter. Their detailed proof is for the dual fixed-area result and gives an analogous generic real cone scheme for the perimeter result. The finite-lookahead rational construction below is an adaptation, not a claim on the already solved real case. Their distinct [arXiv:1711.04504](https://arxiv.org/abs/1711.04504) rules out simultaneous equal *area and perimeter*, not the problem here. Frettlöh 2016 and Frettlöh–Richter 2020/21 contain related bounded-perimeter/unit-area and other constructions; the [MO445606](https://mathoverflow.net/questions/445606/tiling-the-plane-with-pairwise-non-congruent-rational-triangles) rational triangle tiling does not fix perimeter. No exact rational-side prior found in targeted primary/literature/forum searches; this is a screened, not absolute, priority claim.

## 1. A rational cutting operation and its quantitative geometry

A cone below means a closed truncated wedge with a straight base \(pq\) and two diverging rays, left ray \(u\) from \(p\), right ray \(v\) from \(q\), with angular aperture \(\delta>0\). Here \(u,v\) are unit vectors. Set \(L=|q-p|\). For any choice of side, assume by reflection that it is the left one; put \(w=q-p\) and \(F=w\cdot u\). When \(0<L<1\), there is a unique positive leg \(t\) on that ray giving triangle \(p,q,p+tu\) perimeter 2, namely
\[
 t=\frac{2(1-L)}{2-L-F},\qquad
 L_{\rm new}=|q-p-tu|=2-L-t. \tag{1}
\]
Indeed the perimeter \(L+t+|w-tu|\) increases strictly from \(2L\) to infinity because the base and ray are not collinear. Squaring its equation yields (1). All three side lengths are strictly below 1 by the strict triangle inequality. This cut removes the triangle and replaces the cone by the cone with one advanced endpoint. In particular, if \(p,q,u,v\) have rational coordinates and \(L\) is rational, then the new endpoint, all three side lengths, and the new cone base length are rational. Splitting a cone by a ray of rational unit direction from a rational division point \(p+\lambda(q-p)\), \(\lambda\in\mathbb Q\), preserves these properties. Such choices are dense: rational unit vectors are parametrized by \(((1-s^2)/(1+s^2),2s/(1+s^2))\) for \(s\in\mathbb Q\).

In local orthonormal coordinates \(y\) along the cone bisector and increasing \(x\) from left ray to right, write \(w=(D,h)\). The ray directions are \(u=(-\sin(\delta/2),\cos(\delta/2))\) and \(v=(\sin(\delta/2),\cos(\delta/2))\). We maintain \(\delta<0.12\) and \(D>0.065\), and operate as follows:
* If \(D<0.2\), cut one triangle from the endpoint with smaller \(y\) (either in case of tie). This increases \(D\) by \(t\sin(\delta/2)\).
* If \(D\ge0.2\), split the cone into two along a ray starting at a point with \(.49<\lambda<.51\) on its base, and with direction within \(\delta/6\) of its bisector. This gives two child apertures between \(\delta/3\) and \(2\delta/3\). The position and direction vary freely in this open two-parameter window, with rational choices as above.

Starting from the origin, choose 60 cyclic rational unit rays near equally spaced directions, with all adjacent angles \(0.1<\delta<0.11\). In each angular sector take one perimeter-2 initial triangle with apex the origin and radial endpoints near the symmetric lengths \(r=(1+\sin(\delta/2))^{-1}\). We require both lengths in \((.94,.96)\); this holds in an open interval around the symmetric solution. Choose the first length rational and obtain the second rational by (1) at the apex angle. The remaining sector is a cone, with \(D=(r_1+r_2)\sin(\delta/2)\) between .09 and .11 and base length \(<.51\). Below, the rational choices in these open intervals are additionally made to avoid finitely many exceptional equalities; this does not change any of the geometric estimates.

Throughout, wide cones have \(0.2\le D<0.26\), since a narrow cut increments \(D\) by at most \(\sin(.06)<.06\), and newborn cones are narrow. In a wide split, each child bisector differs from the parent direction by \(<\delta/3<.04\). Its base is a dilate of the parent base by a factor in \((.49,.51)\), so its transversal width lies between
\[
 .49(.2\cos(.04)-\sin(.04))>.078,\qquad
 .51(.26+\sin(.04))<.16.
\]
Here the parent chord length is \(<1\), and these bounds follow by taking its projection onto the slightly rotated transversal. Thus every newborn cone has \(D>.065\) and \(D<.2\), and child base lengths are \(<.51\).

A narrow cut is taken from the lower endpoint, so in (1)
\[
 F=|h|\cos(\delta/2)-D\sin(\delta/2),\qquad
 |\det(w,u_{\mathrm{cut}})|=D\cos(\delta/2)+|h|\sin(\delta/2)>.064.
\]
If \(L>.8\), then \(|h|=\sqrt{L^2-D^2}>\sqrt{.8^2-.2^2}>.77\), so \(F>.5\). Hence \(L_{\rm new}^2-L^2=t(t-2F)<0\), using \(t<1\). If \(L\le.8\), (1) gives \(t\ge1-L\ge.2\) since \(F\ge-L\). The area \(A=t|\det(w,u_{\mathrm{cut}})|/2>.0064\). Heron's identity with semiperimeter 1 then gives
\[
 1-L_{\rm new}=\frac{A^2}{(1-L)(1-t)}\ge A^2>10^{-5}.
\]
Consequently every cone has \(L\le1-\varepsilon\) for \(\varepsilon=10^{-5}\), all basic cuts have \(t\ge\varepsilon\), and their areas are \(>.032\varepsilon\). Initial areas also have a positive common lower bound, since there are only 60. Moreover both ray determinants in every cone, including wide ones, satisfy
\[
 D\cos(\delta/2)-|h|\sin(\delta/2)\ge .065\cos(.06)-\sin(.06)>.004.
\]
These are the determinants required for a genuine convex truncated cone. Each cone therefore contains the triangle with vertices \(p,q,p+u\) of area \(>.002\).

A cone with aperture \(\delta\) can have only finitely many successive basic cuts before it becomes wide, since \(D\) increases by at least \(\varepsilon\sin(\delta/2)\) each such cut. For the two children of a wide split there is a **uniform finite budget** across the allowed open parameters, obtained using \(\delta_{\rm child}>\delta_{\rm parent}/3\), starting \(D>.065\). For example any integer
\[
 N>1+\frac{.2-.065}{\varepsilon\sin(\delta_{\rm parent}/6)}
\]
works for both children. For initial cones use the same estimate with aperture lower bound .1. This uniform finite horizon, rather than a countable simultaneous avoidance on rational parameters, is essential.

## 2. Nonidentity of finite potential conflicts

For a cone and a nonempty finite word in L/R, its potential final triangle is the last triangle obtained by the prescribed series of side cuts, ignoring the width threshold and greedy choice. Every finite word is geometrically defined: arbitrary side cuts preserve convexity, leave fixed rays, and have \(L_{\rm new}\in(0,1)\). Lengths and the base-angle cosines of every finite state are real-analytic in the cone's initial parameters, by (1) or Euclidean analytic operations with positive denominators and nonzero base lengths. The word label is *not* a choice the actual procedure must follow; it is a finite lookahead aid.

To distinguish congruence, for any two ordered side triples \(s,s'\), the real analytic expression
\[
 \prod_{\pi\in S_3}\sum_{j=1}^3(s_j-s'_{\pi(j)})^2
\]
vanishes exactly at congruence. For a right-angle exclusion use the dot product of the relevant base vector and ray. On a connected open parameter domain it is enough to show each such analytic function is not identically zero. Finitely many nonzero analytic functions have a joint nonzero point in every nonempty open subwindow by the identity theorem; their joint nonzero set is open, so dense rational-coordinate parametrizations meet it.

### 2A. Same-cone conflicts after a wide split

Each new cone inherits one of its angles with the new base from the parent, because the new base lies on the old one. Require parent base angles nonright (this invariant is established below). Reflect as needed so the inherited angle is the left one, \(\theta\in(0,\pi)\setminus\{\pi/2\}\). The child parameters \(L,\delta\) vary independently, and the analytic domain can be extended to \((0,1)\times(0,\theta)\), because the other base angle is \(\pi-\theta+\delta<\pi\). This domain is connected, and admits the parallel limit \(\delta=0\), for any fixed \(L<1\).

We show no two triangles at distinct times of a *single* prescribed finite cut sequence can be identically congruent on this domain. Take \(\delta=0\), then \(L\uparrow1\). For any fixed finite sequence, all cut legs tend to zero and each current/next chord tends to length 1 with unchanged direction. This follows inductively from (1), whose denominators tend to \(1-\cos\theta\) or \(1+\cos\theta\), both positive. Hence for \(L\) sufficiently close to 1 and \(\delta\ge0\) sufficiently small, the cut leg is the unique shortest side of each triangle; if two such triangles are congruent, their cut legs and altitudes to those legs must agree.

Let \(\ell_i,r_i\) be the accumulated left/right advance lengths before cut \(i\), and let \((D,h)\) be the original base vector in bisector coordinates (so these quantities vary analytically with \(\delta\)). The altitude to the cut leg at a left/right cut is respectively
\[
 H^L_i=D\cos(\delta/2)+h\sin(\delta/2)+r_i\sin\delta,\qquad
 H^R_i=D\cos(\delta/2)-h\sin(\delta/2)+\ell_i\sin\delta.
\]
These follow by taking determinants against the fixed ray: advance of the same endpoint has no effect; an advance of the opposite endpoint increases the altitude by its length times \(\sin\delta\). If the two cuts use opposite sides, the derivatives of their altitude difference at \(\delta=0\) equal \(h+r_i-\ell_j\), or its negative with swapped roles. As \(L\uparrow1\), \(h\to\cos\theta\ne0\), while both advance amounts tend to 0, so the derivative difference is nonzero for some \(L<1\). This contradicts identically equal altitudes. If both are on the same side but any opposite-side cut intervenes, their altitudes differ for all \(\delta>0\) sufficiently near the limit, again ruling out identity.

Finally suppose both are on the same side and only cuts on that side occur in between. View the cut-leg length \(t(s)\) as a function of advance \(s\) on that side while holding the opposite endpoint fixed. Near a limiting configuration with \(L=1\) and \(F=F_0\), \(F_0=\pm\cos\theta\ne0\), (1), \(dL/ds=-F/L\), and \(dF/ds=-1\) give
\[
 \frac{dt}{ds}\longrightarrow \frac{2F_0}{1-F_0}\ne0.
\]
Thus for \(\delta=0\) and \(L<1\) near 1, the leg length strictly changes between those cuts, and by continuity also for some \(\delta>0\). This treats all same-sequence pairs. In the same limiting configuration both base angles of every finite state tend to \(\theta,\pi-\theta\), neither right, proving all the needed no-right-angle functions are nonzero identities.

### 2B. Cross-cone conflicts at birth

The two split parameters can analytically vary on the entire connected window of split points in the relative interior of the parent base and ray direction strictly between the two parent directions. For a child, its \(L,\delta\) span an open two-parameter region, so the fixed-inherited-angle analysis applied above remains valid on the smaller allowed operational window by analyticity.

To exclude conflict between any fixed potential triangle of a particular new child and any already existing triangle or potential triangle of another (unchanged) cone, move the split point toward the endpoint of the particular child and the new direction toward its inherited ray. That child shrinks to a near-zero-width cone and its aperture tends to zero. Every prescribed finite potential triangle of the shrinking child tends to zero area, since all added legs are bounded by 1 and both constituent rays converge in direction to the same line; their starting points coalesce. The other, fixed comparison triangle is nondegenerate. For comparison between the two new children use the same limit: the non-shrinking child converges to the original parent, so each finite hypothetical triangle in it tends to a nondegenerate parent potential triangle. Thus such comparison functions cannot be identically zero. These degenerating choices are only used to prove nonidentity, not as actual algorithmic splits.

### 2C. Initial sectors and initial tiles

In one initial sector fix its aperture \(0.1<\delta<0.11\). Parameterize by the first radial length \(a\in(0,1)\), with the second \(b\) given by the perimeter formula, analytic in \(a\) and rational for rational \(a\). In the limit \(a\uparrow1\) one has \(b\to0\). Subsequent finite cut legs again tend to zero, by (1): the left angle tends to \(\pi\) and the right to \(\delta\), so the limiting values of \(F\) are \(-1,\cos\delta\), with positive denominator limits. This also proves no future base angle is identically right. The finite leg is again the unique shortest side near this limit.

The altitude to a left leg tends to 0 (the opposite radial endpoint tends to the apex), and that to a right leg tends to \(\sin\delta>0\). Hence opposite-side triangles cannot be identically congruent. Same-side cuts with intervening advances on the opposite ray differ in altitude strictly. With no opposite advances they differ in leg near the limit by the very same derivative argument \(2F_0/(1-F_0)\ne0\). The initial tile may be treated as an initial right cut from the apex to the first right radial endpoint of length \(b\) while holding the left endpoint fixed; \(b\) is the unique shortest side near the limit, and its right-leg altitude tends to \(\sin\delta\). The same comparison of altitude or leg therefore also applies to the initial tile against any own-sector future triangle. Across sectors their parameters are independent, and making one sector \(a\uparrow1\) makes all its finite triangles (including its initial tile) tend to area zero while fixing the other nondegenerate. Thus all the finite initial analytic exclusions are sound.

## 3. Finite rational induction and coverage

At each stage maintain finitely many rational triangles and cones with rational vertices, rational base lengths, rational unit rays, and nonright base angles. Each cone has an integer budget on its remaining basic cuts before it is wide, as above. In its potential list include all nonempty words of length at most the budget, and all their corresponding future base states for the angle tests. Maintain that all produced triangles are mutually incongruent and distinct from all cones' potential triangles; all triangles from potential lists of distinct cones are incongruent; in a single cone list compare only two words of which one is a proper prefix of the other (the only case that can occur in the same run of base cuts). All checked base angles are nonright. Initially these requirements are finitely many exclusions covered by 2C, and simultaneous rational choices exist in the open geometric intervals.

Process one currently nearest cone to the origin at each stage. A basic cut follows a one-letter prefix; remove the cone, keep the triangle, and assign its remainder the old budget minus one. All retained potential lists are sublists of the old prefix tree, and any new check against the just-produced tile was already an allowed prefix comparison. A wide split removes the old cone and assigns the two new inherited-angle cones uniform finite budgets. The still relevant excluded identities now consist of exactly the finite comparisons covered by 2A–2B, and old unchanged pairs. Choose a rational split point and rational unit direction in the open allowed window avoiding those identities. There are arbitrarily many available by analyticity and density; only finitely many simultaneous constraints were used. This proves all produced triangles have pairwise distinct shapes.

For coverage, suppose some point of norm \(R\) stays in a residual cone forever (any point not in the produced closed triangles would do). Then every processed nearest cone has distance at most \(R\) from the origin. Each such cone remains in one fixed initial angular sector of aperture \(<.12\). Each of its points is a point of its base segment plus a nonnegative combination of the ray vectors: in coordinates on the two rays from their common apex, this follows immediately from the base condition \(\lambda/a+\mu/b\ge1\) for positive intercepts \(a,b\). Both rays project positively along that initial sector's bisector. Therefore when the cone intersects the disk of radius \(R\), at least one base endpoint has bisector projection at most \(R\); the other has projection at most \(R+1\) since their distance is \(<1\). Both are in that sector, so their norms are at most \((R+1)/\cos(.06)\). All newly created cone bases either subdivide this base or advance an endpoint by a length \(<1\), and all newly produced triangles have vertices within that bound plus 1. Thus all bases, and all triangles, are within one larger disk independent of the step (enlarge to include the finite initial ones).

Every cone then contains its area-\(>.002\) triangle \(p,q,p+u\) in a still larger fixed disk. Every finished tile has a uniform positive area in that disk too. At every finite stage all these interiors are disjoint. But each step replaces one cone by two pieces (either two cones or one cone and one triangle), so the piece count tends to infinity, contradicting the fixed disk area. This proves full coverage. The final tiles are locally finite as well: each has diameter \(<1\) and uniform positive area, so only finitely many can meet any fixed bounded region. All side lengths and all vertex coordinates are rational by the constructive induction, proving the stronger MO460569 clause.

Bibliographic cross-check: the 2018 KPT journal DOI is [10.1007/s10474-018-0808-9](https://doi.org/10.1007/s10474-018-0808-9), listed on Kupavskii’s publications page. The full MO460569 permalink (without a query string) shows the rational equal-perimeter clause as its explicit final question and currently no answer body. The present construction even makes the areas rational, since all vertex coordinates are rational; it does not make their areas equal.
