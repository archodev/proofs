# Exact boundary dispersion on squares and equilateral triangles

**Source:** [Original problem](https://mathoverflow.net/questions/512085/maximising-minimum-pairwise-distance-for-points-on-the-boundary-of-a-convex-poly).

[Nandakumar, MO512085](https://mathoverflow.net/questions/512085/maximising-minimum-pairwise-distance-for-points-on-the-boundary-of-a-convex-poly) asks to maximize the minimum Euclidean chord distance among n distinct points on the entire boundary of a given convex polygon. It explicitly names the square and equilateral-triangle cases; the comment also conjectures one can always choose an optimum containing a polygon vertex. The optimization in convex position of a *finite selectable vertex set*, studied by [Algorithms for k-dispersion for points in convex position, DOI 10.1016/j.dam.2026.02.008](https://doi.org/10.1016/j.dam.2026.02.008), is distinct. So are packing in the entire polygon (interior sites allowed), disk covering, and arc-length rather than Euclidean chord dispersion. Targeted exact side/perimeter formula searches did not locate these exact boundary profiles.

## 1. Equilateral triangle: exact for every n≥2

For side one the optimum is

    δ_n = 1 / ceil(n/3).

For the upper bound fix any positive separation δ and assign a point at a corner to exactly one incident side. At each corner, if both incident sides are populated then one of the closest points on those sides must be ≥δ from the corner: otherwise its two distances u,v<δ give squared mutual distance u²+v²−uv<δ². To see strictness, on the square [0,δ]² the convex quadratic attains maximum δ² (test its four vertices), and the entire open upper bounds give strict inequality, e.g. rescale to max(u,v)<δ. Mark the corner at a side whose nearest point is ≥δ away; an empty incident side is always eligible. If a populated side has j points and a marks, the j−1 internal spacings plus the marked end clearances imply 1≥(j−1+a)δ. For q=floor(1/δ)≥1 (diameter one), this is j+a≤q+1. The same inequality holds on empty sides since a≤2. Sum the three inequalities: n+3≤3(q+1), hence n≤3q.

Conversely subdivide each edge into q=ceil(n/3) equal pieces and keep any n of the 3q resulting distinct boundary grid points, including a vertex if desired. Same-side separations are ≥1/q. Two points on different sides, measured in units of 1/q from their common corner, have integer offsets u,v≥0; if one zero the other is ≥1 (points distinct), and if both nonzero then (u−v)²+uv≥1. This is the squared distance in normalized units. Thus the construction is exact and O(n) output time.

## 2. Unit square: exact for every n≥2

For n=2 the value is √2, achieved by opposite corners. For n=3 the value is √6−√2. Indeed, if the value exceeds one the three points occupy different sides. By symmetry write them (0,x),(1,y),(z,0) with x≥y and shift x to 1, which only increases its two distances. If their pairwise distances are at least δ>1, put s=√(δ²−1). The two pairs with (0,1) require 1−y≥s and z≥s, so the remaining pair has squared distance at most 2(1−s)². Hence 1+s²≤2(1−s)², giving s≤2−√3 (since s≤1). Equality is attained by x=1,y=1−s,z=s.

For n=4q+r, q≥1 and r∈{0,1,2,3}, the formula is

    δ_n = 1/(q+t_r),
    t_0=0,
    t_1=(c+sqrt(2−c²))/2 with c=1/√2−1,
    t_2=1/√2,
    t_3=(1+√3)/(2√2)=cos(15°).

All constructions can include a corner; coordinates use a fixed number of radical operations before producing O(n) points. Values scale linearly with side length.

### Reduction to four side capacities

Perimeter gives nδ≤4 by summing straight chord bounds over the n consecutive boundary gaps. The r=0 optimum is therefore immediate by equal subdivisions of all sides. For r>0 we get δ<1, so points on opposite sides cannot conflict. Assign every point at a corner to exactly one incident side. Normalize lengths by δ, put L=1/δ, and write a_i,b_i≥0 for clearances from the start and end corners to the first and last selected point on side i (if populated). For k_i≥1 selected points,

    a_i+b_i ≤ L−(k_i−1),
    b_i²+a_{i+1}² ≥ 1 at every corner with both sides populated.

The latter is necessary and sufficient for all cross-side distances there because the sides are perpendicular. A prescribed set of clearances with equality in the first inequality is realized by k_i points at exact unit intervals. When deriving lower limits on L, any unused capacity on populated sides can be arbitrarily added to their clearances, making all capacities exact while not worsening corner constraints.

If L≥q+1 the proposed lower limits on L are automatic. Otherwise write L=q+t with 0≤t<1. Each side count k_i≤q+1; the integer deficits d_i=q+1−k_i are nonnegative and sum to 4−r. Each populated side has normalized capacity t+d_i. A deficit-zero side is always populated. Put f(x)=√(1−x²) for 0≤x≤1, extended by zero above one. Where one corner clearance is x, the other side needs at least f(x). In particular adjacent deficit-zero sides require t≥1/√2.

### Residue r=1

The deficit patterns are (3,0,0,0), (2,1,0,0), (1,1,1,0) up to permutation. The first always and the second when its zeros are adjacent give t≥1/√2. When (2,1,0,0) has opposite zero sides, the deficit-one side meets both, so its capacity requires 1+t≥2f(t), hence t≥3/5. This lower bound remains true when the deficit-two side is empty. No argument using a nonexistent edge clearance is needed.

The remaining pattern consists of one capacity-t side between three capacity-(1+t) sides. Let its two clearances split t as x,t−x. The other ends of the two neighboring sides have available clearances at most U(x)=1+t−f(x) and U(t−x). The third low side between them therefore needs at least f(U(x))+f(U(t−x)). It suffices for the lower bound to consider t≤3/5 (the claimed root is smaller). On 0≤x≤t, U(x)≤1+t−f(t)≤4/5 and x↦f(U(x)) is concave: its derivative is −[U(x)/f(U(x))]·[x/f(x)], whose magnitude is nondecreasing. Consequently the minimum sum is at x=0 or t. At x=0, the two requirements sum to f(t)+f(U(t)), so fitting in capacity 1+t is equivalent to f(U(t))≤U(t), i.e. U(t)≥1/√2. This is t−f(t)≥1/√2−1, yielding exactly t≥t_1. The claimed t_1 is less than 3/5 since 1+3/5−f(3/5)=4/5>1/√2.

At equality in cyclic order start with the zero-deficit side. Put u=1/√2. The clearance pairs (a_i,b_i) are (0,t), (f(t),u), (u,f(t)), (t,1). Their capacities and four corner inequalities hold with equality.

### Residue r=2

If the two zero sides are adjacent, t≥1/√2. This covers every pattern except alternating d=(0,1,0,1). In that pattern let each capacity-t side split t between its two ends. By concavity of f on [0,t], f(x)+f(t−x)≥1+f(t); therefore the two low sides' total capacity 2(1+t) must be at least 2(1+f(t)). This again implies t≥1/√2. For equality take alternating clearance pairs (0,t),(t,1),(0,t),(t,1), t=1/√2. In patterns where a deficit-two side is empty, the adjacent zero lower bound already applied.

### Residue r=3

The pattern is d=(1,0,0,0), all sides populated. Adjacent zero sides give t≥1/√2. Cap the two low side clearances p,q at one without worsening its corner constraints, and if needed raise them within [0,1] to sum 1+t; increasing them cannot hurt those constraints. Thus p,q∈[t,1]. The adjacent high sides spend at least f(p),f(q) at their respective low-side corners and have at most t−f(p),t−f(q) remaining. The middle high side needs

    f(t−f(p)) + f(t−f(q)) ≤ t.

The function x↦f(t−f(x)) is concave on [t,1], because its derivative magnitude [ (t−f(x))/f(t−f(x)) ]·[ x/f(x) ] is nondecreasing, extended continuously at x=1; t≥1/√2 ensures both inner arguments nonnegative. The left side is minimized at (p,q)=(1,t) or (t,1). There it is f(t)+f(t−f(t)), so feasibility becomes t−f(t)≥1/√2, with least t=t_3. At equality put u=1/√2 and start with deficit-one side. Use pairs (1,t), (f(t),u), (u,f(t)), (t,0); all capacities and corner distances hold.

## 3. A vertex anchor always exists for n=3, for every convex polygon

Choose an optimal triple and choose a containing boundary side for each point. Among optimum triples with these fixed side choices maximize the squared Euclidean norm of the tuple of their three scalar side parameters. If no point is a polygon vertex, the parameter triple is interior to its 3-dimensional box. Let δ>0 be its optimum pairwise minimum.

If at most two of the three distances are tight, there is a nonzero parameter direction in the common kernel of the gradients of their squared distances. Along either sign of that direction each tight distance stays ≥δ by convexity of squared distance along the parameter line, and sufficiently short motion preserves all nontight inequalities and remains in the box. This contradicts the strictly convex norm-squared tie-break.

If all three distances are tight, the triple is equilateral. Keep its handedness fixed. Equilaterality is two affine-linear equations on the three side parameters, because the vector to its third point is the vector along its first side rotated by ±60°. Their solution space has a nonzero direction, and all small motions in either sign remain equilateral and in the box. The one squared side length is convex along that line; since no value larger than δ² is possible, it must be constant on a neighborhood. The same strictly convex norm tie-break gives a contradiction. Hence a boundary vertex occurs in some optimum. This is a partial result on the literal all-n anchor conjecture, not a general proof.

## Exact priority notes

[MO512085 primary](https://mathoverflow.net/questions/512085/maximising-minimum-pairwise-distance-for-points-on-the-boundary-of-a-convex-poly) showed no answers when checked. Search hits for the square and equilateral triangle mostly optimize arbitrary points in the filled shape, or choose from already discrete ordered points; no exact boundary n-mod-4 constants or equilateral ceil(n/3) theorem were located. Neither the prior covering question MO512197 nor its solution is used here. The evenly subdivided r=0 geometric extremum, two-point diameter, and n=3 square value are contextual, not separate novelty claims.


## 4. A four-point counterexample to the vertex-anchor conjecture

The literal tentative all-n statement in the MO comment is false already for n=4 (and §3 shows that four is minimal). There is a concrete convex octagon in which the unique optimal four sites are the mid-region points of four of its edges, none a polygon vertex. In fact the four sites are unique even if allowed everywhere in the polygon.

Put h=√3/2 and p0=(−1/2,0), p1=(0,h), p2=(1/2,0), p3=(0,−h). Their hull C is made of two unit equilateral triangles sharing diagonal p0p2. In order, the five unit contacts are 01,12,23,30,02; assign positive weights 1,2,3,4,5. Define outward normals n_i=Σ_j λ_ij(p_i−p_j) over incident contacts. They are

    n0=(−15/2,3h), n1=(−1/2,3h), n2=(15/2,h), n3=(1/2,−7h).

Each supporting inequality n_i·(x−p_i)≤0 is strict at every other p_j: off-diagonal rows of the dot-product matrix, with zeros at diagonal entries, are [0,−3/2,−15/2,−6], [−2,0,−5/2,−9/2], [−15/2,−3,0,−9/2], and [−11/2,−21/2,−5,0]. Take η=10^−8 and set

    P = (1+η)C ∩ ⋂_{i=0}^3 { x : n_i·(x−p_i)≤0 }.

This uses eight explicitly specified algebraic halfplanes. Each p_i is in the relative interior of its supporting boundary edge of P: the other three stress supports are strict there and the four inequalities of (1+η)C are strict there as well. The edge midpoints of C have strict stress supports, so all four outer edges of (1+η)C also remain as faces for sufficiently small η, including the given η (strict rational-radical margins far exceed 10^−8). Exactly eight edges is not needed for the obstruction.

Here is the quantitative localization. Suppose q consists of four points in P whose pairwise distances are at least one. Scale q down by 1+η to q' in C, with all distances ≥1−η. In a unit equilateral triangle, if q' has distance at least 1−a from some point in that triangle, a farthest vertex V is at least that far by convexity. For barycentric coordinates α of q' the identity

    |q'−V|² = 1−α_V−Σ_{i<j} α_iα_j

implies Σ_{i<j} α_iα_j≤2a. Writing M=max α_i≥1/3 gives M(1−M)≤2a, so q' lies within 1−M≤6a of a triangle vertex. Assign each site to one of the two equilateral halves of C, with diagonal sites assigned arbitrarily. If both halves have at least two sites, all lie within 6η of vertices. Four sites in only one half are impossible, since all would have to lie near its three vertices, with at most one per vertex (12η<1−η). In a 3+1 split, the three are within 6η of the three distinct vertices of their half; in particular there is one near either shared diagonal endpoint. The lone site has distance at least 1−7η from such exact shared vertex, so lies within 42η of a vertex of its own half. These matches are distinct (84η<1−η). After relabeling, undoing the scaling shows d=max_i |q_i−p_i|≤43η since C has circumradius less than one.

Now put v_i=q_i−p_i and g_ij=(p_i−p_j)·(v_i−v_j). Unit-contact preservation gives g_ij≥−2d² by expanding the squared distance. On the other hand Σ λ_ij g_ij = Σ_i n_i·v_i≤0 by the supporting inequalities, and all five weights are positive and sum to 15. Hence |g_ij|≤30d² individually and 0≥n_i·v_i≥−30d² individually. The normal component of v_i has length at most 15d² because 2<|n_i|<9. Write its tangential component as w_i T_i for T_i the 90-degree rotation of n_i, so |T_i|<9. For the five contacts the tangential contributions to g, divided by h, are the rows of

    A = [[9,−2,0,0],[0,1,−8,0],[0,0,7,−4],[−6,0,0,3],[3,0,−1,0]].

This follows by direct dot products; its first four rows have determinant −195 and inverse absolute row sums 35/39,59/13,9/13,19/13, all <5. A normal component changes each contact g by at most 30d², so |h A w|_∞≤60d². As h>4/5, |w_i|≤375d² and d≤(9·375+15)d²<4000d². Since d≤43·10^−8<1/4000 this forces d=0. Thus the p_i are the only four sites attaining separation one or more, and they attain exactly one with no vertex anchor.

One can also choose rational-coordinate counterexamples by perturbation. For this fixed polygon, compactness of the union of finitely many anchored four-site domains gives a strict gap between the best anchored separation and one. Perturb its actual vertices to nearby rational points, keeping the same convex cyclic order: each edge is matched parameterwise by a uniformly small perturbation, so both global and vertex-anchored optima vary by at most twice the maximum vertex displacement. The strict gap persists. The displayed algebraic P itself does not require that approximation argument, and no result for joint polynomial complexity follows.


## 5. General joint approximation and fixed-k exact feasibility (not joint exact)

For rational-coordinate convex polygons the 2026 discrete algorithm quoted above gives an FPTAS when combined with an exact mesh. Let D0 be the greater of the horizontal and vertical coordinate widths of P. The larger-width coordinate axis achieves every projection between its extrema along a boundary chain; selecting n points with equally spaced projections yields δ*≥D0/(n−1). The L1 sum of all side lengths is twice the sum of the two widths, hence ≤4D0, by convexity and monotone projection boundaries.

For a rational 0<ε<1, subdivide each edge evenly into enough parts that consecutive sites have L1 distance at most g=ε D0/(8n). This produces O(m+n/ε) candidate sites with rational coordinates, every boundary point within Euclidean g of a candidate. Rounding an optimal n-set to these candidates loses at most 2g in minimum pair distance, and does not collide because δ*>2g.

If the discrete result assumes strict convex position, bow the collinear interior candidates outward before applying it. On an original edge with CCW vector (dx,dy) and fractional parameter t, give the sampled point rational displacement η t(1−t)(dy,−dx). This forms a strictly outward bowed quadratic (every three consecutive within-edge points have strictly positive orientation). Remove redundant collinear original polygon corners first. At joins of original sides and at nonadjacent nonintersections, sufficiently small positive η preserves strict corner turns and simplicity by continuity. One can choose this η with polynomial bit length: the relevant determinants are constant-degree polynomials with rational coefficients of polynomial bit length, and finitely many nonzero roots admit a uniform dyadic separation from zero of polynomial bit length; or check all adjacent turns and nonadjacent segment intersections at successively halved η. Further require displacements ≤g. All perturbed sample sites are now in strict cyclic convex position. Apply [Singireddy–Basappa–Mitchell's exact discrete algorithm](https://doi.org/10.1016/j.dam.2026.02.008) to them and return their corresponding unperturbed boundary sites. An optimum rounded n-set loses ≤2g on perturbation and ≤2g on mapping back, in addition to the ≤2g rounding loss, hence the returned separation is at least δ*−6g≥(1−ε)δ*. Running time is polynomial jointly in m,n,1/ε and rational input bit length.

For each fixed n, arbitrary convex polygons also have an elementary polynomial exact method over rational input: use 2n site coordinates, for each site the disjunction of the m rational closed-segment membership predicates, and for every pair the quadratic squared-distance lower bound by one free variable z. Project onto z by fixed-dimensional real quantifier elimination and sample a witnessing site tuple at its compact maximum endpoint. This is polynomial in m for fixed n only; neither strategy establishes a joint polynomial exact algorithm.
