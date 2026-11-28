# Unique Hausdorff-nearest filled ellipse for every planar convex body

**Source:** [Original problem](https://mathoverflow.net/questions/438626/the-closest-ellipse-to-a-given-triangle).

**Status: complete for the main ellipse question, under the stated filled-set convention.** Every compact convex planar set with nonempty interior has a unique nearest filled ellipse in Hausdorff distance. For a triangle, the optimizer is obtained from a finite algebraic construction below. The separate ordinary nearest-circle problem is exact prior, but the closest circle never has the same area as the triangle, with a sharp ratio given at the end. The same-area ellipse part of the optional follow-up is not established here.

Primary: R. Nandakumar, MathOverflow 438626, https://mathoverflow.net/questions/438626/the-closest-ellipse-to-a-given-triangle (Jan. 2023, edited Apr. 2025), asks how to find and characterize the minimizing ellipse and whether it is unique. The thread has no answer as accessed 2026-11-28; comments suggest the independently posed circle case. The Hausdorff definition is standard; use the triangle as a compact convex body and ellipse as its filled counterpart. Boundary-only Hausdorff distance is a different problem.

Priority screen: I. Ginchev, *The Hausdorff Nearest Circle to a Triangle*, Z. Anal. Anwend. 13 (1994), 711–723, https://ems.press/content/serial-article-files/34784, Theorems 1 and 4 and Remark 2, proves the circle problem exactly and gives radius and error. I. Ginchev and A. Hoffmann, *The Hausdorff Nearest Circle to a Convex Compact Set in the Plane*, 1998, DOI 10.4171/ZAA/834, https://ems.press/journals/zaa/articles/11156, develops the four-point circular alternation case. Ginchev 1994 briefly mentions Lessak's existence of some ellipse giving distance at most diameter/4, not existence/uniqueness of the optimizing nondegenerate ellipse or its six-contact theorem. Searches combining closest/Hausdorff-nearest ellipse, triangle, support function, alternation, varisolvent, Ginchev, and Nandakumar found no exact ellipse theorem. Other located ellipse work treats area of symmetric difference or fixed area, a different objective. General alternation methods are established; the specific proof here is elementary and makes no assumption about exact precedent beyond this screen.

## 1. Existence away from degeneracy

For a compact convex set \(K\subset\mathbb R^2\) with interior, write \(w=\min_{|u|=1}(h_K(u)+h_K(-u))>0\), its minimum width, and \(\eta=w/2\). Every segment (including a point) has Hausdorff distance at least \(\eta\): use the two directions perpendicular to its line, where its two support values sum to zero, whereas those of \(K\) sum to at least \(w\). This uses the standard compact-convex support formula \(d_H(K,L)=\|h_K-h_L\|_\infty\) on the unit circle, immediate from the two inclusions after adding the radius-\(r\) disk.

Choose coordinates placing \(K\) between \(y=-\eta\) and \(y=\eta\), touching both lines. Its orthogonal projection \(S\) to \(y=0\) is a segment and has **strict** directed distance to \(K\) smaller than \(\eta\). Indeed for any \(q\in S\) choose \(p\in K\) vertically above or below it. If \(|p-q|<\eta\) this is immediate. If equality, take \(p'\) on the opposite width line. The initial derivative of squared distance to \(q\) when moving from \(p\) toward \(p'\) is \(2(p-q)\cdot(p'-p)<0\). Compactness then gives uniform strict slack on \(S\).

Extend both ends slightly to \(S'\), preserving the strict directed bound to \(K\). Give \(S'\), as a diametral axis, a sufficiently small positive perpendicular semiaxis to form \(E\). It still has strict directed distance to \(K\) because every point of \(E\) is within its minor semiaxis of \(S'\). Conversely, every \(p\in K\) projects to an interior point of \(S'\), and thus to an interior point of \(E\). If its projected distance is \(\eta\), move the projected point slightly toward \(p\) within \(E\); if the projected distance is less than \(\eta\), no move is needed. Compactness yields \(d_H(K,E)<\eta\). Therefore no degenerate ellipse can be optimal.

Write \(E=E(c,Q)=c+Q^{1/2}B\), \(Q\) positive semidefinite and \(B\) the unit disk. On a bounded Hausdorff sublevel, all \(E\) lie in a fixed compact disk, their centers are bounded (centers belong to \(E\)), and their largest semiaxes are bounded (opposite endpoints belong to that disk). The parameters live in a compact set and \(h_E(u)=c\cdot u+\sqrt{u^TQ u}\) is continuous uniformly in \(u\). The minimum is attained; the strict segment comparison makes its \(Q\) positive definite.

## 2. Tangent flexibility and the six-alternation criterion

At a positive definite ellipse, put \(A=Q^{1/2}\) and parametrize its outward normal by
\[
u=\frac{A^{-1}z}{|A^{-1}z|},\qquad z=(\cos\theta,\sin\theta).
\]
This orientation-preserving circle diffeomorphism follows by normalizing the invertible orientation-preserving linear map \(A^{-1}\). For the perturbation \((c,Q)\mapsto(c+\epsilon \dot c,Q+\epsilon \dot Q)\), differentiation of the support function gives
\[
\dot h(u)=\frac{\dot c\cdot A^{-1}z+\frac12 z^T A^{-1}\dot Q A^{-1}z}{|A^{-1}z|}.
\]
The numerator ranges over all real trigonometric polynomials of degree at most two: the two linear modes and arbitrary constant/cosine/sine modes of frequency 2. Shape remains positive definite for all sufficiently small perturbations, and the first-order expansion is uniform.

Suppose \(\delta=d_H(K,E)>0\), \(r=h_K-h_E\), and \(A_\pm=\{u:r(u)=\pm\delta\}\). A minimizer must have six distinct normals in cyclic order with alternating \(+\delta,-\delta\). Otherwise, if one active sign is missing a constant polynomial works; if both occur, the complementary gaps whose endpoints have opposite active signs number two or four. To see this, the two closed active sets have positive angular separation, so there are finitely many opposite-sign gaps; merely same-sign active clusters can be collected into a single sign run. Each run ends at such a gap, giving an even count, and six or more gaps give six alternating active points. Choose one angle \(\theta_j\) in each sign-switch gap in the \(z\) coordinate. The product \(\prod_j\sin((\theta-\theta_j)/2)\), with overall sign chosen appropriately, is a periodic trig polynomial of degree at most two, strictly positive on \(A_+\) and negative on \(A_-\). Use it as the tangent variation above. By continuity and compactness, in neighborhoods of the active sets the variation has the required sign with magnitude uniformly bounded below, and the residual retains its own sign. Outside these neighborhoods the residual is uniformly below \(\delta\) in absolute value. Hence a small positive \(\epsilon\) strictly improves the norm, contradiction.

## 3. Why six alternating contacts certify the unique optimizer

Two distinct positive definite ellipses have at most four agreements of their support functions **counting multiplicities**. To prove directly, use \(A=Q_1^{1/2}\), \(m=|A^{-1}z|\), and the normal coordinate above. Define
\[
P(z)=\left(1+(c_1-c_2)\cdot A^{-1}z\right)^2-z^T A^{-1}Q_2 A^{-1}z .
\]
This is a trigonometric polynomial of degree at most two. It is not identically zero: subtract its values at \(z,-z\) to deduce \(c_1=c_2\) if identically zero; then the quadratic form with matrix \(A^{-1}Q_2A^{-1}\) equals 1 on the unit circle, so \(Q_2=Q_1\). At any agreement \(h_1(u)=h_2(u)\), \(P=m^2(h_1-h_2)(h_1+h_2-2c_2\cdot u)\), and the last factor is \(2\sqrt{u^TQ_2 u}>0\). Thus the agreement multiplicity equals the local zero multiplicity of \(P\). Such a nonzero polynomial has at most four zeros counting multiplicities: after multiplication by \(e^{2i\theta}\), it is an ordinary polynomial of degree at most four in \(e^{i\theta}\).

Now suppose \(E_1\) has six cyclic alternating signed error contacts of magnitude \(\delta\), and \(E_2\) has norm at most \(\delta\). The six values of \(h_2-h_1\) have the alternating prescribed signs weakly. If all six are zero, these are six distinct zeros. Otherwise, between successive cyclic **nonzero** samples that are \(k\) steps apart in the six-sample list, the \(k-1\) skipped sample points are zeros. The two endpoint signs force total zero multiplicity to be congruent to \(k\bmod 2\) in that open arc; hence total multiplicity at least \(k\). This also applies if only one sample is nonzero, by using the whole period with the same endpoint and \(k=6\). Summation gives at least six zero multiplicities, impossible for distinct ellipses. This proves sufficiency and uniqueness. If \(\delta=0\), the body already is the identical ellipse. Thus every planar compact convex body with interior has a unique Hausdorff-nearest ellipse. A degenerate competitor could not be a minimizer by Section 1.

## 4. Triangle contact geometry and finite algebraic construction

Let \(T\) have vertices \(v_1,v_2,v_3\), outward unit side normals \(n_1,n_2,n_3\), and side support values \(b_i=h_T(n_i)\). Its optimal error \(\delta>0\). Each positive contact direction yields a point of \(T\) on the supporting line of \(E+\delta B\). The support point of \(E+\delta B\) is unique, so this point must be a single exposed vertex \(v_i\), and the contact lies strictly inside that vertex's normal cone. Since \(T\subset E+\delta B\), its unique nearest point \(q_i\in E\) is the ellipse support point and \(v_i=q_i+\delta u_i\). A vertex admits at most one such positive direction, since its nearest ellipse point is unique. Six alternation therefore forces every vertex to be at distance exactly \(\delta\) from \(E\).

At a negative contact \(u\), let \(q\) be the ellipse support point. Since \(E\subset T+\delta B\), its projection \(p\in T\) satisfies \(q=p+\delta u\), with \(p\) supporting \(T\) at \(u\). If \(p\) were a vertex, then \(d(p,E)=\delta\) and \(q\) is the unique nearest ellipse point to \(p\). That would give the opposite normal \(-u\) as another support direction of \(E\) at \(q\), impossible for positive width. Hence \(p\) is inside a side and \(u\) is one of the three side normals. Six alternation now forces every outward-shifted side line \(n_i\cdot x=b_i+\delta\) to support \(E\) from the correct inner half-plane.

These six conditions constitute a finite construction without searching over directions or checking all other directions:

**Among all \(r>0\) and positive definite ellipses \(F\) satisfying**
\[
 d(v_i,F)=r \quad(i=1,2,3),\qquad h_F(n_i)=b_i+r \quad(i=1,2,3),
\]
**take the largest \(r\). Its unique ellipse is the optimizer.** Indeed the optimizer qualifies. Any candidate \((F,r)\) has \(T\subset F+rB\), so the three nearest-point normals to the vertices give positive errors \(+r\) in their distinct vertex-cone interiors, and the three \(n_i\) give errors \(-r\). They alternate. If \(r\ge\delta\), comparing this candidate to the known optimizer (whose actual norm is at most \(r\)) gives the weak alternating support comparison of Section 3, forcing the same ellipse. Thus no \(r>\delta\) qualifies and there is exactly one winner. It is not asserted that a smaller qualifying \(r\) must also give actual Hausdorff error \(r\).

Here is a fixed-size semialgebraic recipe for exact computation. Normalize coordinates or keep their given algebraic values. Use \((c,Q,r)\) with \(Q\succ0,\ r>0\). For each side require
\[
s_i=b_i+r-c\cdot n_i>0,\qquad s_i^2=n_i^TQn_i.
\]
For each vertex use an auxiliary \(u_i\in\mathbb R^2\), \(z_i>0\), with
\[
u_i^Tu_i=1,\qquad z_i^2=u_i^TQu_i,\qquad
z_i(v_i-c-r u_i)=Qu_i.
\]
The latter equation exactly writes the support point as \(v_i-r u_i=c+Qu_i/z_i\), so this point is the unique closest one; conversely nearest-point normals produce these variables. Maximum \(r\) can be selected by real quantifier elimination, exact for algebraic input. In fact for each fixed \(c,r\), the side equations determine the three entries of \(Q\) by an invertible linear system: a nonzero homogeneous quadratic in two variables cannot vanish on three distinct unoriented side-normal directions. This leaves only \(c_x,c_y,r\) as main unknowns. This is a genuine finite tangency/equidistance recipe, not a rewrite of the original infinite support-norm minimization.

## 5. Separate same-area circle subquestion

The ordinary closest-circle problem must not be claimed as new, by Ginchev 1994 cited above. But the optional source asks whether the best circle can have area equal to the triangle. The answer is **no, its area is always strictly larger**. In fact its sharp minimum area ratio over triangles is given below.

Let \(a\) be longest side, \(\alpha\ge\beta\ge\gamma\) the angles, and \(s=\sin(\gamma/2)\in(0,1/2]\). Ginchev's Remark 2 gives closest radius \(a(1+s)/(4\sqrt{1-s^2})\). By the sine law, triangle area is
\[
\frac{a^2\sin\beta\sin\gamma}{2\sin\alpha}\le \frac12a^2\sin\gamma
\]
with equality precisely when the two longest sides tie. Hence the area ratio is bounded below by
\[
 F(s)=\frac{\pi(1+s)}{16 s(1-s)\sqrt{1-s^2}}.
\]
It is strictly above 1 throughout: \(16s(1-s)\sqrt{1-s^2}/(1+s)\le 16(3-2\sqrt2)<3<\pi\), since \(s(1-s)/(1+s)\) attains maximum \(3-2\sqrt2\) over this interval. More sharply,
\[
(\log F)'(s)=\frac{2s^2+2s-1}{s(1-s^2)}
\]
so the exact sharp factor is \(F((\sqrt3-1)/2)\), attained exactly at the isosceles shape with two equal longest sides and smallest angle \(2\arcsin((\sqrt3-1)/2)\). Focused searches for this separate comparison found no stated exact prior; because it is a short corollary of an explicit published radius, treat priority conservatively. It does not settle the same-area question for unrestricted ellipses.
