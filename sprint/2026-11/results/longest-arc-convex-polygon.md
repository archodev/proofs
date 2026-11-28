# Longest circular arcs in convex polygons and the ellipse-arc alternative

**Results for [MathOverflow 460021](https://mathoverflow.net/questions/460021/to-find-the-longest-circular-arc-that-can-lie-inside-a-given-convex-polygon), Nandakumar (Dec. 2023).** The suggested vertex-endpoint property is false: the rational triangle \((0,0),(1,0),(1/2,1/20)\) has a **unique** longest proper circular arc, whose two endpoints both lie strictly in the base interior. For arbitrary convex polygons with algebraic coordinates, longest circular arcs exist, with an a priori computable radius bound and a finite exact description from algebraic branches and isolated one-variable monotone inverse-cosine equations. This gives terminating exact comparison with algebraic length thresholds and certified approximation/witnesses at any accuracy, but no claim of an \(O(n)\) algorithm or a general equality test between transcendental stationary values. The separately posed ellipse variant has a definitive negative answer: **every proper elliptical arc is strictly shorter than the perimeter of a full ellipse contained in its own convex hull**, even after any invertible affine change.

The primary thread had no answer as checked Nov. 28, 2026. Exact-title/ID/keywords and LeftToSolve-priority searches found no solution to these exact statements. The question itself cites [arXiv:2005.10245](https://arxiv.org/abs/2005.10245), treating the reverse minimum enclosing circular segment, not this maximum contained arc. Other found work concerns arc approximation of prescribed polygonal curves or areas/packing of elliptical segments, not these extremal assertions. No source-facing action was taken.

## 1. A unique circular optimum without either endpoint at a polygon vertex

Let \(T=\operatorname{conv}\{(0,0),(1,0),(1/2,h)\}\), \(h=1/20\), and \(\beta=\arctan(2h)<\pi/12\). Measure orientation angles with respect to the **upward** unit direction. The two side outward normal directions are \(\pm\beta\), with common side length \(w=1/(2\cos\beta)\), and the base outward normal is at \(\pi\), with length \(1\).

An arc of radius \(r\) is described, up to translation, by a middle direction \(\theta\) from its center and a nonnegative half-span \(\phi\le\pi\); length \(2r\phi\). For a unit normal at direction \(\eta\), the support of the unit arc about its center is
\[
g_\eta(\theta,\phi)=Q_\phi(\operatorname{dist}_{\mathbb S^1}(\eta,\theta)),\qquad
Q_\phi(s)=
\begin{cases}1,&s\le\phi,\\ \cos(s-\phi),&s\ge\phi.\end{cases}
\]
This is exactly the largest cosine over the arc; \(s\in[0,\pi]\). For fixed \(\theta,\phi>0\), the largest translatable radius is \(h/S(\theta,\phi)\), where
\[
S=g_\pi+w(g_{\beta}+g_{-\beta}).
\]
Indeed if \(T=\{x:n_i\cdot x\le b_i\}\), the feasibility conditions are \(n_i\cdot c+r g_i\le b_i\). Summing with the corresponding positive side lengths, the normals cancel and \(\sum_i w_i b_i=2\operatorname{area}(T)=h\). The denominator is positive, as the unit arc convex hull has interior and then the weighted support sum has a positive contribution even after centering at an interior point of that hull. At equality all three inequalities are equalities and the two independent normal equations determine a center; the positive linear relation of all three normals and the radius equation ensure the third equation. This achieves the bound.

There is no optimum with \(\phi\ge\pi/3\). Such an arc contains a three-point triangle of circumradius \(r\) at angles \(0,\pm\pi/3\) from its middle direction, whose equal sides are \(r\), base \(\sqrt3 r\), and inradius \(\sqrt3 r/(2(\sqrt3+2))>r/6\). Containment in the strip of height \(h\) implies \(r<3h\), so its total possible length is \(<6\pi h=3\pi/10<1\). In contrast the upward arc of half-span \(\beta\) below has length \(\beta/\sin\beta>1\).

We now prove that for \(0<\phi\le\pi/3\) the unique minimizing middle direction is \(\theta=0\). By reflection it suffices to consider \(0\le\theta\le\pi\). Key inequalities used repeatedly are \(\beta+\phi<\pi/2\), \(2\phi+3\beta<\pi\), and \(w<1\). The base support is \(-\cos(\theta+\phi)\) until \(\theta=\pi-\phi\) and then 1. The circular distances to the side normals are \(|\theta-\beta|\) and \(\theta+\beta\), the latter switching formula to \(2\pi-\theta-\beta\) at \(\theta=\pi-\beta\). Substitution gives the following behavior.

* On \(0\le\theta\le\beta+\phi\), \(S\) is strictly increasing. If \(0<\phi<\beta\) and \(0\le\theta\le\beta-\phi\), both side normals are outside and \(S=\sin\phi(\tan\beta\cos\theta+\sin\theta)\), increasing because \(\theta\le\beta<\pi/4\). If \(\phi\ge\beta\) and \(0\le\theta\le\phi-\beta\), both are inside and \(S=2w-\cos(\theta+\phi)\), increasing. In the remainder only \(+\beta\) is inside. Write \(A=\theta+\beta-\phi\), \(B=\theta+\phi\). Then \(S=w+w\cos A-\cos B\) and \(S'=\sin B-w\sin A>0\). For \(\phi\ge\beta/2\), \(B\ge A\ge0\) and \(A+B\le2\phi+3\beta<\pi\), hence \(\sin B\ge\sin A\); for \(\phi<\beta/2\), \(B\in[\beta,2\beta)\) and \(A\le2\beta\), so \(\sin B\ge\sin\beta=w\sin2\beta\ge w\sin A\), strictly in the needed comparison for \(\phi>0\). If \(\phi=\beta\), omit the interval of zero length. If a formula shares a transition endpoint with another, both give the same value.
* On \([\beta+\phi,\min(\pi-\beta,\pi-\phi)]\), neither side nor base normal is active. The expression is \(S=2\sin\theta\sin\phi\), concave, so its minimum is at an end.
* If \(\pi-\beta<\pi-\phi\), on the next interval \([\pi-\beta,\pi-\phi]\) one side distance has wrapped and the base is not yet active, giving \(S=\sin\phi(\sin\theta-\tan\beta\cos\theta)\), strictly decreasing by \(\theta\ge\pi-\beta\) and \(\beta<\pi/4\).
* From \(\theta=\pi-\phi\) through \(\pi\), the base is active and neither side is active. Before any wrap at \(\pi-\beta\), \(S=1+\cos(\theta-\phi)\), decreasing. After the wrap, \(S=1+2w\cos\theta\cos(\beta+\phi)\), decreasing since \(\cos(\beta+\phi)>0\).

Thus the minimum must be at \(\theta=0\) or \(\pi\). At \(\pi\) the value is \(1-\cos\phi+\tan\beta\sin\phi\), and at 0 it is
\[
S(0,\phi)=
\begin{cases}
\tan\beta\,\sin\phi,&\phi\le\beta,\\
\sec\beta-\cos\phi,&\phi\ge\beta .
\end{cases}
\]
For \(\phi\le\beta\) the latter is strictly smaller by \(1-\cos\phi\). For \(\phi\ge\beta\) the difference down minus up is \(1-\sec\beta+\tan\beta\sin\phi\ge1-\cos\beta>0\), using \(\phi\le\pi/3<\pi/2\). The strict monotonic regions and concave middle ensure no other minimizing angle.

At this upward orientation the optimized length is \(\phi/\sin\phi\) for \(\phi\le\beta\), increasing there, and
\[
L(\phi)=\frac{\tan\beta\,\phi}{\sec\beta-\cos\phi}
\quad(\beta\le\phi\le\pi/3).
\]
The derivative has the sign of \(D(\phi)=\sec\beta-\cos\phi-\phi\sin\phi\), which is strictly decreasing on this interval since \(D'=-\phi\cos\phi<0\), and \(D(\beta)=\sin\beta(\tan\beta-\beta)>0\). Since \(L(\pi/3)<1<L(\beta)\), there is exactly one interior maximum \(\phi_*>\beta\), the unique zero of \(D\). This excludes the remaining large-span arcs, including the best full circle. The radius is \(r_*=h/(\sec\beta-\cos\phi_*)\). Symmetry and the tight base constraint give center \((1/2,-r_*\cos\phi_*)\) on the vertical axis. Its chord is on the base and has length
\[
2r_*\sin\phi_*=\frac{\tan\beta\sin\phi_*}{\sec\beta-\cos\phi_*}<1,
\]
because \(\cos\phi_*+\tan\beta\sin\phi_*=\sec\beta\cos(\phi_*-\beta)<\sec\beta\). Both endpoints thus lie strictly in the base interior. The uniqueness of radius, direction, half-span, and center proves no maximizing arc with a polygon-vertex endpoint exists.

## 2. A general finite candidate method with exact algebraic threshold tests

Take a nondegenerate compact convex polygon \(P\) with algebraic coordinates and diameter \(D>0\). An arc of finite radius longer than \(D\) always exists. Pick diameter endpoints \(A,B\), and put a large-radius minor arc above their segment in one perpendicular half-plane. If the segment lies on a supporting side, choose the inward normal \(u\); otherwise choose either sign. For its chord parameter \(x=(1-t)A+tB\), the arc displacement in direction \(u\) is bounded by
\[
\frac{D^2}{2\sqrt{R^2-D^2/4}}\min(t,1-t),
\]
by the mean-value bound on the derivative of \(\sqrt{R^2-z^2}\) for \(|z|\le D/2\). For any defining side half-plane not containing both endpoints on its boundary, the linear slack along the chord is at least \(\min(t,1-t)\) times the sum of the two endpoint slacks, which is strictly positive. Sides containing both endpoints are respected by the inward choice. Choose an algebraic \(R\ge D\) with the displayed coefficient at most every positive slack sum, using unit side normals. Then a feasible minor arc of length \(2R\arcsin(D/(2R))>D\) is explicit.

No maximizer has radius exceeding \(3R\). A radius \(r>D/2\) cannot fit a semicircle (contains antipodal points too far apart), so endpoint chord length gives length \(\le2r\arcsin(D/(2r))\). For \(0\le x\le1/2\), \(x+x^3/6\le\arcsin x\le x+x^3\), e.g. integrate the elementary corresponding derivative bounds. Thus the explicit test arc has length at least \(D+D^3/(24R^2)\), and all \(r\ge3R\) have length at most \(D+D^3/(36R^2)\). A point of any feasible arc bounds its center within \(3R\) of \(P\). Allow radius zero and angle zero as compact auxiliary degeneracies. Continuity of the geometric feasibility and length over this compact domain gives attainment by a positive radius and angle.

For half-span \(\phi\in[0,\pi]\), let \(x=\cos\phi\), \(y=\sin\phi\ge0\), and let \(u\in\mathbb S^1\) be its middle unit direction. Let \(Ju\) be its \(90^\circ\) rotation. For unit normal \(n_i\), the exact inclusion test is
\[
 n_i\cdot c+r\le b_i\quad\text{if }n_i\cdot u\ge x;
\]
if \(n_i\cdot u<x\), the two required inequalities are
\[
 n_i\cdot c+r\,n_i\cdot(xu\pm yJu)\le b_i.
\]
Indeed the normal direction itself maximizes the support if in the arc, otherwise an endpoint does. Impose \(x^2+y^2=1,y\ge0, |u|=1, 0\le r\le3R\) and the compact center bound. These are fixed-variable semialgebraic conditions. Let \(\rho(x)\) be the maximum feasible \(r\) for that \(x\). Real-algebraic quantifier elimination or cylindrical algebraic decomposition recovers the graph of \(\rho\), makes algebraic witnesses recoverable at algebraic \(x\), and gives a finite decomposition into algebraic endpoint values and real-analytic algebraic branches on intervals with algebraic endpoints. Every \(x\) has positive feasible radius (e.g. a small contained circle). Feasibility is closed at the conditional support transition because both formulas agree when \(n_i\cdot u=x\). The function is also continuous: upper semicontinuity follows by compactness; for lower semicontinuity shrink any fitting arc about an interior point of \(P\) to obtain arbitrarily close radius and strict uniform slack in the containing half-planes, then vary the angle.

The objective is \(2\rho(x)\arccos x\). Apart from branch endpoints, an interior extremum must have \(\rho'(x)>0\) and satisfy
\[
 \arccos x=H(x):=\frac{\rho(x)}{\sqrt{1-x^2}\,\rho'(x)}.
\]
Separate real-algebraic subintervals of \(\rho'(x)>0\). The derivative of \(G(x)=\arccos x-H(x)\) is algebraic, namely \(-1/\sqrt{1-x^2}-H'(x)\). Split further at its algebraic zeros and constant-sign intervals. On each nonconstant interval \(G\) is strictly monotone; limit signs at algebraic endpoints decide whether there is exactly one interior zero. A finite limit of \(H\) at an algebraic endpoint is algebraic. For algebraic \(x\in[-1,1)\), the angle \(\arccos x\) is transcendental by Hermite–Lindemann: \(e^{i\arccos x}=x+i\sqrt{1-x^2}\) is algebraic while the angle is nonzero. Hence sign comparisons at such endpoints terminate by refining certified numerical intervals, or use infinite limits directly. At \(x=1\), \(\arccos x=0\) exactly. On constant intervals \(G\) cannot be identically zero by sampling an algebraic interior point, again by Hermite–Lindemann. Interior zeros can be isolated by bisection (at every algebraic interior point equality is excluded). This produces a finite complete candidate list, with angle parameters given either algebraically or by isolated, monotone one-variable equations, all other continuous parameters specified by the known semialgebraic fiber. The exact optimum value is the maximum of this explicit finite list, and the maximizing arcs come from the fibers of its longest-listed candidates.

There is also a terminating **exact decision** procedure for arbitrary positive algebraic length threshold \(\ell\): substitute the algebraic function \(H_\ell(x)=\ell/(2\rho(x))\) for \(H(x)\), and decide whether \(\arccos x-H_\ell(x)\ge0\) anywhere. Its critical points on branches are algebraically isolable by the same derivative split, with sign tests at all endpoints and constant pieces as above. This implies certified arithmetic approximations to the global optimum and actual feasible arcs at any additive tolerance: if a rational \(\ell\) is strictly below the optimum, continuity yields an algebraic sample \(x\) with strict length \(>\ell\), findable by enumerating rationals and evaluating the algebraic radius and the angle with certified signs; extract a semialgebraic witness at that sample. The finite exact representation does not assert a terminating comparison of equality for two *transcendental* stationary candidate lengths in a standard bit model. In particular no linear-time algorithm is claimed.

## 3. Every proper elliptical arc is beaten by a full ellipse in its convex hull

This is an affine-stable pointwise projected-variation inequality, not a comparison of elliptic integrals. By an invertible affine map take the original arc to the unit-circle arc in \(\{x\le d\}\) for \(-1<d<1\); its convex hull is the disk cap \(K=\{x^2+y^2\le1,\ x\le d\}\). Let \(a=(1+d)/2\in(0,1)\), and inscribe the filled ellipse whose boundary is
\[
 X(t)=-(1-a)+a\cos t,\qquad Y(t)=\sqrt a\sin t.
\]
Its maximal x-coordinate is \(d\), and a direct calculation gives \(X(t)^2+Y(t)^2=1-a(1-a)(1+\cos t)^2\le1\), so the whole convex ellipse is in \(K\).

Consider a unit projection direction \((t,s)\) with \(t,s\ge0\), since reversal does not change total variation and the cap is reflected across its horizontal axis. Set \(V\) equal to total variation along the original circle arc of this projection. The ellipse has projected half-width \(Q=\sqrt{a^2+(1-d^2)s^2/4}\), hence its boundary variation is \(4Q\). Put \(\psi\in[0,\pi/2]\), \(t=\cos\psi,s=\sin\psi\).

* For \(d\ge0\), write \(\alpha=\arccos d\) for the half-angle of the removed minor arc. If \(\psi\le\alpha\), the erased arc contains the positive projection maximum, and its variation is \(2-2dt\), so \(V/4=(1+dt)/2\). If \(\psi\ge\alpha\), the erased projection is monotone, so \(V/4=1-\sqrt{1-d^2}s/2\) and \(s\ge\sqrt{1-d^2}\).
* For \(d<0\), write \(\gamma=\arccos(-d)\) for the half-angle of the retained minor arc. If \(\psi\le\gamma\), its projection contains the minimum and \(V/4=(1+dt)/2\), with \(t\ge-d\). If \(\psi\ge\gamma\), the retained projection is monotone and \(V/4=\sqrt{1-d^2}s/2\).

For each case of the first type,
\[
4Q^2-(1+dt)^2=(1-t)(1+t+2d)\ge0.
\]
The second factor is positive for \(d\ge0\), and for \(d<0\) it is at least \(1+d>0\) because \(t\ge-d\). For the remaining major-arc case,
\[
Q^2-\left(1-\sqrt{1-d^2}s/2\right)^2
=a^2-1+\sqrt{1-d^2}s\ge a^2-d^2>0.
\]
For the remaining minor-arc case the squared difference is just \(a^2>0\). Thus \(4Q\ge V\) pointwise in every direction, strictly except possibly the horizontal directions.

The length of a continuously differentiable planar curve is one fourth the integral over the unit circle of the total variation of its orthogonal projections: by integrating its velocity, use \(\int_0^{2\pi}|v\cdot (\cos \theta,\sin\theta)|\,d\theta=4|v|\). After applying an arbitrary invertible linear map \(A\), projections in directions \(u\) pull back to projections along \(A^Tu\); both sides of the pointwise comparison are homogeneous in projection direction. Strictness persists except possibly at two directions, and so integration proves a strictly larger perimeter of the affine image of the inscribed ellipse than length of the affine image of the arc. Translation has no effect. Therefore **no convex region** can contain a proper ellipse arc longer than every full inscribed ellipse; in fact its own arc hull already contains a full ellipse whose perimeter is strictly greater. This conclusion does not depend on whether a supremum among full ellipses is attained.


## 4. Two small consequences of the same finite method

First, the longest circular-arc length in a positive-area polygon with algebraic coordinates is **transcendental**. If its value \(\ell>0\) were algebraic, the preceding threshold function \(G_\ell(x)=\arccos x-\ell/(2\rho(x))\) would have global maximum 0. On each algebraic branch, partition it into monotone/constant pieces by its algebraic derivative as in Section 2. Any global maximum on a nonconstant piece occurs at one of its algebraic endpoints or derivative-cut points (at an interior derivative zero contained in an interval of zero derivative, use a constant sample instead); none can have value 0 by Hermite–Lindemann, with \(x=1\) separately giving a negative value. On a constant piece, an algebraic sample similarly gives nonzero. This is enough to rule out equality with every positive algebraic threshold, though not equality between two stationary lengths.

Second, the **largest-area circular segment inside \(P\)** mentioned in the post is handled by the same finite description and exact algebraic-threshold procedure. The segment is precisely the convex hull of its arc, so it uses the same support constraints. To bound radius, if \(r\ge D\), the arc fitting inside \(P\) is minor and its chord of length at most \(D\) has sagitta at most \(D^2/(4r)\); thus its segment area is at most \(D^3/(4r)\) by the containing chord-aligned rectangle. Compare with a known small disk of positive algebraic radius contained in \(P\) to give an explicit finite cutoff. The optimized area objective for fixed \(x=\cos\phi\) is then
\[
 A(x)=\rho(x)^2(\arccos x-x\sqrt{1-x^2}),
\]
with \(\rho\) computed using that radius cap. The derivative of the parenthesis is \(-2\sqrt{1-x^2}\). An interior extremum thus requires \(\rho'>0\) and
\[
 \arccos x=x\sqrt{1-x^2}+\frac{\rho(x)\sqrt{1-x^2}}{\rho'(x)},
\]
while threshold \(\ell\) uses the algebraic right-hand side \(x\sqrt{1-x^2}+\ell/\rho(x)^2\). In each case isolate and compare by exactly the derivative/sign method of Section 2. As there, no general equality comparator between two transcendental maxima is assumed.
