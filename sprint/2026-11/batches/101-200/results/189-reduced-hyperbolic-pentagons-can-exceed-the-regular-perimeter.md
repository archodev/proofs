# Reduced hyperbolic pentagons can exceed the regular perimeter

**Primary source:** [Original problem](https://arxiv.org/html/2410.03666v2#S4).

**Verified scope:** Sagmeister C4.3 false at every sufficiently small positive fixed width via a nonregular ordinary reduced pentagon.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Sagmeister Conjecture 4.3 is false: small ordinary reduced hyperbolic pentagons with larger perimeter than regular

**Status:** Full disproof for every sufficiently small positive width, using explicit realizable hyperbolic pentagons. Source: Ádám Sagmeister, *On the perimeter, diameter and circumradius of ordinary hyperbolic reduced polygons*, Can. Math. Bull. 68 (2025), 950–965, Conjecture 4.3, https://arxiv.org/html/2410.03666v2#S4 and https://doi.org/10.4153/S0008439525000189 . The assertion is that for a fixed odd n and thickness w the regular ordinary reduced n-gon uniquely maximizes perimeter. The independent paper on maximal AREA is a different objective. Exact searches for Sagmeister/Conjecture 4.3 and regular ordinary hyperbolic polygon perimeter surfaced the source and Lassak's earlier question in the opposite direction, not a prior exact disproof. The Euclidean template used below is credited to the example in the Lassak–Martini 2011 survey §5, Fig. 9; the hyperbolic continuation and disproof are the present result.

## Euclidean template and strict perimeter margin

Let \(t=\sqrt2-1\). The five scaled-plane vertices in order are
\[
v_0=(0,0),\quad v_1=(\lambda,0),\quad v_2=(1,t),\quad v_3=(t,1),\quad v_4=(0,\lambda).
\]
Set
\[
H(\lambda)=\lambda^2(\sqrt2-\lambda)^2-(1-\lambda)^2-t^2
 =\lambda^4+\lambda^2+2\lambda-4+2\sqrt2(1-\lambda^3).
\]
Then \(H(18/25)<0<H(73/100)\), by direct substitution and e.g. \(1.41421356<\sqrt2<1.41421357\), verified by squaring. On this interval
\[
H'(\lambda)=2\lambda(\sqrt2-\lambda)(\sqrt2-2\lambda)+2(1-\lambda)>0,
\]
because the first term has magnitude below 0.05 and the second is at least 0.54. Thus let \(\lambda_0\) be its unique root in \((0.72,0.73)\).

The pentagon is strictly convex (edge cross products are λt at vertices adjacent to the bottom/left edges, \((1-t)(1-\lambda+t)\) at the two upper corners, and \(\lambda^2\) at the origin). Each height to the opposite side is 1. For v0 the opposite side is x+y=√2; for v2 its opposite side is x=0, and analogously for v3; for v1 the opposite line has normal \((1-\lambda,-t)\) and constant \(-t\lambda\), and \(H=0\) is exactly its squared height condition; v4 is reflected. All projections lie strictly inside their opposite edges: v0 projects to the diagonal midpoint, v2/v3 have coordinate t<λ on the axes, and the affine foot parameter on \([v_4,v_3]\) for v1 is
\[
\frac{\lambda(t-1+\lambda)}{t^2+(1-\lambda)^2}\in(0,1)
\]
by the stated rational brackets (v4 follows by reflection). At each side the prescribed opposite vertex is the unique farthest Euclidean vertex: this is immediate on the axes and x+y=√2; on \([v_4,v_3]\), the two competing vertices v0 and v2 have strictly smaller normal projection, using \(t<\sqrt2-\lambda\) and \(t^2>(1-\lambda)^2\), respectively.

Its Euclidean perimeter is
\[
2\lambda_0+2\sqrt{(1-\lambda_0)^2+t^2}+\sqrt2(1-t)
 >1.44+0.988+0.828=3.256,
\]
using \(0.27^2+0.414^2>0.494^2\). The regular Euclidean width-one pentagon has perimeter \(10\tan(\pi/10)=10/\sqrt{5+2\sqrt5}<13/4=3.25\); the last inequality is exactly \(\sqrt5>755/338\), checked by squaring.

## Exact hyperbolic continuation

Use the Klein disk of curvature −1. Let \(s=\tanh w>0\) be small. Take vertices with Klein coordinates \(s\) times
\[
(0,0),\quad(\lambda(s),0),\quad(X(s),Y(s)),\quad(Y(s),X(s)),\quad(0,\lambda(s)),
\]
where
\[
X(s)=\frac{\sqrt2 s^2+\sqrt{1-s^2}}{1+s^2},\quad Y(s)=\sqrt2-X(s),\qquad
X(s)^2+s^2Y(s)^2=1 .
\]
This gives \(X(0)=1,Y(0)=t\). For a scaled-plane point x and line \(a\cdot x=b\), the hyperbolic point-to-line distance satisfies
\[
\sinh d_H(sx,L_s)
 =\frac{s|a\cdot x-b|}{\sqrt{1-s^2\|x\|^2}\sqrt{\|a\|^2-s^2b^2}}.
\]
This is the absolute Lorentz product of the hyperboloid lift \((1,sx)/\sqrt{1-s^2\|x\|^2}\) and the unit spacelike line normal \((sb,a)/\sqrt{\|a\|^2-s^2b^2}\). The distance from the origin to x+y=√2 (scaled) is \(\operatorname{artanh}s=w\). The vertical/horizontal distances from the two adjacent upper vertices equal w because \(X^2+s^2Y^2=1\), as follows by setting this formula equal to \(\sinh w=s/\sqrt{1-s^2}\).

For the remaining pair, apply the formula to the scaled line with normal \(a=(X-\lambda,-Y)\), \(b=-Y\lambda\) and point \(x=(\lambda,0)\). The exact squared equality is
\[
F(s,\lambda):=(1-s^2)\lambda^2(\sqrt2-\lambda)^2
 -(1-s^2\lambda^2)\{(X-\lambda)^2+Y^2(1-s^2\lambda^2)\}=0.
\]
Here \(F(0,\lambda)=H(\lambda)\) and \(H'(\lambda_0)>0\), so the real analytic implicit-function theorem gives \(\lambda(s)\to\lambda_0\), with \(F(s,\lambda(s))=0\). All quantities on the positive unsquared altitude equation are positive for small s. These are five distinct strictly convex Klein vertices by continuity, and hence genuinely convex hyperbolic pentagons. Their orthogonal feet remain in the relative interiors: for each line the normalized Klein coordinates of hyperbolic projection converge to Euclidean projection. This follows directly from the hyperboloid formula \(P_\perp=(P-\langle P,N\rangle N)/\sqrt{1+\langle P,N\rangle^2}\) and expanding the spatial Klein coordinates after division by s.

## Verification of the actual minimum width

Lassak, *Reduced polygons in the hyperbolic plane*, Theorem 1 and surrounding proof, https://doi.org/10.1007/s00013-024-02009-6 , gives the ordinary reduced criterion from equal opposite altitudes with interior feet. For completeness, the following independent verification also avoids any presumption that the common altitude is the minimum of all supporting widths.

Parameterize each supporting Klein line by its inward Euclidean unit normal a and \(b=\min_i a\cdot v_i(s)\). Its Lassak width equals maximum distance to the body (Lassak Claim 1). This maximum is attained at a vertex: along a hyperboloid geodesic edge, normalized point is a positive combination of the endpoint lifts with coefficient sum at most 1, so its nonnegative Lorentz product with the inward unit normal does not exceed the maximum at endpoints. Repeating on geodesic convex combinations proves the claim for the whole polygon. The signed formula above therefore shows that the normalized width \(W_s(a)/w\) converges uniformly to Euclidean width on the circle of normals, and with its first derivative for any candidate distance on a sector with a fixed supporting vertex. Indeed within that sector \(b=a\cdot v_i(s)\) is smooth and the factor \(\operatorname{asinh}(s f)/\operatorname{atanh}s\) extends analytically across s=0.

In the Euclidean limit the minimum directions are precisely the five sides' inward normals and their five opposites. At each such direction the width equals 1 by the opposite-altitude check. From one such normal to the next both support vertices are fixed, so the width is a positive sinusoid with \(W''=-W<0\), hence strictly larger in the interior. Outside fixed small neighborhoods of these ten normals, uniform convergence gives width >w for all small s.

Near a SIDE normal, the designated opposite vertex is uniquely farthest at the corresponding hyperbolic side by strict Euclidean margins and continuity, so the side width is exactly w. On the two adjacent normal sectors the supporting point is the corresponding endpoint of that side. At s=0 the respective derivative of the designated altitude candidate moving FROM the side normal INTO either sector is strictly positive, since the Euclidean perpendicular foot's tangential displacement from either endpoint into the side is strictly positive. The signed distance formula and C¹ convergence preserve this strict positivity on fixed small angular neighborhoods of each sector tip. Thus supporting widths near each side are at least w.

Near the OPPOSITE normal of a side, the supporting point remains the corresponding apex vertex, because its normal is strictly interior to its Euclidean support cone. Let \(\ell\) be the hyperbolic line through this apex perpendicular to the altitude to the side. Its inward normal tends in scaled coordinates to that Euclidean opposite normal, so it is one of these supporting lines for small s. Both endpoints of the side have distance at least w from \(\ell\): the two geodesic lines are ultraparallel with common perpendicular the prescribed altitude of length w. One can also see this by putting the apex at hyperboloid origin, the foot at \((\cosh w,\sinh w,0)\), and side endpoints at \(\cosh u(\cosh w,\sinh w,0)\pm\sinh u(0,0,1)\); the signed products with the unit normal \((0,1,0)\) equal \(\cosh u\,\sinh w\ge\sinh w\). At s=0 the two endpoint distance candidates have strict opposite signs for their angular derivatives, since their tangential Euclidean displacements relative to the altitude line have strict opposite signs (the foot is interior). The derivative signs stay strict in small neighborhoods for s>0. Starting from \(\ell\), choose the increasing endpoint-distance candidate in whichever angle direction one moves. Thus widths near all opposite normals are also ≥w. These three cases establish true minimum width exactly w. The equal opposite altitudes and interior feet certify ordinary reducedness by the quoted criterion.

## Strict hyperbolic inequality

The hyperbolic metric in the scaled Klein disk, divided by s, converges to the Euclidean metric locally; explicitly \(\cosh d_H(sx,sy)=(1-s^2x\cdot y)/\sqrt{(1-s^2\|x\|^2)(1-s^2\|y\|^2)}\), yielding \(d_H(sx,sy)/s\to\|x-y\|\) for any distinct limiting pair. Since \(w/s\to1\), the perimeter/w of the constructed family tends to its Euclidean reference value >3.256.

For the regular comparison, let its circumradius in Klein coordinates be r, and put \(c=\cos(\pi/5)\). The common altitude is \(\operatorname{artanh}r+\operatorname{artanh}(cr)=w\); its side length is \(2\operatorname{asinh}(r\sin(\pi/5)/\sqrt{1-r^2})\). It is ordinary reduced by Lassak's regular odd-gon result (or the same above normalized width verification); thus the comparison is indeed at the same minimum width. As \(w\downarrow0\), \(r/w\to(1+c)^{-1}\), giving its perimeter/w limit \(10\tan(\pi/10)<3.25\). The strict gap in the two limits implies a strictly larger perimeter for our nonregular ordinary reduced pentagon for every sufficiently small positive w. This is a full disproof of Conjecture 4.3, without relying on arbitrary angle sequences being realizable.


## A specific certified instance: \(s=10^{-6}\)

The preceding continuity proof already establishes the full disproof. The following explicit estimates also certify a rational Klein scale \(s=10^{-6}\), with \(\lambda\) any root of the displayed \(F(s,\lambda)\) in \((0.72,0.73)\).

1. **Coordinate and foot margins.** For \(0<s\le10^{-6}\), \(0\le1-X\le s^2\) by \(X^2+s^2Y^2=1\) and \(Y<1\). Directly bounding terms in \(F-H\) on the entire λ bracket gives \(|F-H|<10s^2\): the first-term correction is \(<2s^2\); \((X-\lambda)^2-(1-\lambda)^2\) has modulus \(<2s^2\); \(Y^2(1-s^2\lambda^2)-t^2\) has modulus \(<3s^2\); and the extra factor \(1-s^2\lambda^2\) contributes \(<3s^2\). Hence the endpoint signs persist (the Euclidean sign at 0.72 is below −0.0001 and at 0.73 is above 0.004 by the same rational √2 bounds). The intermediate value theorem gives a root; \(H'>0.49\) gives \(|\lambda-\lambda_0|<21s^2\). Each scaled-plane vertex thus moves by less than \(25s^2\); all norm bounds \(\|p\|<2\) are preserved. All side lengths at s=0 exceed 0.49 and all consecutive edge determinants exceed 0.25 (from the displayed exact determinants), so the perturbation is strictly convex; the coordinate order also gives the same simple polygon. Every Euclidean foot lies more than 0.15 along its edge from either endpoint: the axial and diagonal margins are immediate, and the slanted foot fraction above lies between \(0.38\) and \(0.44\) while the edge exceeds 0.49. For the hyperbolic feet, at an endpoint \(Q=A\) or \(B\) of its prescribed edge, with \(d=B-A\), the derivative along the Klein segment of the normalized cosh-distance numerator \((1-s^2 P\cdot Q)/\sqrt{1-s^2\|Q\|^2}\), divided by \(s^2\), is
\[
-\frac{P\cdot d}{\sqrt{1-s^2\|Q\|^2}}+
\frac{(1-s^2 P\cdot Q)Q\cdot d}{(1-s^2\|Q\|^2)^{3/2}}.
\]
It differs from \((Q_0-P_0)\cdot d_0\) by \(<1000s^2\) using the vertex displacement and norm bounds (each dot-product change is \(<250s^2\), each denominator correction \(<10s^2\)). This quantity is negative at A and positive at B, with Euclidean modulus \(>0.15(0.49)\), so the minimizing foot remains interior.

2. **Quantitative width margins.** A side inward normal angle moves by \(<500s^2\) because its Euclidean edge exceeds 0.49 and its vector moves by \(<50s^2\). The antipodal apex line described above has angle within another \(20s^2\) of the corresponding opposite side normal: if \(\ell\) has Lorentz unit normal \(N\) inward to the apex \(P\), its perpendicular mate through the apex has unit normal \(-(N+\sinh(w)P)/\cosh w\), by the projection formula; the spatial correction is \(O(s^2)\) bounded by \(5s^2\) in norm relative to \(\|N_{\rm spatial}\|\ge1\).

For a fixed choice of supporting vertex q, either the normalized signed distance or its angular derivative differs from its Euclidean analogue by \(<1000s^2\). In fact, write \(T_s=(a\cdot(p-q))D\), \(D=(1-s^2\|p\|^2)^{-1/2}(1-s^2(a\cdot q)^2)^{-1/2}\); for norm ≤2 we have \(1\le D\le1+10s^2,\ |D'|\le10s^2\). Thus \(T_s,T_s'\) change by at most \(90s^2,130s^2\), respectively, using the vertex displacement bound; \(|T_s|,|T_s'|\le5\). Finally \(G_s(x)=\operatorname{asinh}(sx)/\operatorname{atanh}s\) has \(0\le1-G_s'(x)\le20s^2\) there by differentiating, hence \(|G_s(x)-x|\le100s^2\). This proves the stated generous bounds. Without fixing the supporting vertex, the same value bound for full width holds uniformly: the minimum support value \(b=\min_i a\cdot v_i(s)\) moves by at most \(25s^2\), and taking the maximum of the candidate point distances cannot increase the error.

The ten distinct Euclidean side/apex normals are separated by >0.1 radians. For example put \(q=\arctan(t/(1-\lambda_0))\); directly \(\pi/4+0.1<q<\pi/2-0.1\) since \(7/5<t/(1-\lambda_0)<2\) and \(\tan(0.1)<1/8\). In increasing order the ten angles are \(0,\pi/4,\pi/2,\pi-q,\pi/2+q,\pi,5\pi/4,3\pi/2,2\pi-q,3\pi/2+q\). Within 0.02 radians of a reference side or opposite normal the relevant one-sided candidate derivative still points outward from the minimum, in magnitude \(>0.15-4(0.02)>0.07\), because Euclidean candidate second derivatives have modulus at most 4. The angular perturbations and derivative errors above preserve these signs. Around the original side normal within 0.01 radians, use the appropriate endpoint support and designate its unchanged opposite farthest vertex at the actual side (its Euclidean competitors trail by more than 0.15, by the preceding strict differences divided by side length). At the opposite normal near the apex use the ultraparallel pair argument and the increasing endpoint on either side. These give normalized width ≥1 in these neighborhoods. Outside the 0.01 neighborhoods the Euclidean width exceeds \(1+0.0007\): at their endpoints integrate the derivative lower bound 0.07 and then apply strict concavity between consecutive switch normals. The uniform \(1000s^2\) bound proves the same desired lower bound 1 there. The minimum width is therefore exactly \(\operatorname{artanh}(10^{-6})\) in the explicit instance.

3. **Strict perimeter at the explicit scale.** The Klein metric dominates the Euclidean metric (its squared line element is \(\|dx\|^2/(1-\|x\|^2)+(x\cdot dx)^2/(1-\|x\|^2)^2\)), so \(P_H/s\) is bounded below by the scaled-plane Euclidean perimeter. It differs from the template by at most \(250s^2\), since each of five edge lengths moves by \(<50s^2\); hence \(P_H/w>3.255\) because \(w/s<1+2s^2\). For the regular pentagon \(r\le w/(1+c)<2s\), so
\[
P_{\rm reg}/w
 \le 10\tan(\pi/10)/\sqrt{1-r^2}
 < 3.25(1+10s^2)<3.251 .
\]
Thus the exact nonregular pentagon at \(s=10^{-6}\) has strictly larger perimeter than the regular one at its certified minimum width.
