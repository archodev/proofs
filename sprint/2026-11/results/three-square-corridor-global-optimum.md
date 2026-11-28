# Exact three-square moving-sofa optimum

**Theorem (full scope).** Maxime Jaccon's [MathOverflow 518136](https://mathoverflow.net/questions/518136/how-much-area-can-three-squares-squeeze-around-a-corner) asks for the maximum total area of three congruent closed squares with pairwise disjoint interiors carried as a single rigid assembly around an equal-width right-angle corridor, allowing arbitrary relative square orientations and any continuous passage. The answer is
\[
 M_3=\frac{36+24\sqrt2}{49}.
\]
For unit squares the equivalent minimum corridor width is \(w_* = 7/(2+2\sqrt2)\). Jaccon already supplied the attaining symmetric staircase lower bound on \(M_3\); the new part is a global upper bound that includes independent relative tilts. All claims below are exact; numerical searches are not used in the proof. The latest canonical MO question and targeted title/topic searches revealed no earlier proof of the global optimum. It is distinct from Gerver's unrestricted-shape moving sofa and the source's two-square result.

## 1. Fixed-angle feasibility

Use the corridor \(\{x\le w,0\le y\le w\}\cup\{0\le x\le w,y\ge0\}\). In any oriented assembly let \(X\) be the maximum x-coordinate and \(Y\) the minimum y-coordinate. The canonical translation places these at \(w\) and \(0\), respectively. If any translation is admissible, the canonical one moves it right and down while maintaining the outer wall inequalities, so it cannot worsen avoidance of the forbidden open quadrant \(x<0,y>w\). Consequently fixed-angle feasibility is exactly
\[
 Q=\max_{z\ {\rm in\ assembly}}\min(X-z_x,z_y-Y)\le w.
\]
Canonical translations vary continuously with angle. If an angle interval is feasible and its endpoints also have the respective straight-leg strip fits, this supplies a continuous passage, by horizontal/vertical sliding at the ends.

## 2. Pair-separation lemma in a horizontal strip

For any two interior-disjoint unit squares fitting inside a common horizontal strip of width \(w\le3/2\), reduce their respective absolute orientations relative to horizontal modulo \(\pi/2\) to signed \(\alpha,\beta\in[-\pi/4,\pi/4]\). Put \(A=\cos|\alpha|+\sin|\alpha|\), \(B=\cos|\beta|+\sin|\beta|\), and \(e=\cos|\beta|\), \(f=\sin|\beta|\). Their vertical half-widths are \(A/2\), \(B/2\). If \(D_x,D_y\) are the center displacements, then
\[
 |D_x|+\frac A2+\frac B2+e\ \ge\ 3.
 \tag{1}
\]
This is an asymmetric lemma (the last summand refers to the second square); it also applies with the square labels swapped.

**Proof.** A separating axis is normal to an edge of at least one square. This standard polygon fact follows also from the difference-body criterion: the centers' displacement must not lie in the interior of the Minkowski sum of the two centrally symmetric squares about zero, and its facet normals are among those of the two squares. On such an axis \(n\) of unit length, with absolute components \(a,b\), the sum of half-widths is
\[
 T=\frac{1+C_\Delta}{2},\qquad C_\Delta=|\cos(\alpha-\beta)|+|\sin(\alpha-\beta)|.
\]
Therefore \(T\le a|D_x|+b|D_y|\). We have \(|D_y|\le w-(A+B)/2\le H=(3-A-B)/2\). If \(a=0\) separation would be impossible, since \(H\le1/2<T\). Thus to prove (1), it suffices to show
\[
 1+C_\Delta\ \ge\ (3-A-B)(a+b)+(3-2e)a.
 \tag{2}
\]
Indeed dividing by 2 gives \(T\ge H(a+b)+(3/2-e)a\); canceling \(bH\) gives \(|D_x|\ge H+3/2-e=3-(A+B)/2-e\).

If \(n\) is an axis of the second square, then \(a+b=B\), \(a\le e\). The right side of (2) is at most
\[
 (2-B)B+e(3-2e)\ \le\ 2.
\]
The first bound uses \(A\ge1\). For the second, \((B-1)^2=(1-e)(2-2f)\ge(1-e)(2e-1)=e(3-2e)-1\), since \(2B\le2\sqrt2<3\). The left side of (2) is at least 2.

If \(n\) is an axis of the first square, set \(P=|\alpha|\), \(R=|\beta|\), \(c=\cos P,s=\sin P\), so \(A=c+s\). Its right side is at most \((3-A-B)A+(3-2e)c\). The least possible \(C_\Delta\) given \(P,R\) is \(\cos|P-R|+\sin|P-R|\). Indeed if the angles have opposite signs, their sum \(P+R\) folds under \(\pi/2\) symmetry to \(\min(P+R,\pi/2-P-R)\), which is at least \(|P-R|\) since \(P,R\le\pi/4\); cosine plus sine increases on \([0,\pi/4]\). Thus use \(|P-R|\) in the left side.

