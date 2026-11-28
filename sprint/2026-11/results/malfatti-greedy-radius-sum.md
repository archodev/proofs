# Three disks already disprove the greedy maximum-circumference conjecture

Status: exact counterexample to Uuganbaatar Ninjbat, *On Malfatti's Marble Problem*, Arnold Math. J. (2016), §3 Conjecture 2, https://doi.org/10.1007/s40598-016-0047-5 (open primary HTML https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/16-47/), and exact independent re-posing https://mathoverflow.net/questions/456324/another-variant-of-the-malfatti-problem. Same result, not two counts. We also determine the optimum and the unique maximizing configuration for three disks in the equilateral triangle. This is **sum of radii/perimeters**, not sum of squared radii/areas (the latter is known to be greedy for three).

## The result

In an equilateral triangle of inradius \(R>0\), the greedy three-disk sum of radii is exactly \(5R/3\) under every tie choice. The true optimum is
\[
  \frac{3\sqrt3}{1+\sqrt3}R > \frac53 R.
\]
Up to relabeling, the optimum is uniquely the three mutually tangent equal corner disks, i.e. the classical equilateral Malfatti configuration. Multiplication by \(2\pi\) converts both quantities into sums of circumferences.

## Exact proof and replay coordinates

Scale \(R=1\). Center the triangle \(T\) at the origin and use vertices
\[
  v_0=(2,0),\quad v_1=(-1,\sqrt3),\quad v_2=(-1,-\sqrt3).
\]
Each supporting edge is distance one from the origin. A disk of radius \(r_i=1-s_i\in[0,1]\) is inside \(T\) exactly when its center lies in \(s_iT\), from the three inward-shifted edge inequalities.

Greedy starts with the unique unit incircle. The norm of any center in \(sT\) is at most \(2s\), so compatibility with that circle requires \(2s\ge 2-s\), or \(r\le1/3\). At \(s=2/3\), the bound is attained at the three distinct eroded vertices \(2v_i/3\), and they are pairwise distance \(4\sqrt3/3 >2/3\). Hence after any choice of the second disk there is a third of radius \(1/3\). The radii for every greedy run are \(1,1/3,1/3\).

For a general pair with slack parameters \(s,t\), the maximum squared distance between centers in \(sT,tT\) is
\[
 M(s,t)=4(s^2+st+t^2),
\]
since the squared norm is separately convex, so the pairwise maximum is attained at vertices; \(|v_i|^2=4\) and \(v_i\cdot v_j=-2\) for distinct indices. The same-vertex value is \(4(s-t)^2\), strictly smaller for \(s,t>0\). Consequently feasibility for three given slacks is equivalent to all three inequalities
\[
 (2-s_i-s_j)^2\le4(s_i^2+s_i s_j+s_j^2).
\]
Necessity comes from the pair maximum; sufficiency holds because assigning three distinct vertices simultaneously attains all three pairwise maxima.

Sort the slacks \(0\le x\le y\le z\le1\). The inequality gets weaker when either slack increases: the left square is of a nonnegative decreasing expression, and the right is nondecreasing. Thus it is enough to impose the inequality for \(x,y\), and minimizing slack sum chooses \(z=y\). Put \(a=(1+\sqrt3)^{-1}\), the equal-slack pair threshold. For \(x\ge a\), the sum is at least \(3a\), with equality only if all three equal \(a\). For \(0\le x\le a\), the smallest feasible \(y\ge x\) is the positive root
\[
 y(x)=\frac{-x-2+\sqrt{16-8x-8x^2}}3.
\]
(The pair inequality at \(y=x\) fails for \(x<a\); the root is in \([x,1]\).) The corresponding slack sum
\[
 F(x)=\frac{x-4+2\sqrt{16-8x-8x^2}}3
\]
is strictly concave on \([0,a]\): its radical is the composition of an increasing concave square root with a strictly concave positive quadratic. It attains its minimum at an endpoint. Here \(F(0)=4/3>3a=F(a)\), because \(1+\sqrt3>9/4\). This proves the optimum and that its radii are all \(1-a\). In this equality case every pair must attain the center-distance maximum. The squared norm is strictly convex in either center, so a maximizer cannot be a nonvertex in either triangle. The centers must therefore be the three distinct vertices \(av_i\). They are pairwise tangent with distance \(2\sqrt3a=2(1-a)\).

In particular the strict refutation already follows from two pictured packings: greedy centers \(0,2v_0/3,2v_1/3\), versus equal-corner centers \(av_0,av_1,av_2\). No numerical inference or tie handling is needed.

## Robustness

The counterexample also holds for an open neighborhood of equilateral triangle shapes, including scalene triangles. Normalize the inradius to one and center the incenter. The erosion is \(sT\) for any triangle in this normalization. Let \(D\) be the maximum of the three vertex distances from the incenter, and let \(L\) be the shortest side. After the incircle no remaining disk has radius more than \((D-1)/(D+1)\), since \(1+r\le D(1-r)\). On the other hand three equal disks of radius \(L/(L+2)\) fit at three corresponding eroded corners, since their minimum center distance is then \(2L/(L+2)\). Therefore the open sufficient condition
\[
  3\frac{L}{L+2}>1+2\frac{D-1}{D+1}
\]
implies failure for every greedy tie choice; it holds strictly at \(D=2,L=2\sqrt3\). The proof does not claim the exact non-equilateral optimum.

## Priority and scope separation

