# Equal-diameter triangular dissection with any prescribed number of pieces

**Source:** [Original problem](https://mathoverflow.net/questions/442003/cutting-triangles-into-triangles-with-equal-longest-side?r=31).

2026-11-28. **Complete constructive affirmative answer** to [Nandakumar, MathOverflow 442003 (2023)](https://mathoverflow.net/questions/442003/cutting-triangles-into-triangles-with-equal-longest-side?r=31): for every nondegenerate Euclidean triangle and every integer \(n\ge 1\), there is a finite dissection into exactly \(n\) nondegenerate triangles with the same diameter. The diameter may depend on the input and \(n\). “Dissection” means closed triangles with disjoint interiors covering the input; T-junctions are permitted, and the source just asks to cut the triangle into such pieces. No claim of edge-to-edge output. The source linked the distinct [MO392596](https://mathoverflow.net/questions/392596/cutting-convex-polygons-into-triangles-of-same-diameter) asking even existence for unrestricted count; that weaker result is prior in [Bezdek–Bisztriczky (2015)](https://doi.org/10.1007/s13366-014-0206-6). Exact targeted searches returned the unanswered MO442003 and no exact all-prescribed-\(n\) prior; the author's [linked Blogspot post, March 2 2023](https://nandacumar.blogspot.com/2023/03/some-questions-on-partitioning-into.html) independently poses the exact question as item 1 and supplies no solution. The full 2015 paper was not retrievable, so priority is provisional rather than absolute.

Label any triangle so \(AB=c\ge AC=b\ge BC=a\). Write \(\alpha,\beta,\gamma\) for the angles at \(A,B,C\) respectively, so \(\alpha\le\beta\le\gamma\), \(\alpha,\beta<90^\circ\), and \(2b>c\). We repeatedly use strict convexity of the Euclidean ball: distances from a fixed point to interior points of a segment with endpoints in its closed radius-\(d\) disk are strictly below \(d\).

## Two and three pieces, and an auxiliary half-scale three-piece construction

**Two, with both longest edges unique.** If \(c>b>a\), take \(S\) in \(AB\) with \(SB=b\), and cut \(CS\): pieces \(CAS,CBS\) have unique longest sides \(AC,SB\), since \(AS=c-b<b\), \(a<b\), and \(CS<b\) by convexity on \(AB\). If \(c>b=a\), take \(S\) just to the right of the same point so \(AS,SB<b\); the pieces now uniquely attain diameter \(b\) on \(AC,BC\). If \(c=b\), cut \(AP\) for any interior \(P\) of \(BC\); both resulting pieces uniquely attain diameter \(c\) on their surviving full edges \(AB,AC\), respectively.

**Three at any \(d\in(b,c)\) when \(c>b\).** Take \(S\in AB\) with \(SB=d\). Take \(T\) in \(BC\) with \(AT=d\), by the intermediate value theorem between \(|AB|=c\) and \(|AC|=b\). The triangles \(TBS,TSA,TAC\) have unique longest sides \(SB,TA,TA\), respectively: \(AS=c-d<d\); \(BT,CT\le a<d\); \(ST<d\) by convexity along \(AB\); and \(AC=b<d\).

**Three when \(c=b>a\).** For \(d<c\) sufficiently close to \(c\), take \(T\in AC\) with \(AT=d\), and \(S\in AB\) close to \(A\) with \(SC=d\). Such an \(S\) exists from the continuous distance function, and its \(AS=x\) is on a strictly decreasing initial branch (derivative of the squared distance at \(x=0\) is \(-2c\cos\alpha<0\)). At \(x=c-d\), the squared distance to \(C\) exceeds \(d^2\) by \(2c(c-d)(1-\cos\alpha)>0\). Hence \(x>c-d\) at the small root, giving \(SB<d\). Also \(AS<d,CT=c-d<d,ST<d\) (convexity on \(AC\) about \(S\)) and \(BC=a<d\). Thus \(SBC,SCT,STA\) each has exactly one diameter-\(d\) side, namely \(SC,SC,AT\). If equilateral, cut from any interior point to the three vertices: each resulting triangle uniquely attains diameter \(c\) on its full exterior side.

**Property P.** Call a triangle *half-three* if its shortest side \(a\le c/2\) and its largest angle is nonacute; this entails \(b<c\) and \(a^2+b^2\le c^2\). Such a triangle splits into three triangles at diameter \(d=c/2\). Set \(S\) the midpoint of \(AB\), and \(T\in AC\) with \(CT=d\) (possible because \(d<b<2d\)). In the pieces \(SBC,SCT,STA\), the edges \(SB,CT,SA\), respectively, have length \(d\). Moreover \(SC\le d\) since
\[
SC^2-d^2=b^2-2bd\cos\alpha
=\tfrac12(a^2+b^2-c^2)\le0.
\]
All remaining edges are at most \(d\), including \(ST\) by convexity along \(AC\). A useful criterion for showing a triangle half-three is this: if a side of length \(L\) meets one of length \(t\le L/2\) at angle \(\theta<90^\circ\), and \(0<t\le L\cos\theta\), then the third side \(z\) satisfies \(z^2+t^2=L^2+2t(t-L\cos\theta)\le L^2\). In particular \(L\) is the unique longest side and its opposite angle is nonacute.

## Uniform four-or-five refinement at exactly half the original diameter

Every triangle splits into four congruent triangles at half its diameter by the midpoint construction. We prove that five pieces at the *same* half-diameter are always possible too. Scale so \(AB=2\) and target diameter 1. Let \(M\) be the midpoint of \(AB\). Seek \(X\) in the relative interior of \(AC\), \(Y\) in that of \(BC\), such that
\[
 |XY|=1,\quad |AX|,|CX|,|BY|,|CY|,|MX|,|MY|\le1.
\]
The four triangles \(AMX,BMY,CXY,MXY\) then tile the original triangle: \(M,X,C,Y\) form a convex quadrilateral in boundary cyclic order and its diagonal is \(XY\). Their designated sides of length 1 are \(AM,BM,XY,XY\). If any one of the other six displayed lengths also equals 1, one of the pieces contains two length-1 sides. Split that piece by a segment from their shared endpoint to any interior point of the opposite side. Both children retain one length-1 side and have no longer edge, giving five.

**Case \(a>1\).** Start \(X,Y\) at their midpoints. If any extra length is already 1, done (in particular if \(b=2\)). Otherwise all six bounds are initially strict. Put \(u=|CX|,v=|CY|\). Vary positive \(u,v\) along
\[
u^2+v^2-2uv\cos\gamma=1,\qquad
v=(r^2+1-2r\cos\gamma)^{-1/2},\qquad u=rv,
\]
starting at \(r=b/a\) and increasing \(r\). Since \(v\to0\), the condition \(v\ge a-1>0\) eventually fails. Stop at the first binding constraint among the six required bounds. At that instant
\(u\in[b-1,1]\subset(0,b)\) and \(v\in[a-1,1]\subset(0,a)\), so the triangles remain nondegenerate. The binding bound gives the extra length-1 side.

**Case \(a\le1\).** Since \(b>1\), take \(X\) with \(AX=1\). Here \(CX=b-1\le1\), and \(MX^2=2-2\cos\alpha\le1\) as \(\alpha\le60^\circ\). We choose \(Y\in BC\) with \(XY=1\) and \(MY\le1\); its two along-edge bounds are automatic since \(a\le1\). Place \(A=(0,0),B=(2,0),X=(\cos\alpha,\sin\alpha)\), and write \(Y=B+t(-\cos\beta,\sin\beta)\), for \(0\le t\le a\). Then \(XB^2=5-4\cos\alpha>1\), and \(MY\le1\) holds exactly when \(t\le t_0=2\cos\beta\).

If \(a\le t_0\), then \(b<2\): indeed \(b=2\) would imply \(\beta=\gamma\), \(a=4\sin(\alpha/2)\), and \(t_0=2\sin(\alpha/2)=a/2\). Consequently \(XC<1\), and continuity gives \(0<t<a\) with \(XY=1\). If \(a>t_0\), let \(Y_0\) be the point at \(t=t_0\). Then \(Y_0-M=(-\cos 2\beta,\sin 2\beta)\) is a unit vector, while \(X-M=(\cos\alpha-1,\sin\alpha)\). The inequality \(XY_0\le1\) reduces by dot product to
\[
 \sin\alpha\cos\beta\ \ge\ (1-\cos\alpha)\sin\beta
 \quad\Longleftrightarrow\quad
 \beta+\alpha/2\le90^\circ.
\]
The last bound follows from \(\beta\le\gamma\). Thus continuity gives \(0<t\le t_0<a\) with \(XY=1\) and \(MY\le1\). In either branch \(AX=AM=1\) gives the desired fifth triangle.

## Six, seven, and eleven pieces

**Six.** Use the two-piece construction above with both longest edges unique, of common length \(L\). Choose \(d<L\) strictly above both pieces' second-longest sides. Use the generic three-piece construction at diameter \(d\) independently in each one.

**Seven.** There are four exhaustive cases.

1. If \(c=b\), make the two-piece cut from \(A\) to \(P\in BC\) very near \(B\). Piece \(ABP\) is half-three: its short side \(BP\) can be made smaller than both \(c/2\) and \(c\cos\beta\), and meets \(AB\) at angle \(\beta<90^\circ\). The two pieces have diameter \(c\); refine that one into three and the other into four at \(c/2\).
2. If \(c>b\ge 2c/3\), cut \(CS\) with \(SB=b\) so the two diameters are \(b\). Piece \(CAS\) is half-three, since \(AS=c-b\le b/2\le b\cos\alpha\). Refine it into three and the other into four at \(b/2\).
3. If \(b<2c/3\) and \(a<b\), put \(S\in AB\), \(x=AS\), \(g(x)=CS\), and \(D(x)=\max(c-x,a,g(x))\), the diameter of \(CBS\). Let \(x_0=\max(c/2,a)<b\). We have \(g(c/2)<c/2\), by the median formula \(g(c/2)^2=(a^2+b^2)/2-c^2/4\) and \(a^2+b^2<c^2\). Also \(g(x)^2-x^2=b^2-2bx\cos\alpha\) decreases in \(x\), so \(g(x_0)<x_0\). Thus \(D(x_0)=x_0\). Cut \(CAS\) at \(SR\), where \(R\in AC\) satisfies \(CR=x\). At \(x=x_0\) the two pieces \(ASR,SCR\) have unique longest length \(x_0\) on edges \(AS,CR\): \(AR=b-x_0<x_0\), \(CS=g(x_0)<x_0\), and \(SR<x_0\) by strict convexity from \(SA=x_0,SC<x_0\). Now increase \(x\) slightly. The two pieces retain unique longest length \(x\), and \(D(x)<x\) by the strict inequalities \(x>c/2,a,g(x)\). By continuity \(D(x)\) is still strictly above both second-largest sides. Apply the generic three-piece construction to both at diameter \(D(x)\), while leaving \(CBS\) intact. This gives \(3+3+1=7\).
4. If \(b=a<c\) in the remaining case, take \(S,T\in AB\) symmetrically with \(AS=BT=x\). At \(x_0=(c-a)/2\), \(ST=a>x_0\), and \(CS=CT<a\) by strict convexity. Increase \(x\) slightly, so \(d=ST=c-2x<a\) still exceeds \(x,CS,CT\). Leave \(CST\) intact with diameter \(d\); each of \(CAS,CTB\) uniquely has diameter \(a\) and second-largest side less than \(d\), so use three pieces in each at diameter \(d\).

**Eleven.** We first choose a three-piece dissection of common diameter \(d\) with one half-three piece, then refine the three pieces at \(d/2\) into \(3+4+4\).

* If \(c>b\), use the generic three-piece construction with \(d\uparrow c\) and \(T\) chosen near \(B\) (the distance function \(AT\) decreases strictly initially from \(c\), as \(\beta<90^\circ\)). Piece \(TBS\) has \(SB=d\), \(BT\to0\), and its incident angle at \(B\) is \(\beta<90^\circ\), so it is half-three.
* If \(c=b>a\), use the above near-\(c\) dissection. Piece \(SCT\) has \(SC=d\), \(CT=c-d\to0\), and its angle at \(C\) tends to zero as \(S\to A\), so it is half-three.
* If equilateral, make the interior three-fan from a point \(O\) very close to \(A\). Piece \(ABO\) has \(AB=c\), \(AO\) arbitrarily small, and its angle at \(A\) lies below \(60^\circ\), so it is half-three.

## Completion and algorithm

If a count \(k\) is achievable for every triangle, independently apply the four-or-five refinement to each of its \(k\) equal-diameter pieces. Since both options halve the diameter, every count in the inclusive integer interval \([4k,5k]\) is achievable. The identity gives 1; the above constructions give the bases 2,3,4,5,6,7,11; refining the counts 2 and 3 gives 8–10 and 12–15. The intervals \([4k,5k]\) for \(k\ge4\) are consecutive or overlap, since \(4(k+1)\le5k+1\); they cover every integer \(n\ge16\), each time with \(k<n\). Strong induction completes the result.

The proof is constructive in exact real arithmetic: distances come from square roots of squared distances; the prescribed-distance point on a segment solves a quadratic; the few sufficiently small perturbations can be chosen by testing dyadic steps until the stated strict inequalities hold; the first ellipse boundary event is a finite algebraic equation among the six candidate constraints along the explicit one-parameter branch. At induction step select \(k\) with \(4k\le n\le5k\), apply the five-way refinement to \(n-4k\) pieces and the four-way refinement to the others. No numerical assumption or search over floorplan types is used.
