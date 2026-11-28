# Two exact counterexamples to the polygon-piece Malfatti variant

Source: Nandakumar, [MathOverflow 402411, A Variant of the Malfatti Problem](https://mathoverflow.net/questions/402411/a-variant-of-the-malfatti-problem), August 2021 with October 2023 supplement. Its main question packs three regular \(m\)-gons of independent sizes and orientations into an arbitrary triangle and asks if sequential maximum-size choice maximizes covered area, including a suggestion of an even-\(m\) restriction. **No, already for \(m=4\)** with no greedy ties. The separate last question asks if an equilateral triangle and a greedy layout globally realize the highest disk-covered fraction for every disk count. **No, already for two disks, also for three.** Same source bundle. The distinct aside on three disks in arbitrary convex quadrilaterals is not resolved here; likewise not the n≥4 disk-area conjecture for a fixed general triangle. The 2016 sum-of-radii conjecture is a different already verified bundle.

## 1. Three squares: taking the biggest first loses

Use \(A=(0,0), B=(1,0), C=(3/4,3/4)\). The maximum total square area along **every** greedy run is
\[
 \frac{3835}{14641};
\]
one other packing has total area
\[
 \frac{2529}{9604}=\frac{3835}{14641}+\frac{195749}{140612164}.
\]

### Why no hidden rotation improves a single greedy square

For a triangle \(T=\{x:n_i\cdot x\le b_i\}\), let \(n_i\) be its outward unit normals and \(L_i\) the lengths of its three sides. They satisfy \(\sum_i L_i n_i=0\) (rotate and sum the directed edges). Consider a square of side length \(s\) with center \(o\) and unit perpendicular directions \(u(\theta),v(\theta)\); it lies in \(T\) iff
\[
 n_i\cdot o\le b_i-(s/2)f_i(\theta),
 \qquad f_i(\theta)=|n_i\cdot u(\theta)|+|n_i\cdot v(\theta)|.
\]
These inequalities are feasible iff their right-hand sides have nonnegative \(L_i\)-weighted sum. Necessity follows by summing; for sufficiency, solve any two equalities in \(o\) and use the relation of the normals for the remaining inequality. Thus the maximal side for this orientation is \(2\sum_i L_i b_i/\sum_i L_i f_i(\theta)\), and at that size the translation is unique (all three inequalities are tight). On every open interval between adjacent zeros of the absolute-value expressions, the positive denominator \(F(\theta)=\sum_i L_i f_i(\theta)\) has \(F''=-F<0\). Strict concavity shows that no interior angle between breakpoints minimizes \(F\). At a breakpoint one of the square directions is parallel to a host edge. Hence every largest square has an edge direction parallel to an edge of the triangle. This proves the restriction even when the input permits arbitrary rotations.

In a nonobtuse triangle, with base length \(L\) and altitude \(H\), the maximal base-aligned square has side \(s=LH/(L+H)\). Indeed its bottom edge can be translated to the base and the top horizontal chord at height \(s\) has length \(L(1-s/H)\), so containment requires \(s\le L(1-s/H)\); equality is realized by the inward-sloping other sides. This also follows from the all-three-supports condition, and still holds for right angles incl. aligned legs. Write \(K=LH=2\,\operatorname{area}(T)\). For side lengths \(L'>L\), in an acute triangle
\[
 [L'+K/L']-[L+K/L]=(L'-L)(1-K/(LL'))>0,
\]
since \(K/(LL')\) is the sine of the angle they enclose. Thus for a scalene acute triangle the shortest side uniquely determines the maximal square orientation. In a right triangle the two legs give the same square aligned with both, and the hypotenuse is strictly worse by the same difference against a leg (the relevant sine is strictly less than one). A square removed in one of these alignments partitions the complement into two lateral right triangles (possibly one zero) and a top triangle similar to the original. A further square's interior is connected and cannot cross the removed closed square; hence it must occupy a single open component (boundary touching is allowed).

### Exact greedy and alternative placements

In the displayed host, the dot products confirming acuteness at \(A,B,C\) are \(3/4,1/4,3/8\). Its shortest side is \(BC\), of length \(L=\sqrt{10}/4\). Use \(B\) as local origin, and the orthonormal two axes \(e=(-1,3)/\sqrt{10}\) along \(BC\), \(f=(-3,-1)/\sqrt{10}\) pointing into the triangle. The opposite apex \(A\) has local coordinates \((p,H)=(1/\sqrt{10},3/\sqrt{10})\); \(q=L-p=3/(2\sqrt{10})\). Thus \(p/H=1/3,\ q/H=1/2\). The first greedy square has side \(s=3\sqrt{10}/22\) and local lower left \((s/3,0)\). The top triangle scale is \(\lambda=1-s/H=6/11\); its largest square has side \(\lambda s\). The lateral right triangles have height \(s\) and bases \(s/3,s/2\), so their maximal square sides are \(s/4,s/3\). Because \(\lambda>1/3\) greedy next takes the top triangle square. This square leaves a further similar top triangle with best side \(\lambda^2 s\) and lateral best sides \(\lambda s/4,\lambda s/3\). Since \(\lambda^2<1/3\), the third greedy square is the old larger right cap with side \(s/3\). These comparisons are strict. Its total area is \(s^2(1+\lambda^2+1/9)=3835/14641\).

Take instead the largest **horizontal** square along \(AB\), of side \(u=3/7\), with lower left \((u,0)\). Its left cap is a right isosceles triangle of legs \(u\), fitting a horizontal square of side \(u/2\); its top cap is similar to \(T\) by scale \(u\), fitting a horizontal square of side \(u^2\). These pieces fit with disjoint interiors by their cap decompositions. Their area is \(u^2+u^2/4+u^4=2529/9604\). The explicitly rational replay coordinates of all six squares, in cyclic order, are:

| Square | Vertices |
|---|---|
| Greedy 1 | (21/22,3/22), (9/11,6/11), (9/22,9/22), (6/11,0) |
| Greedy 2 | (63/121,9/121), (54/121,36/121), (27/121,27/121), (36/121,0) |
| Greedy 3 | (9/11,6/11), (17/22,15/22), (7/11,7/11), (15/22,1/2) |
| Alternative 1 | (3/7,0), (6/7,0), (6/7,3/7), (3/7,3/7) |
| Alternative 2 | (3/14,0), (3/7,0), (3/7,3/14), (3/14,3/14) |
| Alternative 3 | (30/49,3/7), (39/49,3/7), (39/49,30/49), (30/49,30/49) |

## 2. Highest fraction over all triangle shapes: equilateral loses

Use the isosceles triangle with vertices \((-15/8,0),(15/8,0),(0,450/161)\). Its area is \(3375/644\); the disk of radius 1 centered at \(O=(0,1)\) is its incircle, since the oblique edge slope has magnitude \(240/161\) and \(\sqrt{161^2+240^2}=289\). There are two more disks, each radius \(9/25\), at \(C_\pm=(\pm6/5,9/25)\). Indeed the erosion by a disk radius \(r\) is the triangle homothetic about \(O\) by \(1-r\) (all three supports are one unit from \(O\)). These centers are the two base vertices of the erosion by \(9/25\). Each satisfies \(\|C_\pm-O\|=34/25\), and \(\|C_+-C_-\|=12/5>18/25\). Thus the disk-area fractions, after suppressing a common \(\pi\), are \(454664/2109375\) for the incircle plus one disk and \(506828/2109375\) for all three. They happen also to be greedy: the furthest allowed vertex from \(O\) is at distance \(17/8\), so after the incircle no radius can exceed \((17/8-1)/(17/8+1)=9/25\), and both candidates fit.

By contrast, the best respective fractions in **any** equilateral host are \(10/(27\sqrt3)\) and \(11/(27\sqrt3)\) times \(\pi\); these are upper bounds for arbitrary packs, not only greedy. Indeed normalize the inradius to 1. Its area is \(3\sqrt3\). The exact equilateral arbitrary \(p\ge1\) result for two and three disks from the separate [radius-sum proof](malfatti-greedy-radius-sum.md) gives the maximal squared-radius sum for \(m=2,3\) as
\[
 \max\{1+(m-1)/9,\; m(\sqrt3/(1+\sqrt3))^2\}=1+(m-1)/9.
\]
For a standalone summary of the bound: sort radius slacks \(x\le y\le z\) and use \((2-x-y)^2\le4(x^2+xy+y^2)\), from exact maximal distance between the vertices of \(xT,yT\). For \(x\le a=1/(1+\sqrt3)\) this forces \(y\ge[-x-2+\sqrt{16-8x-8x^2}]/3\), a strictly concave lower bound; the corresponding upper bound on the squared radii is convex in \(x\) and maximal at \(0,a\). For \(x\ge a\) all radii are at most \(1-a\). The endpoint comparison holds since \(2(1-a)^2<1\) and \(3(1-a)^2=9/(4+2\sqrt3)<11/9\). The greedy optimum in an equilateral triangular host is also known from Ninjbat's summary of the two- and three-disk results; the optimization over triangle shape is different.

The strict comparisons certify exactly:
\[
 454664\cdot27\cdot19=233242632>232031250=2109375\cdot10\cdot11,\quad \sqrt3>19/11;
\]
\[
 506828\cdot27\cdot12=164212272>162421875=2109375\cdot11\cdot7,\quad \sqrt3>12/7.
\]
This refutes the equilateral part even under the interpretation requiring the *least-area* enclosing triangle for a chosen layout: our layout has an enclosing triangle of the stated area, so taking a least-area enclosing triangle can only increase its utilized fraction. It does not locate the global maximizer for three disks or disprove potential greedy optimality in a non-equilateral best host.

### Priority

* The live official Stack Exchange API independently checked by the root at 19:56 UTC, Nov. 28, 2026 showed zero posted answers and zero comments on MO402411. The canonical primary thread explicitly distinguishes three regular polygon pieces from the optional shape optimization for circular pieces. The reversed regular-polygon-container question is not its main claim.
* The linked [MO380035](https://mathoverflow.net/questions/380035/on-cutting-disks-from-planar-regions) distinguishes disks in a general region and says the author's blog gives some failures for square/triangle cuts of unspecified general hosts. Its posted explicit counterexamples concern convex hulls of disks and not three squares in a triangular host. Targeted exact-title, variant, exact subject/author, Left To Solve, and This is a scoped prior screen.
* Ordinary Malfatti squares, e.g. [van Lamoen–Yiu 2008](https://forumgeom.fau.edu/FG2008volume8/FG200806.pdf), concern a different tangency/configuration problem. [Friedman's squares in triangles](https://erich-friedman.github.io/packing/squRtri/) concerns total side length in a fixed equilateral host. [Ninjbat 2016](https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/16-47/) treats the two- and three-disk area optimization inside each individual prescribed triangular host and explicitly formulates other radius/area questions; this is neither a counterexample with square pieces nor optimization over host shape.

### Exact best shape for two disks (supplement)

The two-disk part can be sharpened to the global optimum. Let \(\alpha\in(0,\pi/6]\) be a smallest half-angle. Inradius-one area equals the semiperimeter, which, by summing the six tangent lengths in boundary pairs, is \(\sum_i\cot(\alpha_i)\). Keeping \(\alpha\) fixed, the remaining two half-angles sum to \(\pi/2-\alpha\); their cotangents have minimal sum when both are equal (strict convexity of cotangent on \((0,\pi/2)\)). The isosceles minimizer is feasible since both these angles are \(\ge\alpha\).

The best two-disk numerator is the greedy one for any triangle, by Ninjbat's §3 Theorems 4–5 (greedy majorizes for both the one- and two-disk Problems 2, hence optimizes Problem 1) or the cited Andreatta–Bezdek–Boroński result. After the incircle the other radius is \((1-\sin\alpha)/(1+\sin\alpha)\): the erosion formula gives the corresponding max distance to a vertex of the eroded triangle, and the farthest original incenter-to-vertex distance is \(\csc\alpha\). The numerator therefore only depends on \(\alpha\). Put \(x=\sin\alpha\). For the minimizing isosceles shape, the area is
\[
 \cot\alpha+2\cot\!\left(\frac{\pi/2-\alpha}{2}\right).
\]
**Care: this is not \(2\cot\alpha+\tan 2\alpha\)**, which belonged to the example with *two* equal smallest angles in §2. Using \(\cot((\pi/2-\alpha)/2)=(1+x)/\sqrt{1-x^2}\), the minimizing area is \((1+x)^2/[x\sqrt{1-x^2}]\), and the actual objective without \(\pi\) is consequently
\[
 f(x)=\frac{2x(1+x^2)\sqrt{1-x^2}}{(1+x)^4},
 \qquad 0<x\le \tfrac12.
\]
Its logarithmic derivative is \(1/x+2x/(1+x^2)-x/(1-x^2)-4/(1+x)\). The sign is the sign of \(1-4x+5x^2-4x^3\), obtained after multiplying by the positive factor \(x(1-x^2)(1+x^2)\). This cubic is strictly decreasing because its derivative \(-4+10x-12x^2\) is negative for every real \(x\) (negative discriminant and leading coefficient). It is positive at zero and negative at \(x=1/2\). Thus the exact maximizer has a uniquely smallest apex angle \(2\arcsin x_*\), with the other two angles equal, where \(x_*\) is the unique root of that cubic in \((0,1/2)\). Here \(x_*\approx0.3709721\), the smallest angle is about \(43.5512^\circ\), and the optimal fraction is \(\pi f(x_*)\approx0.69703285\), unique up to similarity of the triangular host. No arbitrary-count shape optimum is claimed.