Subtracting the asserted right bound from this left bound gives respectively
\[
\begin{cases}
1+A^2-6c-3s+4ce+2A f,& P\le R\le\pi/4,\\
1+A^2-6c-3s+(4c+2s)e+2s f,& 0\le R\le P.
\end{cases}
\]
Each is concave as a function of \(R\) on its specified interval: coefficients of \(\cos R,\sin R\) are nonnegative, and both functions are concave there. So check the endpoints. At \(R=P\), the first-square and second-square right bounds agree and the previous proof applies. At \(R=0\) the difference is \((A-1)^2+s\ge0\). At \(R=\pi/4\) the difference is
\[
 1+A^2-(6-3\sqrt2)c-(3-\sqrt2)s\ge 1+A^2-2(c+s)=(A-1)^2\ge0,
\]
since both coefficients subtracted are at most 2. This proves (2) and the lemma. \(\square\)

## 3. Every passage contains a bottleneck angle

Suppose a passage exists for \(w\le3/2\); larger widths are already greater than \(w_*\). Fix the assembly coordinate frame at any time when it lies wholly in the horizontal straight strip. In that frame each square contains an inscribed radius-\(1/2\) disk. Hence distinct center distances are at least 1, and all center y-coordinates differ by at most \(w-1\le1/2\). Order them in increasing x, which is unambiguous, since otherwise a distinct center pair would have distance at most \(1/2\). Each adjacent x gap is at least \(\sqrt3/2\). Thus from far left to far right the center displacement \(D\) satisfies \(D_x\ge\sqrt3\) and \(|D_y|\le1/2\).

Lift the instantaneous rotation relative to this initial frame to a continuous angle \(\theta\) starting at zero; a fixed reflection, if considered, is absorbed into the initial assembly. The far left and far right center projections on the world x-axis at any \(|\theta|\le\pi/4\) differ by at least
\[
 D_x\cos\theta-|D_y||\sin\theta|\ge(\sqrt3-1/2)/\sqrt2>1/2.
\]
But the whole assembly can be in the final vertical straight strip only when every center pair has x separation at most \(w-1\le1/2\), again because it contains the two radius-\(1/2\) disks. A genuine passage therefore has to contain angle \(+\pi/4\) or \(-\pi/4\) relative to the starting frame, regardless of winding or nonmonotonicity.

**Positive diagonal yaw.** Translate body coordinates so the middle square's center is \((0,0)\), and let its vertical half-width in the initial strip be \(V\). Let the right center be \((p,y_R)\) and its vertical half-width \(Z_R\), angle \(\beta_R\). Its normalized support after rotation in the world positive x direction is \(\cos|\beta_R|/\sqrt2\), since that direction in body coordinates is \((1,-1)/\sqrt2\). The initial strip gives \(|y_R|\le w-V-Z_R\); by (1),
\[
 X\ge (p-y_R+\cos|\beta_R|)/\sqrt2
   \ge \big(p+V+Z_R+\cos|\beta_R|-w\big)/\sqrt2
   \ge (3-w)/\sqrt2.
\]
Applying the same reasoning to the left outer square and the world negative y direction gives \(-Y\ge(3-w)/\sqrt2\): its body x-coordinate is negative and its relevant support is again \(\cos|\beta_L|/\sqrt2\), for the body diagonal \((-1,-1)\). The body point \((0,1/2)\) is inside the middle square's inscribed disk regardless of its tilt. After this rotation it is \((-1/(2\sqrt2),1/(2\sqrt2))\), so it witnesses
\[
 Q\ge(7/2-w)/\sqrt2.
\]

**Negative diagonal yaw.** Here body coordinates map to \(((x+y)/\sqrt2,(-x+y)/\sqrt2)\). Use the far right square for trial values of both \(X\) and \(Y\): support from its center in each of the pertinent world axis directions is \(\cos|\beta_R|/\sqrt2\ge1/2\). Use as witness the far left center shifted \(-1/2\) along the body x-axis, a point of its inscribed disk. The two terms that define \(Q\) at this point each are bounded below by
\[
 \frac{D_x-|D_y|+1/2+\cos|\beta_R|}{\sqrt2}
 \ \ge\ \sqrt{3/2}+1/2\ >\ 3/2.
\]
Thus this crossing is impossible at the widths considered. The positive crossing must be feasible, forcing \(w\ge(7/2-w)/\sqrt2\), or \(w\ge w_*\). This was proved without any relative-orientation restriction.

