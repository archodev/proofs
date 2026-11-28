# MO444570: a smallest enclosing biconvex lens need not exist

**Primary:** N. R. Nandakumar, [Biconvex Lens — an oriented convex container for planar point sets](https://mathoverflow.net/questions/444570/biconvex-lens-an-oriented-convex-container-for-planar-point-sets), Apr. 11, 2023. The literal objects are intersections of two circular disks, with independently variable finite radii. The question assumes a smallest lens exists, asks for the optimal algorithm, and lists area and perimeter as alternatives. Canonical page has no answer as checked 2026-11-28. Exact-ID/phrase and later searches returned two-center work (cover by UNION), disk overlap calculation, and smallest enclosing SINGLE circle/ellipse, none proving this result. The one unrelated private ID text hit is a fractional arithmetic string in an Erdős 677 certificate. This is not a claim of globally exhaustive priority.

**Full negative:** Even for the three noncollinear rational points A=(−1,0), B=(1,0), C=(0,1/4), **neither the area minimum nor perimeter minimum is attained by two finite disks**. The unique compactified optimum of either objective is the portion of their circumdisk in y≥0. Thus no algorithm can return a smallest finite biconvex lens for every input as stated. We also give a compactified feature reduction and show the equal-radius variant does always attain. The exact corrected fastest algorithm and whether area/perimeter generally select different optima are not asserted.

## Compactified attainment, and only two contacts needed per active disk

Translate an interior point of the input hull to the origin and choose r_0>0 with r_0 B₂ contained in the hull. Any disk containing the hull is described uniquely by

    D(a,b)={x : a||x||²+b·x≤1},   a>0.

Expansion of its defining quadratic gives the form because the origin is strictly interior. Allowing a=0 adds halfplanes and the whole plane. Parameters of covering disks and permitted limits form the compact full-dimensional 3D polytope

    V={ (a,b) : a≥0; a||p_i||²+b·p_i≤1 for all input p_i },

with a r_0²+r_0||b||≤1 by testing the farthest point of the inball in direction b. The parameter list of bounded lenses need not itself be closed without an objective bound. But any lens K containing r_0 B₂ and of area ≤A0 is in radius A0/r_0: for x∈K the triangle with apex x and base the diameter orthogonal to x has area r_0||x||. If instead P(K)≤P0, then ||x||≤P0/2, using perimeter ≥twice diameter. A minimizing sequence therefore has bounded shapes and, by compactness of V², a convergent coefficient pair. Its limit shape K is bounded in the same ball and convergence is Hausdorff: every limit point of sequence points satisfies both limiting inequalities; conversely for all x∈K and fixed ε∈(0,1) the point (1−ε)x satisfies both with margin at least ε since a≥0, hence belongs to all sufficiently late lenses. This uniform inclusion holds because K is bounded, established first using the strict inequality and fixed individual points. Area and perimeter are continuous in this Hausdorff convergence (perimeter by Cauchy support formula), so the compactified optimum exists.

A bounded such lens must have at least one a>0: otherwise it is the intersection of at most two halfplanes through neither the origin nor its interior, and a ray along a vector with both b_i·u≤0 remains in it. Any a=0 component can be approximated by a>0 using convex combination in V with a fixed positive-a point of V, with the other positive-a disk kept unchanged. The same strict-interior argument gives Hausdorff convergence. Thus the compactified optimum is the finite-disk infimum.

If K equals just a single disk, we can use that very disk twice. Otherwise each genuinely active convex component contributes an open boundary arc or segment on which the other constraint is strict (take a point of the other component's interior outside this component and join to a common interior point). Each active component of a minimizer touches at least two distinct input points. Otherwise increase its defining left-minus-right quadratic by ε||x−p||², where p is its sole contact, or any input point if there are none. The support at p remains, and all other input inequalities keep their slack for small ε. Re-normalize to constant −1, possible since the origin remains strict. The new region is a subset of the old one, excluding open material near an active boundary point different from p, so area and perimeter strictly fall. Perimeter strictness in planar convex-body inclusion is the integral of a strict support-function gap on an open set of normals. The same argument applies to a single-disk optimum. Thus some compactified optimal representation has each component touching at least two input points.

Two distinct input equalities have independent coefficient normals (nonzero p_i, and proportional (||p_i||²,p_i) would force identical p_i), giving a face of V of dimension ≤1. Hence optimal coefficients can be chosen on the edges/vertices of a 3D polytope with O(n) edges. This gives O(n²) pairs of one-dimensional continuous feature intervals, incorporating the limiting halfplanes, not an asserted exact polynomial-time optimization of the transcendental objective. For the triangle this leaves only three branches: disks through a fixed side's two endpoints, varying from the circumdisk to the halfplane along that side containing the triangle.

## Exact rational triangle counterexample

Set h=1/4, A=(−1,0), B=(1,0), C=(0,h). Its circumdisk D has center (0,c) with c=(h²−1)/(2h)=−15/8 and radius (1+h²)/(2h)=17/8. Let K* = D∩{y≥0}. The finite objective infima will be its area and its perimeter.

* If neither component of an optimal representation has both A and B as contacts, both components contact AC or BC. Every such disk or halfplane contains X=(0,−1). Indeed, for each contact pair the feasible parameter branch in V is the segment from the circumdisk to the inward side halfplane (two independent data constraints, the third intake and a≥0 bound its ends); both endpoints contain X, and the parameter inequalities are affine. Thus K contains the triangle ABX of area 1 and perimeter 2+2√2. Both exceed the cap values: area K*≤2h=1/2, and its upper arc is a graph across horizontal width 2, increasing to h then decreasing, so arc length ≤2+2h; perimeter ≤4+2h=4.5<2+2√2.
* If both components contact AB, both are disks centered at (0,c+s), s∈[0,∞], where s=∞ means y≥0. Any such component contains K*: for y≥0 its half-width squared is larger than that of D by 2sy. If both parameters are finite, the intersection contains an additional open region below AB. If a parameter is ∞, the other has s=0 precisely for equality, and otherwise supplies an additional open upper region (or both ∞ unbounded). Thus these cases give unique minimizer K*.

It remains one AB component, one AC component (BC by reflection). The AB disk has center (0,c+s), s≥0, or its limit y≥0. The AC disk has center (th,c−t), t≥0, or the inward halfplane along AC as t→∞. This parametrization follows from moving along each respective perpendicular bisector toward the third point; its power slack grows, so the displayed half-lines are exact. Let S=3(1+h²)/(2h)=51/8. For 0≤y≤h put v=1−y/h and circumdisk half-width q=√[v(1+h²(1−v))]. The AB interval has half-width q_s=√(q²+2sy) centered at zero, the AC interval half-width q_t=√(q²+2t(h−y)+t²h²) centered at th. Their formulas follow by expanding the circle equations through A. Notice q_s≥q; also q_t+th≥q and q_t−th≥v, the latter because

    q_t²−(th+v)² = q²−v² = (1+h²)v(1−v) ≥ 0.

The same interval containments survive t→∞. Consequently their intersection contains [−v,q], of width v+q. If s≥S, then q_s≥2q−v: the increase in its square needed is

    (2q−v)²−q²=(q−v)(3q−v)
      ≤3(q²−v²)≤3(1+h²)y/h ≤2sy.

The AB interval then extends both far enough left and right that overlap with the AC interval is at least 2q: if the AC left endpoint is ≤−q_s, either it covers the AB interval, or the intersection ends with right endpoint ≥q, giving ≥2q. Otherwise its left endpoint is ≤−v; if its right endpoint is ≥q_s, overlap width ≥q_s+v≥2q; if both endpoints are inside the AB interval, its own width is 2q_t≥2q. This makes the Steiner symmetral of K (center each horizontal chord at x=0) contain K*. It contains extra interior below y=0 whenever s is finite, since the two disks/halfplanes then both contain a neighborhood on the lower side of the interior of AB. If s=∞ the AC component alone gives horizontal width ≥2q on these levels, strictly larger at all 0<y<h if t>0; for t=0 it is exactly K*. Steiner symmetrization preserves area and cannot increase perimeter. For completeness, the latter follows by comparing paired left/right chord endpoints at common heights: with convex left graph L and concave right graph R, sum of the two chord lengths over successive levels is at least the sum for the ±(R−L)/2 graphs by the vector triangle inequality; take limits of length approximations and add any horizontal extreme edges, whose lengths are unchanged. Thus compactified optima cannot arise here except the stated K*.

For **0≤s≤S**, c+S=9/2. At y=−z for 0≤z≤(√85−9)/2, the AC component contains [−1,1]: its squared half-width is
    1−2cz−z²+2t(h+z)+t²h²≥(1+th)²
because 0≤z≤−2c. The AB component contains [−√(1−9z−z²),√(1−9z−z²)] at these levels. This yields the following separate strict bounds.

**Area.** For z∈[0,h/4], the last lower half-width exceeds 5/8 because 1−9z−z²≥111/256>25/64. Thus the extra lower area is >5h/16. For 0≤y≤h the upper loss against K* is at most q−v≤√(1+h²)√v−v≤(1+h²)/4=17/64 by completing the square. Total upper loss ≤17h/64<5h/16. Hence area strictly exceeds cap area.

**Perimeter.** The Steiner symmetral contains the symmetric convex shape with upper half-width (q+v)/2 as a function of y∈[0,h], and lower half-width √(1−9z−z²) on y=−z∈[−(√85−9)/2,0]. Each profile is concave (the square root is increasing concave and its positive radicands are concave quadratics), and at y=0 their derivatives are positive below, negative above, so they join concavely. Take the boundary polygon with sample points at the 8 equal height subdivisions of each of the upper and lower right curves and their reflections. These chains bound a convex inscribed polygon (concavity and monotonic y), so its perimeter lower bounds the symmetral's by convex monotonicity. Its perimeter is strictly **greater than 4.0827**, by the rational interval replay below. On the other hand the cap arc subtends 4 atan(h), so P(K*)=2+2(1+h²)atan(h)/h<4.0824 by the first five alternating series terms. This proves the strict perimeter inequality, with no reliance on floating point.

Therefore K* uniquely minimizes both objectives over the compactification. No intersection of two finite disks can equal it: K* has the nontrivial straight boundary segment AB, whereas each finite disk is strictly convex and an intersection with positive interior is strictly convex (the strict interior of every nontrivial endpoint segment lies in both open disks). Approaching the halfplane parameter along the AB disk branch with D fixed gives otherwise valid finite lenses with values tending to the two infima.

### Exact replay (Python standard library only)

The complete replay is below; displayed floats in final print are only diagnostic, and all assert comparisons are rational.

~~~python
from fractions import Fraction as F
from math import isqrt
D=10**14
class I:
    def __init__(self,a,b=None):
        self.a=F(a); self.b=F(a if b is None else b)
        assert self.a<=self.b
    def __add__(a,b):
        if not isinstance(b,I): b=I(b)
        return I(a.a+b.a,a.b+b.b)
    def __sub__(a,b):
        if not isinstance(b,I): b=I(b)
        return I(a.a-b.b,a.b-b.a)
    def __mul__(a,b):
        if not isinstance(b,I): b=I(b)
        p=[u*v for u in [a.a,a.b] for v in [b.a,b.b]]
        return I(min(p),max(p))
    def sqrt(a):
        assert a.a>=0
        def lower(q): return isqrt((q.numerator*D*D)//q.denominator)
        return I(F(lower(a.a),D),F(lower(a.b)+1,D))
    def square(a):
        if a.a<=0<=a.b: return I(0,max(a.a*a.a,a.b*a.b))
        return a*a
h=F(1,4)
N=8
zm=(I(85).sqrt()-9)*F(1,2)
top=[];bot=[]
for i in range(N+1):
    v=F(N-i,N)
    q=I(0) if i==N else I(v*(1+h*h*(1-v))).sqrt()
    top.append(((q+v)*F(1,2),I(h*i/N)))
    z=zm*F(i,N)
    q=I(0) if i==N else (I(1)-z*9-z.square()).sqrt()
    bot.append((q,I(0)-z))
L=I(0)
for seq in [top,bot]:
    for (a,b),(c,d) in zip(seq,seq[1:]):
        L=L+((a-c).square()+(b-d).square()).sqrt()*2
assert L.a>F(40827,10000)
Cu=sum((-1)**k*h**(2*k+1)/F(2*k+1) for k in range(5))
Pupper=2+2*(1+h*h)*Cu/h
assert Pupper < F(5103,1250)
assert L.a>Pupper
print(float(L.a),float(L.b),float(Pupper))
~~~

Output was 4.08273725952624, 4.08273725952764, 4.082318811568003.

## Equal-radius constraint restores existence (noncollinear input)

For a>0 the radius represented by (a,b) is R_c=√(||b||²+4a)/(2a)≥1/√a. If one a→0 in an equal-radius minimizing sequence, both radii diverge, and since b is bounded the other a→0 as well. The compactness proof above gives a bounded limiting shape, impossible for two halfplanes or whole-plane limits. Thus both limiting a are strictly positive, radii continuous and equal, and the optimum is attained. This applies to both objectives. The edge reduction for independently variable radii should not be assumed for equal radii, since the elementary one-contact perturbation changes one radius.
