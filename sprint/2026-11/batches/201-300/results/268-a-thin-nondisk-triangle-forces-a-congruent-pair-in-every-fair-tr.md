# A thin nondisk triangle forces a congruent pair in every fair tripartition

**Source:** [Original problem](https://mathoverflow.net/questions/516282/to-cut-a-circular-disk-into-3-convex-pieces-that-have-same-area-and-perimeter-an).

> **Alternate proof:** This answers the same source question as [#298](./298-an-alternative-quantitative-thin-triangle-fair-tripartition-theo.md). Count them as one result. The stronger quantitative statement is in #298.

Full affirmative answer to Question 2 of [Nandakumar, MathOverflow 516282](https://mathoverflow.net/questions/516282/to-cut-a-circular-disk-into-3-convex-pieces-that-have-same-area-and-perimeter-an), meaning the disk is not unique. The explicit triangle is

    conv{(0,0),(1,1/1000),(1,−1/1000)}.

In fact, for every 0<ε≤1/1000 all fair convex 3-partitions of conv{(0,0),(1,ε),(1,−ε)} consist of two reflected triangular caps and the remaining convex middle. Fair partitions exist. Mike's wider explicitly suggested triangle, with ε=1/4 after similarity, and the numerical critical angle are not claimed.

## 1. Reductions and two inequalities

Use scaled coordinates (x,y) in T={(x,y):0≤x≤1, |y|≤x}, with physical coordinates (x,εy). The scaled area is 1, so each cell has scaled area 1/3. Define R(C)=max_C x−min_C x. For a convex polygon, the total variation of x on its boundary is 2R(C) (the two monotone chains from left to right), and that of y is at most 4 since T has height 2. Thus

    2R(C)≤physical perimeter(C)≤2R(C)+4ε.

For a fair partition all three R values therefore differ by at most δ=2ε≤1/500. We repeatedly use t(1−t)≤1/4. Also

    √(1+ε²)≥1+(2/5)ε²,
    √(a²+ε² b²)≤a+ε² b²/(2a) for a>0.

The first follows by squaring, the second from concavity of the square root.

A partition into three closed convex cells of positive area has one of two forms: two noncrossing full chords, or three straight segments from a common interior vertex P to the boundary of T. Here boundary-touching chords are allowed. To see this, each common boundary between two cells is contained in a separating straight line, so its positive-length parts are one segment. An interior endpoint must meet the third cell, since otherwise the two cells would locally occupy the opposite half-disks and the edge would extend. The triple intersection cannot contain a segment: two of the three cells would have to occupy the same side of that segment, and joining interior points of both to a common subsegment would give overlapping interiors on that side. Thus at most one interior triple point. At such a point three positive-angle convex local sectors surround the point, giving all three interfaces as rays, which reach the boundary with no further interior endpoint. If none, all interfaces are full chords. There are exactly two: one gives only two open components, and three disjoint internal chords give at least four (they may only meet at their boundary endpoints). This also shows all cells are polygons.

A triangular cap at the upper right original corner (or reflected lower right corner), with slant cutoff x=1−t and base side of scaled length 2/(3t) to ensure area 1/3, has perimeter

    f(t)=t√(1+ε²)+2ε/(3t)+√(t²+ε²(t−2/(3t))²),   1/3≤t≤1.

It is strictly increasing for the stated ε range. The derivative of the first two terms is ≥1−6ε>0. The numerator of the last derivative is t+ε²(t−2/(3t))(1+2/(3t²))>0 because the two factors in the product have absolute magnitudes at most 5/3 and 7 and t≥1/3. Hence two such caps at opposite base corners, both of area 1/3 and equal perimeter, are reflections.

## 2. Without a cell spanning the entire x interval, no interior fan is fair

Let A be a cell containing the apex (0,0). If no cell spans x from 0 to 1, A cannot touch the base; hence its two fan endpoints are U=(u,u) and V=(v,−v). Either coordinate can be zero if apex lies on a cut. Put P=(p,q), |q|≤p. Then

    area A = [u(p−q)+v(p+q)]/2 ≤ p max(u,v).

The third endpoint W lies on the base or, after reflection, on the upper side at (w,w) with w≥u.

If W is on the base, the three x-ranges are M=max(p,u,v), 1−min(p,u), 1−min(p,v). Let h=min(p,u,v). The last two ranges differing by at most δ implies min(p,max(u,v))≤h+δ: if p>h+δ then one of u,v attains h and the other is forced ≤h+δ. Also 1−h is one of the last two ranges and differs from M by at most δ. Consequently area A≤M(h+δ)≤M(1−M+2δ)≤1/4+2δ<1/3.

If W=(w,w), the three x-ranges of the apex cell A, upper-side-only triangular cell B, and remaining cell C are

    R_A=max(p,u,v),    R_B=max(p,w)−min(p,u),    R_C=1−min(p,v,w).

The area of B is (w−u)(p−q)/2. There are three cases.

* If p≤u, comparison of R_C≥1−p with R_B=w−p forces w≥1−δ. Replace R_B by 1−p=1−min(p,u), an increase of at most δ; R_C already equals 1−min(p,v). The preceding base-endpoint argument with tolerance 2δ gives area A≤1/4+4δ, impossible.
* If p≥w, we have u≤δ since R_A≥p and R_B=p−u. Let h=min(v,w); then R_C=1−h≥R_B−δ≥p−2δ, so h≤1−p+2δ. Area B forces p−q≥2/(3w); area A and u(p−q)≤2δ imply p+q≥(2/3−2δ)/v. In particular v,w>0, and adding gives p≥(1/3−δ)/h. Thus 1/3−δ≤p(1−p+2δ)≤1/4+2δ, impossible.
* If u≤p≤w, put R=w−u. Area B gives p−q=2/(3R), so R≥1/3. We have min(p,v) in [1−R−δ,1−R+δ], and max(p,v) in [R−δ,R+δ]. If p is the smaller, p≥1/(3R) gives 1/3≤R(1−R+δ)≤1/4+δ. If v is the smaller, the area equation for A rearranges to u+3Rpv−v=R. Using u≤1−R and v≥1−R−δ yields 3pv≥1−δ/R≥1−3δ. But p≤R+δ and v≤1−R+δ give 3pv≤3(1/4+δ+δ²), also impossible.

Equalities between the cases and boundary endpoints are included in these inequalities.

## 3. If any cell spans x=0 and x=1, all cuts through a common broad band are nearly longitudinal

Now all cell x-ranges are ≥1−δ, so each meets every vertical cross-section δ<x<1−δ with a nondegenerate interval, since the projection point is in the interior of its projection interval. Their order, upper/middle/lower, cannot change across this band while all three widths remain positive. The two interface lines are straight graphs in the band, so the three vertical widths are affine in x (outer boundaries y=±x). The entire scaled area outside the band is 2δ. Each width W_i is at most 2δ at x=δ. Integrate its affine graph: since the cell area in the band is in [1/3−2δ,1/3], its width at x=1−δ lies in [2/3−6δ,2/3+2δ]. It follows that the upper and lower interface ordinates at x=1−δ are within 5δ of +1/3 and −1/3, respectively. Their slopes have absolute values less than 1, since the ordinates at x=δ have |y|≤δ and the band length is 1−2δ. Both therefore continue inside T to the base x=1, meeting it at W=(1,w) and V=(1,v), with |w|,|v|<2/5 and w>v. They cannot stop at a triple point to the right of the band: the difference of the interface graphs is positive increasing, as its width at the right end is larger than at the left end.

Thus in the two-chord case both left endpoints have x≤δ. In the fan case these two lines meet at P=(p,q) with p≤δ. The third segment cannot enter the band, where there are exactly two interfaces, so its endpoint has x≤δ and is on one slant. Reflect to call it U=(u,u).

### A. Excluding the fan

The middle piece is triangle P,W,V; the upper piece follows U, (1,1), W, P. Their area equations are

    (1−p)(w−v)=2/3,
    (1−p) w+(1−u)q+up=1/3.

These imply 1+2v−w=[−p−(1−u)q−up]/(1−p)≥−2p/(1−p), since |q|≤p. The lower outside piece contains the apex. Its perimeter minus the middle perimeter, after cancelling the shared P−V segment, is

    ε(1+2v−w)+(1+u)√(1+ε²)
    +√((p−u)²+ε²(q−u)²)−√((1−p)²+ε²(w−q)²)

    ≥ p+u+|p−u|−2ε p/(1−p)+(2/5−1/8)ε² >0.

Here |w−q|≤2/5+δ and p≤δ ensure (w−q)²/[2(1−p)]<1/8. The terms before ε² are nonnegative, since 2ε/(1−p)<1. Contradiction.

### B. Two chord endpoints on the same slant

The other possibility is endpoints on opposite slants, which are already the reflected triangular caps of Section 1. If both are on the same slant, reflect to make it lower. The upper chord joins U=(u,−u) to W, the lower joins S=(s,−s) to V, and 0≤u≤s≤δ since chords do not cross. Areas of upper and lower cap respectively give

    w=4/[3(1−u)]−1,   v=2/[3(1−s)]−1.

Therefore the upper cap's base segment minus the middle base segment has scaled length difference 1−2w+v≥−2u/(1−u). Cancel the common U−W chord when comparing perimeters. The rest gives upper minus middle at least

    −2εu/(1−u)+(1+2u−s)√(1+ε²)−√((1−s)²+ε²(v+s)²)

    ≥2u(1−ε/(1−u)) + [(2/5)(1+2u−s)−1/8]ε² >0,

using |v+s|≤2/5+δ and s≤δ. Again impossible. An endpoint at the apex can be assigned either slant; both analyses remain valid.

## 4. Two chords with no spanning cell, and existence

For two full chords, the two end caps each have positive area and contain an original corner in the relative interior of their external boundary arc. If a cap contains the apex but no base point, it is the triangle cut from the two slants at x=u,v. Its scaled area is uv=1/3 and its x-range is M=max(u,v). The other cells have min x≥min(u,v), so their ranges ≤1−min(u,v). Thus 1/3=uv≤M(1−M+δ)≤1/4+δ, impossible. If neither cap contains apex, they must contain distinct base corners in their respective outer arcs and cannot use up the full base in either, hence they are precisely the opposite triangular caps treated in Section 1. This completes the classification.

For existence, use reflected triangular caps with common t∈[2/3,1], slant coordinates x=1−t, and base endpoints y=±(1−2/(3t)). The middle convex region is the intersection of the two residual halfplanes with T. All three areas equal 1/3. At t=2/3 the outer perimeter is ≤4/3+4ε<2, while the middle spans the x interval and has perimeter ≥2. At t=1 the outer perimeter is strictly larger, because the equal base lengths and one equal diagonal cancel, leaving √(1+ε²)−√(1+ε²/9)>0. By continuity there is a fair t strictly in between. This familiar symmetric existence step is not the new result.

## Exact priority and scope

Mike's posted answer to [MO516282](https://mathoverflow.net/questions/516282/to-cut-a-circular-disk-into-3-convex-pieces-that-have-same-area-and-perimeter-an) proves Q1 for a disk and only numerically suggests ε=1/4 as a second example; it offers no proof of Q2. [Ramos–Steiger, *Equipartitioning triangles*, EGC 2013](https://pedroramos.web.uah.es/papers/EGC2013_Ramos-Steiger.pdf) already prove fair exterior partitions exist, give the symmetric isosceles construction, and remark without details that skinny triangles do not have fair interior fans. They do not classify every exterior partition, or conclude every fair partition for some explicit non-disk shape has congruent pieces. [Frettlöh–Richter's near-equilateral construction](https://www.sciencedirect.com/science/article/abs/pii/S0097316521000601) in the opposite direction does not cover skinny triangles. Exact-wording, suggested critical angle, and later source searches located no earlier proof of the congruence-forcing conclusion. No publication or contact.

## Optional sharpening: the fair partition is unique up to labels

The classification leaves only the reflected caps. Noncrossing requires t≥2/3 (their upper/lower base cut ordinates cannot reverse order). Set L=√(1+ε²), d=2/(3t), D=√(t²+ε²(t−d)²). The outer perimeter minus the middle perimeter is exactly (3t−2)L+ε(3d−2)−D. On t∈[2/3,1], D′≤√(1+ε²(1+2/(3t²))²)≤√(1+25ε²/4) by bounding the derivative of the length by the norm of the differentiated vector. The entire difference has derivative at least 3−(9/2)ε−√(1+25ε²/4)>0 for ε≤1/1000. Thus its unique zero gives the unique partition, and the two triangular cells are mirror images while the middle is a genuine pentagon (since the zero has 2/3<t<1). This extra conclusion is part of the same problem, not a separate count.
