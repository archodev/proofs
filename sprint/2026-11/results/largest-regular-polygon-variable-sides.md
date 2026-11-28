# Largest regular polygons when the number of sides is not prescribed

**Checkpoint entry 408 covers the noncircular nonattainment witness (Question 1).** The finite polygon bound included below is supplementary and overlaps with [the earlier exact side-count classification](regular-in-triangle-side-counts.md), entry 327.

Primary source: R. Nandakumar, [MathOverflow 342037, Q1–2](https://mathoverflow.net/questions/342037/to-find-the-largest-regular-n-gon-contained-in-a-given-convex-region), 2019. Q1 asks for the optimal side count across all regular inscribed polygons; Q2 asks whether arbitrarily large side counts can occur as optima in triangular hosts, and whether a triangle's incircle can beat all finite regular polygons. Results:

* Some **noncircular** compact convex hosts have no finite maximizing side count (exact example below).
* Every \(m\)-sided convex polygonal host has an optimum, and every maximizing side count is \(<24\cdot16^{m-1}\). In a triangle the cutoff may be written \(n<6000\). In every polygonal host some finite regular polygon has strictly greater area than a largest inscribed disk. Thus the proposed arbitrary-\(n\) universality for triangular hosts is false. The least possible universal cutoff and full classification of attainable smaller \(n\) are not asserted by this first proof.
* Together with known exact fixed-side-count containment algorithms, the bound gives a finite exact optimizer for every polygonal host.

## Noncircular host with no finite optimum

Let \(B\) be the unit disk centered at the origin, \(p=(13/12,0)\), and \(K=\operatorname{conv}(B\cup\{p\})\). This is compact convex and not a disk. Its largest inscribed disk is the unit one, because the vertical width is 2. If \(z\in K\setminus B\), let \(u=z/\|z\|\); the support of \(K\) in direction \(u\) is \(\max(1,(13/12)u_x)\). Since \(u\cdot z>1\), one has \(u_x>12/13\) and \(z_x>12/13\). Also \(\|z\|\le13/12\) by convexity of that covering disk, while \(u_x>12/13\) gives \(|u_y|<5/13\). Multiplying \(|u_y|\) by \(\|z\|\) bounds the ordinate, so
\[
 12/13<z_x\le13/12,\qquad |z_y|\le\sqrt{(13/12)^2-1}=5/12.
\]
This rectangle has diameter \(<1\), since \((25/156)^2+(5/6)^2<1\). Thus any two points of \(K\setminus B\) are less than one unit apart.

An inscribed regular \(n\)-gon of circumradius \(R>1\), center \(c\), must have at least \(\lfloor n/2\rfloor\) vertices outside \(B\). If \(c=0\) it has all \(n\); otherwise the defining inequality for a vertex \(c+Ru\) to belong to \(B\) is \(c\cdot u\le(1-R^2-|c|^2)/(2R)<0\), a closed arc of angular width strictly less than \(\pi\), or empty. Such an arc contains at most \(\lceil n/2\rceil\) regular vertex directions. On the other hand, since the outside points have pairwise distance \(<1<R\), their pairwise smaller angular separations are \(<\pi/3\). Center the angular coordinate at one of them; the others lie in \((-\pi/3,\pi/3)\). The difference between the extreme coordinates then measures their smaller angular separation (being \(<2\pi/3\)), so the full set lies in an arc of width \(<\pi/3\). This contains at most \(\lceil n/6\rceil\) regular vertices. For every \(n\ge4\), this is strictly less than \(\lfloor n/2\rfloor\), a contradiction.

Thus for \(n\ge4\) the exact maximum is \(A(n)=\frac n2\sin(2\pi/n)\): \(R\le1\) and centered unit-circumradius regular polygons attain it inside \(B\). This is strictly increasing to \(\pi\) (sinc strictly decreases on \((0,\pi/2]\)). For \(n=3\), averaging the squared vertex norms gives \(\|c\|^2+R^2\le (13/12)^2\). Thus \(A(3)\le(3\sqrt3/4)(13/12)^2<2=A(4)\). No finite count attains the supremum, and the limiting disk has a natural interpretation as \(n=\infty\).

## Explicit finite uniform cutoff for every polygonal host

Let \(C\) be a compact convex \(m\)-gon with positive area, and let \(r>0\) be its largest inscribed disk radius, centered at \(o\). Let the outward normal angles be \(\phi_1,\ldots,\phi_m\), and set \(\beta_j=(\phi_j-\phi_1)/(2\pi)\). Put \(s=16\) and pigeonhole the \(16^{m-1}+1\) points of the torus with coordinates \((6k\beta_2,\ldots,6k\beta_m)\) modulo one, for \(k=0,\ldots,16^{m-1}\), into the \(16^{m-1}\) boxes of side length \(1/16\). A difference \(q\) of two colliding indices satisfies \(1\le q\le16^{m-1}\) and \(\operatorname{dist}(6q\beta_j,\mathbb Z)\le1/16\) for all \(j\). Let \(N=6q\), \(x=\pi/N\). Orient a regular \(N\)-gon centered at \(o\) so that \(\phi_1\) points at an edge midpoint (neighboring vertex angles \(\phi_1\pm x\)). Every other normal is within \(2x/16\) of such an edge-midpoint direction, so its distance to the nearest polygon vertex direction is at least \(7x/8\).

Give this \(N\)-gon circumradius \(R=r/\cos(7x/8)\). Its support above \(o\) in each host normal direction is at most \(R\cos(7x/8)=r\), so it lies in every host supporting half-plane. Its area relative to \(\pi r^2\) is
\[
 \frac{\sin(2x)/(2x)}{\cos^2(7x/8)}>1+x^2/24.
\]
For exact constants, use \(\sin(2x)/(2x)\ge1-\tfrac23x^2\) and \(\cos^2(ax)\le1-a^2x^2+\tfrac13 a^4x^4\) with \(a=7/8\); these follow from the elementary Taylor bounds on sine/cosine. Since \(x^2\le\pi^2/36<5/18\), the difference of the numerator and denominator is
\[
 \ge x^2\left(\frac{19}{192}-\frac{12005}{221184}\right)
 =x^2\,\frac{9883}{221184}>x^2/24.
\]
The denominator is positive and at most 1, yielding the ratio inequality.

Conversely an arbitrary inscribed regular \(k\)-gon has inradius \(R_k\cos(\pi/k)\le r\), hence relative area at most \(\tan y/y\), with \(y=\pi/k\). For \(k\ge6\), \(y^2\le 1/3\), so
\[
 \tan y/y\le 1/\cos y\le (1-y^2/2)^{-1}\le1+\tfrac35y^2.
\]
If \(k\ge4(6\cdot16^{m-1})\ge4N\), its excess is at most \(3x^2/80<x^2/24\), so it cannot maximize. When \(m=3\), \(N\le1536\), and \(6000^2>(72/5)\cdot1536^2\), giving the slightly sharper simple cutoff \(k<6000\). For each of the finitely many remaining \(k\), the maximum exists by compactness (a regular template's translation, scale and angle may be taken in a compact feasible region). Thus a best finite count exists for every polygonal host. The same inradius bound shows that for any compact convex host the sequence of fixed-\(n\) optimum areas tends to \(\pi r^2\), squeezed between the centered inscribed unit-radius regular polygons in an inball and the corresponding tangent upper bound.

## Exact computational meaning and prior

For rational or real algebraic polygon data and any fixed \(k\), an exact simple solver is to use center \(c\in\mathbb R^2\) and multiply the unit-circumradius reference template by \(aI+bJ\), where \(J\) is a right-angle rotation. The \(mk\) containment inequalities on its vertices are all linear in the four real variables \((c,a,b)\). The feasible polytope is bounded: \(c\) is an average of the represented vertices and the distance of two fixed distinct template vertices bounds scale in the bounded host. Since a small positive-scale polygon fits, the maximum is positive; the convex function \(a^2+b^2\) attains a maximum at a polytope vertex. Enumerating four independent active inequalities and checking all remaining inequalities is an exact finite method over real algebraic numbers. Combining with the new finite cutoff answers the unbounded-\(k\) search. For triangles the fixed-\(n\) solver can instead try the three flush edge orientations, a known result.

If the literal first question of Q2 is asking to decide whether a *specified* \(k\) can be optimal, there is also an exact finite decision algorithm (not an explicit list). For a triangle normalize vertices to \((0,0),(1,0),(s,t)\), \(t>0\). For every \(3\le j<6000\), use the four similarity variables above and three oriented determinant inequalities for each of its \(j\) vertices to express containment. Asking for a triangle and one feasible \(k\)-gon whose area dominates every feasible \(j\)-gon for every \(j\) in the finite list is a real algebraic formula. The side-count coefficients \(\frac{j}{2}\sin(2\pi/j)\) are algebraic. Real quantifier elimination therefore decides it, and strict dominance for \(j\ne k\) decides unique maximizing side count. Algebraic constants are explicitly available as roots of unity. This is not claimed practical.

Priority: the reviewers checked official live Stack Exchange; sole answer by Joseph O'Rourke discusses Q3 local maxima and earlier fixed \(n=3,4\) algorithms, not Q1–2; zero comments in the live endpoint. [McAsey–Mou, *Calabi triangles for regular polygons* (2015), §7](https://ijgeometry.com/wp-content/uploads/2015/10/2.pdf) gives exact fixed-\(n\) triangular placement and a flush-side theorem already credited to Post/Sullivan, not simultaneous comparison over side counts. [Agarwal–Amenta–Sharir, *Largest Placement of One Convex Polygon inside Another* (1998)](https://escholarship.org/uc/item/6fz149cx) already solved prescribed-template containment with the substantially faster algorithm and same 4D convex-vertex principle, so the fixed-template step is not new. The novelty proposition here is the cross-count existence/cutoff, finite side-count optimizer, and noncircular nonattainment witness. Exact public title/ID and normal-angle/finite-side-count search plus The prior local-maximum counterexample is not counted.
