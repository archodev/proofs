# Regular odd hyperbolic polygons minimize circumradius at fixed width

**Primary source:** [Original problem](https://arxiv.org/html/2410.03666v2#S4).

**Verified scope:** Separate metric question; for every odd n and all widths, even among general convex n-gons, with exact equality characterization.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Regular hyperbolic odd polygons uniquely minimize circumradius at fixed width

**Status:** Complete affirmative answer to the circumradius half of Ádám Sagmeister's two-part Question just after Conjecture 4.3, arXiv:2410.03666v2 §4, https://arxiv.org/html/2410.03666v2#S4 (published DOI 10.4153/S0008439525000189). This is fixed n and MINIMUM, not his published maximum over all ordinary reduced n-gons (Theorem 6.1). The assertion actually holds among all convex hyperbolic n-gons of the same width, for odd n and comparison with the regular polygon. Exact searches of the source question/id, "minimum circumradius" "fixed width" "hyperbolic polygon" and citation context found the Euclidean/spherical analogues and all-n maximum, but no earlier exact hyperbolic result. The diameter half is separate and not implied by this work.

For w>0 and integer n≥3 set \(C=\cos(\pi/n)\), and let \(R_*\) be the unique positive solution
\[
R_*+\operatorname{artanh}(C\tanh R_*)=w.
\]
The left side strictly increases from 0 to infinity. Every convex n-gon P in the hyperbolic plane with Lassak thickness w has circumradius \(R\ge R_*\), and equality forces P regular. For odd n the regular comparison indeed has thickness w and is ordinary reduced, by Lassak 2401.07831v2 Corollaries 1 and 3 plus the displayed perpendicular altitude geometry.

**Proof.** The center O of a smallest enclosing disk lies in P. If not, let Q be its nearest point in the closed convex P. The angle OQX is at least π/2 for every X∈P, by first variation at the minimum Q, so the hyperbolic law of cosines gives \(\cosh d(O,X)\ge\cosh d(O,Q)\cosh d(Q,X)\). Replacing O by Q would strictly decrease the maximal distance (the same factor \(\cosh d(O,Q)>1\) works for all X), contradiction. If O lies on the boundary of P, an incident side support contains it, so that side's width, the maximum distance to the line (Lassak's maximum-distance characterization), is at most R. This gives \(R\ge w>R_*\).

Now O lies in the interior. Use a Klein model centered at O and put \(r=\tanh R\). A side joining adjacent vertices subtends a positive angular gap \(\alpha<\pi\) at the origin, and all n gaps sum to \(2\pi\). The side crosses the interior of the angular bisector of its two endpoint rays. Projecting a convex combination of the two endpoints onto that bisector, its Euclidean radius there is at most \(r\cos(\alpha/2)\), because each endpoint has Euclidean radius at most r, and each makes angle \(\alpha/2\) with the bisector. Thus the Euclidean distance of the supporting line from O is at most \(r\cos(\alpha/2)\); in the centered Klein model this line's hyperbolic distance h satisfies exactly \(\tanh h\) equal to that Euclidean distance. A farthest point of P from this line is at distance at most \(R+h\), by the triangle inequality with O and then O's perpendicular foot. Consequently
\[
w\le R+\operatorname{artanh}\big(r\cos(\alpha/2)\big).
\]
Some angular gap is ≥\(2\pi/n\), yielding \(w\le R+\operatorname{artanh}(C\tanh R)\), hence \(R\ge R_*\). If equality holds, no gap can exceed \(2\pi/n\), so all are exactly \(2\pi/n\). The same inequality must then be tight for every side, in particular the bisector crossing has radius exactly \(rC\). Its strictly positive interpolation weights force both endpoints' radii exactly r. Therefore all vertices are at equal angular spacings and radius with respect to O, i.e. P is regular. Conversely the regular odd n-gon has vertex-to-opposite-side perpendicular altitude \(R+\operatorname{artanh}(C\tanh R)\) along a central diameter; Lassak's regular ordinary reduced result and side-width characterization (https://doi.org/10.1007/s00013-024-02009-6, Corollaries 1 and 3) show this is its exact thickness. ∎

For even n, the same universal lower bound is true but the regular even n-gon compares opposite sides rather than a side and opposite vertex, so sharpness is not asserted. No unrelated circumradius or convex-hull result is counted.
