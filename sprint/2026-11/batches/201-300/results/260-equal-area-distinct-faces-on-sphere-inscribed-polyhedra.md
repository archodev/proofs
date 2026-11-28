# Equal-area distinct faces on sphere-inscribed polyhedra

**Source:** [Original problem](https://mathoverflow.net/questions/466956/polyhedra-inscribed-in-a-sphere-with-mutually-non-congruent-equal-area-faces).

Full affirmative answer for the first question of [Nandakumar, MathOverflow 466956 (13 March 2024)](https://mathoverflow.net/questions/466956/polyhedra-inscribed-in-a-sphere-with-mutually-non-congruent-equal-area-faces). The distinct circumscribed-sphere question is not needed for this theorem.

Let m=n−1≥4, α=π/m, and use a convex cyclic base of circumradius 1 in plane z=0. Fix the orientation of the first vertex and give its successive edges positive half-gaps α_1,...,α_m with sum π, close to α. The center stays strictly inside since all gaps are near 2π/m<π. If u_i is the horizontal outward unit normal of base side i, that side's length is 2 sin α_i and its support distance from base center is cos α_i. Put apex at (p,h), p∈R², h>0. The base area and lateral triangle i area are respectively

  B=Σ sin α_j cos α_j,
  A_i=sin α_i sqrt(h²+(cos α_i−p·u_i)²).

At α_i=α, p=0, h=h_0=√(m²−1)cos α, all these areas equal since sqrt(h_0²+cos²α)=m cos α. Consider the m smooth equations A_i−B=0 and variables h and the m−1 independent half-gaps. At the regular solution, a tangent vector satisfies Σ dα_i=0, hence dB=cos(2α)Σdα_i=0. The m equation differentials are

  a dα_i + b dh − c u_i·dp,

where a=m cos²α−sin²α/m>0, b=(sin α)h_0/(m cos α)>0, and c=sin α/m>0. The derivative in normal u_i only enters multiplied by p=0, so makes no contribution. The map (dα,dh) with Σdα=0 is an isomorphism: take the mean to recover dh and then subtract it to recover dα. IFT gives local smooth functions α_i(p), h(p) solving every equality. Since the u_i at the regular base sum to zero, along p=t v at t=0 these functions satisfy dh/dt=0 and dα_i/dt=(c/a)u_i·v.

Choose v off the finite union of lines u_i·v=u_j·v, i≠j. For sufficiently small t>0, all α_i(t) are then distinct, because every pair has nonzero derivative difference at zero; α_i remain in (0,π/2), so their base lengths are distinct as well. In each triangular facet, the base side is its uniquely shortest edge at t=0: its length 2 sin α≤√2 whereas the two apex edges have length √(1+h_0²)≥√(17/2). This strict identification persists for small t. Hence all m triangles are pairwise incongruent. The m-gon base cannot be congruent to a triangle. The convex hull has exactly the claimed n maximal facets, since the apex is strictly off the true convex m-gon base plane and each base edge exposes a genuine lateral supporting plane.

Finally the base vertices all lie on a circle, so this pyramid is sphere-inscribed: on the perpendicular line through the base center, the point at signed height z=(|p|²+h²−1)/(2h) is equidistant from the base vertices and the apex. This sphere contains the hull by convexity of its ball; its center need not lie inside the hull, and the original question explicitly asks only that all vertices lie on the same sphere.

Priority check: the exact MO question remains unanswered. Linked MO466689 concerns the unconstrained equal-area question, and MO484946 is about isosceles facets without equal areas or sphere-inscription. Targeted exact-wording and cyclic equal-area-pyramid searches returned no earlier solution.
