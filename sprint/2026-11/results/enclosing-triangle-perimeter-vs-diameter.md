# Minimum-perimeter and minimum-diameter covering triangles can be entirely different

Exact question: R. Nandakumar, [MathOverflow 407397, Question 3](https://mathoverflow.net/questions/407397/least-area-and-least-perimeter-triangles-that-contain-a-convex-planar-region-h), October 2021, asks whether for every convex planar region and fixed number of sides, a least-perimeter enclosing polygon and a least-diameter enclosing polygon coincide. **False already for triangles:** the two optimizer sets can be disjoint, even when the enclosed body is a rational polygon. This is separate from the posted answer to Question 1 (area versus perimeter), and from the prior campaign problem on area–perimeter enclosing trapezoid orientation.

## Stadium and its two triangular covers

Let \(S=[-2,2]\times\{0\}\) and let \(B\) be the closed unit disk. The stadium is \(K=S+B\). If a triangle \(T\) is cut out by the three inequalities \(u_i\cdot x\le h_i\), with unit outward normals \(u_i\), then \(K\subseteq T\) means exactly \(u_i\cdot s\le h_i-1\) for every \(s\in S\) and every \(i\). In words: \(T\) contains the stadium iff its three sides shifted inward by distance 1 enclose the segment. Write \(T'\) for this inward-offset triangle. If \(r(T)\le1\), the intersection after offsetting is empty or a singleton (use the centered incircle support inequalities and the positive side-length weights balancing the three normals), so it cannot contain \(S\). Otherwise \(T'\) is a nondegenerate homothetic copy of \(T\) about the incenter, with inradius \(r'=r(T)-1\). Consequently
\[
 D(T)=D(T')+\frac{D(T')}{r'}.
\]
Here \(D\) means Euclidean diameter, which for a triangle is its longest side (separate convexity of squared distance).

For any triangle of inradius \(r'\), the longest side is opposite the largest angle \(\gamma\). Its length is \(r'[\cot(\alpha/2)+\cot(\beta/2)]\), by the two incenter tangency right triangles. Since \(\gamma\ge\pi/3\), strict convexity and decrease of cotangent imply
\[
  \frac{D(T')}{r'} \ge 2\cot((\alpha+\beta)/4)\ge 2\sqrt3,
\]
with equality only for an equilateral triangle. Since \(D(T')\ge |S|=4\), the minimum possible enclosing diameter is \(4+2\sqrt3\), attained exactly by the equilateral offset triangles of those equilateral \(T'\) that have the segment as an entire side. Indeed if the two endpoints of the segment attain the diameter of \(T'\), each must be a vertex by strict convexity of squared distance in either endpoint. The two optimal triangle placements are mirror images across the segment line. They both have perimeter \(12+6\sqrt3\); one has vertices
\[
  (-2-\sqrt3,-1),\quad(2+\sqrt3,-1),\quad(0,2+2\sqrt3).
\]

Now take instead \(T'\) with vertices \((-2,0),(2,0),(0,2)\), with hypotenuse exactly \(S\), and shift its sides outward by 1. The resulting cover has vertices
\[
  (-3-\sqrt2,-1),\quad(3+\sqrt2,-1),\quad (0,2+\sqrt2).
\]
Its perimeter is \(10+8\sqrt2<12+6\sqrt3\), so no diameter-minimal triangle minimizes perimeter. This competitor itself is not claimed to be perimeter-minimal.

Both minimizing sets exist in this argument (also in the polygonal variation below). For either objective, use a minimizing sequence of covering triangles bounded in diameter by some common constant (diameter \(\le\) perimeter also). Every vertex then stays within that constant of a fixed point in the enclosed body. A convergent subsequence of vertex triples gives a covering triangle by closedness and continuity, and the enclosed body has positive area so the limiting triangle is nondegenerate.

## Explicit rational polygon instead of a smooth stadium

Let \(Q\) be the convex hull of the quarter-turn rotations of the three points
\[
 (1,0),\qquad (15/17,8/17),\qquad (8/17,15/17).
\]
This is a rational twelve-gon with \(Q\subseteq B\). The minimum dot product of consecutive unit vertices is \(240/289\); thus the distance from the origin to each edge is at least
\(\sqrt{(1+240/289)/2}=23/(17\sqrt2)>191/200\). In particular \(\rho B\subset Q\) for \(\rho=191/200\). Use the explicit rational polygon \(K_{\rm rat}=S+Q\), i.e. the convex hull of the 24 points obtained by adding either endpoint of \(S\) to each supplied vertex of \(Q\). The certificates below only use
\[
   S+\rho B\ \subseteq\ K_{\rm rat}\ \subseteq\ S+B.
\]

If \(T\) is a diameter minimizer covering \(K_{\rm rat}\), then \(D(T)\le4+2\sqrt3\) by the outer equilateral stadium cover. Its offset by \(\rho\) contains the segment, so
\[
   D(T)\left(1-\frac{\rho}{r(T)}\right)\ge4,
   \qquad
   r(T)\ge\rho\,\frac{D(T)}{D(T)-4}
       \ge\rho\,\left(1+\frac2{\sqrt3}\right).
\]
The last inequality follows since \(x/(x-4)\) is decreasing for \(x>4\), and positivity of the inradius and the preceding inequality imply \(D(T)>4\). Every triangle satisfies \(P(T)\ge6\sqrt3r(T)\) by the same three cotangents and Jensen. Consequently \(P(T)\ge \rho(12+6\sqrt3)>10+8\sqrt2\): all diameter optimizers lose to our exact right-isosceles outer-stadium cover, which still contains \(K_{\rm rat}\).

Rational replay for the strict inequalities: \(\sqrt2<99/70\) and \(\sqrt3>19/11\) by squaring. Thus \(23/(17\sqrt2)>1610/1683>191/200\) (multiply positive denominators), and
\[
  (191/200)(12+6\sqrt3) > 46986/2200 > 746/35 > 10+8\sqrt2,
\]
where the middle comparison uses \(1644510>1641200\).

## Arbitrary aspect ratio, exact short-stadium perimeter, and a sharp gap

For a nonzero segment length \(\ell\) and disk radius \(r>0\), the same erosion argument gives exact minimum enclosing diameter \(\ell+2\sqrt3r\), again only with equilateral triangle covers. There is **no positive threshold** in \(\ell/r\) for a perimeter mismatch. To see this, keep the segment as an entire longest side of an isosceles eroded triangle of opposite angle \(\gamma\in[\pi/3,\pi)\). Write \(x=\sin(\gamma/2)\), \(c=\cos(\gamma/2)=\sqrt{1-x^2}\). Its perimeter after outward offset is
\[
   P_{\ell,r}(x)=\ell(1+1/x)+\frac{4r c}{1-x}+\frac{2r c}{x}.
\]
The first term is the eroded perimeter by the sine law; the additional perimeter is \(2r\) times the sum of the three half-angle cotangents, from homothety and the tangent-length formula. The last two terms have derivative zero at \(x=1/2\) (also the equal-angle minimum of the cotangent sum). The derivative of the first term there is \(-4\ell<0\). Thus the equilateral diameter optimizer loses for every \(\ell>0,r>0\).

For \(0<\ell\le4r\), the formula above in fact captures all perimeter optimizers. For any fixed angles, the eroded triangle need only have longest side exactly \(\ell\): its perimeter grows linearly with longest side length, while the offset additive contribution is scale invariant. Place the segment as that side. With fixed largest angle \(\gamma\) and other angles \(\alpha,\beta\), put \(u=\cos((\alpha-\beta)/2)\). The exponent-free identities give the objective as
\[
  \ell(1+u/x)+\frac{4r c}{u-x}+\frac{2r c}{x},\qquad x<u\le1.
\]
Its derivative in \(u\) is \(\ell/x-4r c/(u-x)^2<0\), since \(xc\ge(1-x)c>(1-x)^2\) for \(1/2\le x<1\) and \(\ell\le4r\). Hence \(\alpha=\beta\) is forced. For this isosceles family, the derivative of \(P_{\ell,r}(x)\) has sign of
\[
 \frac{2(2x-1)(1+x)}{(1-x)c}-\frac{\ell}{r}.
\]
The first term increases strictly from zero to infinity on \([1/2,1)\) (increasing numerator and positive decreasing denominator) so it equals \(\ell/r\) once. For \(\ell=4,r=1\) the root is \(x\approx0.65645420474\) and the minimum perimeter is \(21.1749400727\) approximately; the displayed equation is its exact specification. This is supplementary; the primary disproof already has simple radicals.

Over all convex planar bodies, the possible ratio between the perimeter of a diameter-minimal enclosing triangle and the minimum perimeter of an enclosing triangle has **sharp supremum \(3/2\)**. Indeed every triangle has \(2D<P\le3D\), so for any diameter-minimal \(T_D\) and perimeter-minimal \(T_P\), \(P(T_D)/P(T_P)<3/2\). Take stadium radius 1, length \(\ell\to\infty\). Its diameter-minimizer perimeter divided by \(\ell\) tends to 3. The minimum perimeter divided by \(\ell\) tends to 2: lower bound \(2(\ell+2\sqrt3)/\ell\), upper bound \(P_{\ell,1}(x)/\ell\to1+1/x\) for every fixed \(x<1\), then let \(x\to1\). The ratio therefore approaches \(3/2\), though never attaining it for a positive-area enclosed body.

## Priority and separation

the reviewers checked the live official Stack Exchange endpoint on Nov. 28, 2026: the sole MO407397 answer is Matt F.'s different minimum-area versus minimum-perimeter example and finite orientation enumeration, with no diameter result. Its six comments address that area–perimeter issue or a different criticism of the second question, not Question 3. Exact title/statement/ID and enclosing-triangle stadium/capsule priority searches found no exact result on this question, and internal notes referenced MO407397 only for the different area–perimeter item. This is a scoped priority screen, not a universal claim.