* Ninjbat's 2016 primary source §3 gives the tangential-polygon two-disk case, explicitly states that transferring its three-disk area analysis to sum of radii leaves arrangements 6 and 9, and labels the all-number greedy maximum-radius-sum claim Conjecture 2. Arrangement 6 is the Mutually-tangent Malfatti arrangement in Figure 8. The 12-sided counterexample later in that section is for a tangential regular polygon, not an equilateral triangle. Conjecture 3 is a different radius-distribution claim.
* The classical Malfatti configuration (including equal corner circles in an equilateral triangle) is prior and not claimed as newly constructed. Its provable strict win on the sum-of-radii objective and the exact unrestricted equilateral optimum are the claims here. The optimum-area three-disk result of Zalgaller–Los and Ninjbat, including the known equilateral special proof, is not a conflicting result: it maximizes the sum of squared radii.
* Full primary Enkhbat–Davaadulam 2019, https://mathizv.isu.ru/en/article/file?id=1303, §2 pp. 142–143, only claims a relation between sum-of-radii optima and stationary points of the different sum-of-squares objective (and conversely), **not coincident global optima**, and contains neither an equilateral example nor any greedy claim. Its Russian abstract's language of equivalence is looser than the full English Theorem 2. See DOI https://doi.org/10.26516/1997-7670.2019.28.138.
* The 2024 paper https://www.mdpi.com/2227-7390/12/17/2733 discusses three disks and greedy in traditional area context. The distinct question https://mathoverflow.net/questions/402411/a-variant-of-the-malfatti-problem principally concerns total **area** of three regular polygons inside an arbitrary triangle and is not answered here.
* A 2008 JMM preliminary abstract by Bezdek, Boroński, Brown, Carrigan and Noble, https://jointmathematicsmeetings.org/meetings/national/jmm-archive/2110_abstracts/1046-52-1395.pdf, notes their method for area could be used on the analogous perimeter question, but gives no solution, comparison, or perimeter counterexample. The later full 2011 area paper is a distinct objective.
* Targeted exact title/statement, author-citation, equilateral/radii/greedy and MathOverflow/Left To Solve searches, plus This is a scoped literature screen, not an exhaustive claim about every source.

## Same proof for all convex powers, and for regular simplices (supplement, supplementary)

In the equilateral triangle, for every real \(p\ge1\), the unrestricted maximum of \(\sum r_i^p\) over three disks (with \(R=1\)) is
\[
 \max\left\{\,1+2(1/3)^p,\;3b^p\,\right\},\qquad
 b=\frac{\sqrt3}{1+\sqrt3}.
\]
For \(x\in[0,a]\), \(y(x)\) is strictly concave; \(1-y(x)\) is strictly convex with positive values. Applying the increasing convex map \(t\mapsto t^p\) preserves strict convexity there. The objective \((1-x)^p+2(1-y(x))^p\) is strictly convex and its maximum is at an endpoint. For \(x\ge a\), all radii are \(\le b\). The maximizing configurations (up to symmetries and labels) are just the greedy configuration or the equal-corner configuration, according to which expression maximizes; both occur at the unique tie. Indeed \(b^{-p}+2(3b)^{-p}-3\) is strictly convex in \(p\), is zero at \(0\), negative at 1 by the proved radius-sum inequality, and positive at 2 since \(11/9>9/(4+2\sqrt3)\). Hence exactly one zero \(p_c\in(1,2)\), approximately \(1.9460311\), with the equal trio optimal for \(1\le p<p_c\) and greedy optimal for \(p>p_c\). The area case \(p=2\) was known.

More generally let \(T_d\) be a regular \(d\)-simplex of inradius \(R=1\), \(d\ge2\), and pack \(2\le m\le d+1\) balls. Put \(L=\sqrt{2d(d+1)}\), \(g=(d-1)/(d+1)\), and \(b=L/(L+2)\). Then for every \(p\ge1\), the exact maximum is
\[
  \max\{1+(m-1)g^p,\;mb^p\}.
\]
The centered vertex vectors have norm \(d\) and pair dot \(-d\). Their multiples show that the squared maximum pair distance between \(sT_d\) and \(tT_d\) is \(d^2(s^2+t^2)+2dst\), at distinct corners; the same pairwise feasibility equivalence holds for \(m\le d+1\) by assigning distinct corners. Sort slacks; only the smallest pair \(x,y\) matters and maximizing a strictly increasing objective in all radii chooses all other slacks equal to \(y\). For \(0\le x\le a=2/(L+2)\), the minimal feasible second slack is
\[
 y(x) =\frac{-2-Bx+\sqrt{(2+Bx)^2+A(4-4x-Ax^2)}}{A},
 \qquad A=d^2-1,\quad B=d-1.
\]
This solves \(A(x^2+y^2)+2Bxy+4(x+y)-4=0\). The radicand is positive here and strictly concave, as the quadratic term is \(B^2-A^2<0\). Thus the same strict convexity reduces the radius-power objective to the two endpoints \(x=0,a\); \(x>a\) cannot improve. At \(x=0\), \(y=2/(d+1)\); at \(x=a\), \(y=a\). For the greedy interpretation, the maximal distance to the center within \(sT_d\) is \(ds\). This bounds each post-incircle radius by \(g\), achieved at every eroded vertex, and distinct ones have separation \(2L/(d+1)>2g\), so ties do not matter for any admitted \(m\).

In particular at \(p=1\), the equal layout strictly beats greedy exactly if \(m(L-d+1)>L+2\). For \(m=3\) this holds precisely at integer dimensions \(2\le d\le13\), from \(2L>3d-1\); for all \(4\le m\le d+1\) it holds from \(3L>4d-2\). The result makes no claim about \(m>d+1\), where the simultaneous corner certificate is unavailable.
