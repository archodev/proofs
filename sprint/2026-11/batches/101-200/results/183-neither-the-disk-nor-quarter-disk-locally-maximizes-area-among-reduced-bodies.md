# Neither the disk nor quarter-disk locally maximizes area among reduced bodies

**Primary source:** [Original problem](https://arxiv.org/html/2606.28612v1#S7).

**Verified scope:** Kominers' two alternatives at fixed thickness one are both false, one bundle; not the global attainment question.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Both the disk and quarter-disk fail to locally maximize area at fixed minimum width among planar reduced bodies

**Status:** Complete negative answers to both local questions in Scott Duke Kominers, *A reduced planar body with area greater than πΔ²/4*, §7 (June 2026), https://arxiv.org/html/2606.28612v1#S7 . This is distinct from the author's already solved GLOBAL counterexample and does not claim the exact maximum area. Both sequences below have minimum width exactly 1, are reduced, converge in Hausdorff distance to the named body, and have strictly greater area. Initial exact-priority searches for Kominers + local maximality, exact arXiv identifier + local area, and quarter-disk reduced local extremality only surfaced the primary question and summaries of it, not a later solution.

## Basic support facts used for both

Write uθ=(cosθ,sinθ), vθ=(−sinθ,cosθ). A continuous 2π-periodic piecewise C² h is a planar support function if h+h″ is a nonnegative measure. Its smooth densities are the curvature radii and the nonnegative jumps of h′ are its atoms. At a direction of differentiability the unique support point is h u+h′v. These are standard support-function identities also stated in the source. For a Lipschitz support function its width is h(θ)+h(θ+π) and area is (1/2)∫(h²−h′²); this follows from the support area formula and periodic weak integration by parts (or polygonal approximation). Hausdorff distance is supremum distance of support functions. A body R of thickness 1 is reduced if every subset K⊆R of thickness at least 1 equals R. Whenever R has width 1 in direction θ, such a K must have exactly the same support values as R in both θ and θ+π, since each individual support can only decrease and their sum cannot decrease. Thus K contains every singleton support point of R at a thickness direction; it also contains their limits. If the remaining boundary is just segments between these points and corners among these limits, R is reduced.

## Quarter-disk: a blunting concentrated about the middle of the normal arc

Let m=π/4+δ with δ>0 small, φ=2m, T=cot m, k=(1/2)cot²m, η=1/2−k. Use the same support construction as Kominers §2 but a different blunting profile: fix b=π/12 and, for 0≤θ≤2m, put

\[
l(\theta)=\begin{cases}\eta\sin m/\sin b,&|\theta-m|\le b,\\0,&\text{otherwise},\end{cases} \qquad r(\theta)=1/2-l(\theta).
\]

In particular η=2δ+O(δ²), and 0≤l<1/2 for δ small. Define c(θ)=∫₀^θ r(t)v_t dt. The endpoint matching, exactly as in the source, uses \(\int l(\theta)\sin(\theta-m)d\theta=0\) and \(\int l(\theta)\cos(\theta-m)d\theta=2\eta\sin m\). These identities hold directly by symmetry and the integrals over the interval of length 2b; hence \(\int_0^{2m}(r-k)v=0\) and \(c(2m)=k(u_{2m}-u_0)\). Set \(a_0=(1/2,0)\), \(a_\varphi=(-1/2,T)\). The support function is
\[
h(\theta)=
\begin{cases}
c(\theta)\cdot u_\theta+1/2,&0\le\theta\le\varphi,\\
a_\varphi\cdot u_\theta,&\varphi\le\theta\le\pi,\\
-c(\theta-\pi)\cdot u_{\theta-\pi}+1/2,&\pi\le\theta\le\pi+\varphi,\\
a_0\cdot u_\theta,&\pi+\varphi\le\theta\le2\pi .
\end{cases}
\]
The pieces match by the displayed endpoint condition. The active curvature radii on the first and third intervals are 1−l and l; both gaps have zero curvature. The only derivative jumps are T at π and π+φ, as follows from c(φ)=k(uφ−u0) or source §3. The changes in l at the interior cutoffs introduce no derivative jumps, since h′=c·v on the first active interval (with the corresponding signed expression on the third), so h' stays continuous there. The resulting convex body has width exactly 1 in every active direction. In the gap use j=π−θ, 0≤j≤π−φ, so \(w=\cos j+\tan((\pi-\varphi)/2)\sin j\ge1\), with strict inequality in the interior; the opposite gap is identical. Both sides of every open active antipodal pair are differentiable, so their support points are forced even when lower radius zero gives a constant corner. The boundary consists of their traces and limiting endpoints connected by the two edge atoms; the remaining gap corners are exactly aφ and a0, already forced by the limits on the first active interval. Therefore the body is reduced by the common criterion.

Use the source's boundary integral (eq. 3), which applies unchanged to this piecewise smooth profile. With
\[
I(g)=\frac12\int_0^{2m}\int_0^{2m} g(s)g(t)\sin|s-t|\,ds\,dt
\]
it gives \(A=I(r)+m/2+\sin(2m)/4\). Expanding \(r=1/2-l\) yields the convenient exact identity
\[
A=m-\int l+\cos m\int l(\theta)\cos(\theta-m)\,d\theta+I(l)
 =m-2\eta\sin m\left(\frac{b}{\sin b}-\cos m\right)+I(l).
\]
Here \(I(l)=O(\delta^2)\), and is nonnegative since \(|s-t|\le2m<\pi\). Thus
\[
A-\pi/4=\left(3-\frac{2\sqrt2\,b}{\sin b}\right)\delta+O(\delta^2)>0
\]
for all sufficiently small δ. Indeed b/sin b<sec b by tan b>b, and \(2\sqrt2\sec(\pi/12)=4(\sqrt3-1)<3\). The profiles converge uniformly to r≡1/2 and the interval endpoints converge. The support formulas then converge uniformly, by uniform Lipschitz bounds and matching continuous limits, to the radius-one quarter-disk centered at \((-1/2,0)\) with radial edges in directions 0 and π/2. At the limit its outer trace is \(u_\theta-(1/2)u_0\) for 0≤θ≤π/2 and its inner trace is the constant center \(-(1/2)u_0\). This identifies the Hausdorff limit and refutes quarter-disk local maximality.

## Disk: two short antipodal normal gaps with compact quadratic tails

Fix a small \(a>0\). There are two angular gaps of half-length a, centered at 0 and π. Define a \(\pi\)-periodic even-under-antipodes part E: equal to 1/2 off the gaps, and in either gap \(E(x)=\cos x/(2\cos a)\), with x the signed offset from its center. Let \(q=a/6\), \(W=(\tan a)/2-q\cos a\), \(L=2q\sin a/W\), and \(B=W/L\). Then \(W/a\to1/3\), \(L/a\to1\), \(B\to1/3\). For a small enough, W>0 and the two gap-plus-tail neighborhoods are disjoint.

For the first gap and its two tails define an odd function of x:
\[
O(x)=\begin{cases}
q\sin x,&|x|\le a,\\
\frac B2(a+L-x)^2,&a\le x\le a+L,\\
0,&x\ge a+L,
\end{cases}\qquad O(-x)=-O(x).
\]
At the second gap and left/right tails use the negative of the corresponding values; elsewhere use zero, so \(O(\theta+\pi)=-O(\theta)\). The matching values at x=a follow from \(BL^2/2=WL/2=q\sin a\); at \(\pm(a+L)\) values and first derivatives match zero. Take \(h=E+O\). On any tail, its curvature density is \(1/2+O+O''>0\) for all sufficiently small a because \(\|O\|_\infty=O(a^2)\) and \(|O''|=B\to1/3\). Off the gaps and tails density is 1/2; in the gap density is zero because both parts are homogeneous solutions of \(f+f''=0\). At each gap endpoint E' has positive jump \((\tan a)/2\). In the first neighborhood O' has jump \(+(\tan a)/2\) at −a and \(-(\tan a)/2\) at +a, since the outer derivative of the tail next to the gap is \(-W=q\cos a-(\tan a)/2\) and reflection leaves O′ even locally. Thus total h' jumps are tan a at −a and 0 at +a. For the antipodal neighborhood the roles reverse. This proves convexity and explains the geometry: each of the two corners has one edge on only one side of its normal cone.

The width is \(2E\), equal to 1 outside the open gaps and greater than 1 inside. All regular support points in active directions are forced. Each gap has a single corner as support point (its curvature density and its internal atom mass vanish); that corner is forced by continuity from the active side at the endpoint of that gap where the derivative jump is zero. The endpoints at both ends of every edge atom are therefore forced, one from the gap corner and one as an active limit. The body is reduced. Also \(\|h-1/2\|_\infty=O(a^2)\), so the bodies converge to the width-one disk.

For the area, E and O are respectively invariant and anti-invariant under a π shift, so the cross terms in the support area identity vanish exactly. For each of the two oriented gaps, the even contribution above that of the disk is
\[
\frac12\int_{-a}^a\left[\frac{\cos(2x)}{4\cos^2a}-\frac14\right]dx
=\frac{\tan a-a}{4}=\frac{a^3}{12}+O(a^5).
\]
For the odd contribution of one neighborhood, \(\int O^2=O(a^5)\); the interior derivative is \(q\cos x\), so half its squared integral is \(a^3/36+O(a^5)\). In either active tail the derivative is linear from modulus W to zero, so the two tails together contribute \(W^2L/3\) to half the squared derivative integral. Since \(W^2L/3=2Wq\sin a/3=(1/27)a^3+o(a^3)\), the leading odd loss per neighborhood is \((1/36+1/27)a^3=(7/108)a^3\). Summing both neighborhoods yields
\[
A-\pi/4=2(1/12-7/108)a^3+o(a^3)=a^3/27+o(a^3)>0
\]
for every sufficiently small positive a. This refutes disk local maximality. In a diagram the visibly meaningful object is the alternating edge allocation at the two normal cones; the protrusion itself is order a² and too small to see near the limit unless magnified.

## Scope

These are two components of the same local-extrema question in §7, not recycled evidence for the published global result. The new disk perturbation has arbitrarily small **positive** area gain; it does not claim a greater numerical improvement than Kominers's fixed global construction. The local sequences do not determine the exact global supremum or its attainment.
