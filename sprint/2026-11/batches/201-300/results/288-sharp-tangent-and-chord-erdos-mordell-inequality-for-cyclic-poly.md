# Sharp tangent-and-chord Erdős–Mordell inequality for cyclic polygons

**Source:** [Original problem](https://mathoverflow.net/questions/244984/an-inequality-in-cyclic-polygon-and-tangential-polygon).

**Resolved affirmatively.** For any convex cyclic n-gon, n≥3, and P in its interior, the sum of distances to the n tangents at its vertices is at least sec(π/n) times the sum of distances to the n chord side lines. Equality for an interior P holds exactly for regular polygons (then for every P). This proves the defining inequality in [Đào Thanh Oai, MO244984, July 24, 2016](https://mathoverflow.net/questions/244984/an-inequality-in-cyclic-polygon-and-tangential-polygon), beyond the known triangle case.

## Scope and priority

Distances are perpendicular distances to the lines, as in the cited 2016 result by Thanh Oai Dao, Tien Dung Nguyen, and Ngoc Mai Pham, “A strengthened version of the Erdős–Mordell inequality,” Forum Geom. 16 (2016), 317–321, MR 3556993 ([author’s linked primary PDF](https://drive.google.com/file/d/1kxKDrhOtkvok_3CJ5ISgaKy7fa8veX5B/view)). The original question explicitly cites the triangle as prior. The latter formulation uses orthogonal projections onto the tangents at the vertices, not distances to the finite tangent side segments. The circle is inside the intersection of all tangent half-planes; for vertex args increasing by gaps <π this is the corresponding bounded tangential polygon B, each line an actual side because its point of contact satisfies all the other inequalities strictly. If any gap ≥π, the normal directions fall in a closed semicircle and the half-plane intersection is unbounded (it admits a nonzero recession vector). For these configurations the inequality still holds for the n tangent lines, whether or not one calls their intersections a tangential polygon. In particular no external-circumcenter loophole is needed. The question's two visible comments concern possible obtuse-triangle orientation issues and do not affect the line formulation. The canonical page rendered no visible answer; one older tag listing reports one, so this screen does not establish absolute novelty.

Targeted searches of the exact MO title and number, the tangent-polygon formulation, and follow-up web/academic sources found no exact general-n geometric proof. Related known polygonal inequalities of Lenhard (1961) and Gueron–Shafrir (2005, [publisher](https://doi.org/10.1080/00029890.2005.11920191)) compare distances to original vertices and sides, and the algebraic path inequality used below is itself standard. Marinescu–Monea, Forum Geom. 17 (2017), 197–202 is cited in the triangle-inequality literature; the original journal URL did not resolve in the browsing tool. Quang Hung Tran's 2026 [publisher abstract](https://doi.org/10.1080/0025570X.2026.2653460) explicitly concerns triangle refinements. No claim of absolute historical priority.

## Proof

Normalize the circumcircle to radius one about O=0. Let u_i=A_i be the unit tangent normal, and v_i be the unit normal to the ith chord pointing toward the empty forward arc between A_i and A_{i+1}. If α_i is half that angular gap, then the oriented chord line is v_i·x=cos α_i. In a relative angular coordinate with v_i at zero, its endpoints are at angles ±α_i, and every other vertex lies in the complementary arc, where v_i·x≤cos α_i, including if α_i≥π/2. Thus throughout the convex hull K,
[
 D_i(P)=1-u_i\cdot P,\qquad d_i(P)=\cos\alpha_i-v_i\cdot P.
]
The desired affine difference F(P)=cos(π/n)ΣD_i(P)−Σd_i(P) is nonnegative on K if nonnegative at every vertex.

By renumbering and rotating, take the tested vertex as A_0=(1,0); write A_i=(cos(2t_i),sin(2t_i)) with 0=t_0<t_1<⋯<t_{n−1}<t_n=π, and use A_n=A_0. Put x_i=sin t_i, so x_0=x_n=0. At this vertex the tangent and chord distances are
[
 D_i=1-\cos(2t_i)=2x_i^2,\qquad
 d_i=\cos(t_{i+1}-t_i)-\cos(t_{i+1}+t_i)=2x_ix_{i+1}.
]
The result at this vertex is exactly the path inequality
[
 \sum_{i=1}^{n-2}x_ix_{i+1}\le\cos(\pi/n)\sum_{i=1}^{n-1}x_i^2.
]
For an elementary proof set y_i=sin(iπ/n), so y_{i−1}+y_{i+1}=2cos(π/n)y_i and y_0=y_n=0. The difference of the right and left sides is
[
 \frac12\sum_{i=1}^{n-2} y_i y_{i+1}
 \left(\frac{x_i}{y_i}-\frac{x_{i+1}}{y_{i+1}}\right)^2.
]
This also characterizes equality at each vertex separately: the corresponding sequence sin t_i is a positive multiple of sin(iπ/n). Affineness gives the general result.

If F is zero at any interior P, a nonnegative affine function on a neighborhood of P must vanish identically. Its affine extrapolation to the center O (even if O is outside K) gives 0=n cos(π/n)−Σ cos α_i. Since all α_i>0 and Σα_i=π, this equality requires all α_i equal. Indeed replacing unequal largest and smallest a,b by their average strictly increases the cosine sum: cos a+cos b=2cos((a+b)/2)cos((a−b)/2) and a+b<π. Repeated extreme averaging makes the half-gaps converge to π/n, because the variance decreases by half the squared range at each unequal step, and is bounded below. Hence any nonuniform initial set has strictly smaller cosine sum than the uniform set. Conversely a regular n-gon gives equality at every vertex by the sine vector and then throughout by affineness. It also establishes sharpness of sec(π/n).