## 4. Attainment (source staircase with exact feasibility check)

Take three parallel unit squares with centers \((-1,\delta),(0,0),(1,\delta)\) and \(\delta=w_*-1\in[0,1/2]\). Rotate continuously through \(0\le\theta\le\pi/2\). The reflection symmetry of the assembly and the coordinate change \((x,y)\mapsto(-y,-x)\), which simply exchanges the terms of \(Q\), reduce to \(0\le\theta\le\pi/4\). Put \(c=\cos\theta,s=\sin\theta\). Then
\[
X=(c+s)/2+c-\delta s,\qquad -Y=(c+s)/2+\max(0,s-\delta c).
\]
Both terms \(X-z_x,z_y-Y\) increase with the body y-coordinate, so check only each square's top side. On the left top side the smaller term is \(z_y-Y\): at its right endpoint \(x=-1/2\) the difference of the two terms is \(X+Y-\delta c+(1+\delta)s\ge0\), and it is larger further left. Its maximum is \((1+\delta)c\) if \(s\le\delta c\) and \(c+s\) otherwise. On the right top side the smaller term is \(X-z_x\), as checked at \(x=1/2\) (the difference of the two terms is there \(X+Y-(1+\delta)c+\delta s\le0\) and it decreases further right), and its maximum is \(c+s\).

On the middle square top side, one term decreases and the other increases with body x. They cross inside that side: the x-coordinate is \(1/2-\delta s/(c+s)\) when \(s\le\delta c\) and \((1/2+\delta)(c-s)/(c+s)\) otherwise. The second is at most \(1/2\) since \(s/c\ge\delta\); both are nonnegative. Their common value is \(c+s-\delta s^2/(c+s)\le\sqrt2\) in the first regime, and in the second it is
\[
 \frac{1-\delta+3cs}{c+s}
 =\frac32(c+s)-\frac{1/2+\delta}{c+s}
 \le (5/2-\delta)/\sqrt2 .
\]
The last step uses monotonicity in \(c+s\le\sqrt2\). All bounds are at most \(w_*\), because the chosen \(\delta\) satisfies \(w_*=1+\delta=(5/2-\delta)/\sqrt2>\sqrt2\). At the entry \(\theta=0\) the vertical span is \(1+\delta\), and at the exit \(\theta=\pi/2\) the horizontal span is the same. Section 1 therefore gives a continuous collision-free passage at width \(w_*\), not just a sequence of discrete feasible positions. In a unit-width corridor the three unit squares are replaced by squares of side \(1/w_*\), so the area is \(3/w_*^2=(36+24\sqrt2)/49\). \(\square\)

## 5. Uniqueness of the optimal relative assembly

The pair lemma (1) is strict unless both squares' axes are aligned with the entering strip, i.e. \(\alpha=\beta=0\) modulo \(\pi/2\). To see strictness, in the second-square-axis proof the gap from its coarse bound to 2 is \((1-e)(3-2B)>0\) if \(\beta\ne0\). If \(\beta=0\) but \(\alpha\ne0\), the \(A\ge1\) replacement in that argument is strict. In the first-square-axis proof, the \(R=P\) endpoint inherits that strictness when \(P>0\), the \(R=0\) endpoint is strict when \(P>0\) by \((A-1)^2+s>0\), and the \(R=\pi/4\) endpoint is always strict because \(6-3\sqrt2<2\), \(c>0\). Concavity gives strictness at the intermediate points too, including \(P=0<R\) by interpolation from \(R=0\) to \(R=\pi/4\). With both angles zero the lemma's equality is exactly \(|D_x|=1\).

In any optimal passage, a positive diagonal crossing relative to the chosen entrance frame must exist, and its canonical wall bounds \(X,-Y\ge(3-w_*)/\sqrt2\) cannot both be strict, since then the middle point used in §3 would exceed \(w_*\) in both terms. If precisely one of these two bounds were strict, equality on the other side forces equality in that side's strip and pair inequalities, so the middle square is axis-aligned in the entrance frame. Its point \((0,1/2)\) is then interior to the top edge. A sufficiently small horizontal slide of this witness along the edge can increase the term corresponding to the tight bound, while the term for the strict bound remains above \(w_*\). This again contradicts feasibility. Therefore both wall bounds are equalities. The equality case of (1) forces all three squares parallel and axis-aligned at entry and both x center gaps equal to one; equality in the respective strip offsets forces \(y_L=y_R=w_*-1\) relative to the middle center. Thus the optimal arrangement itself is the staircase, up to isometry and exchange of the unlabelled outer squares. This asserts uniqueness of the assembly, not uniqueness of the motion.
