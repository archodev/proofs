# A smooth convex body can have a continuum of fair n-fan sources, for every n≥3

Exact answer to the main question in Nandakumar R, MO516441, https://mathoverflow.net/questions/516441/on-fans-of-rays-that-partition-convex-regions-into-convex-pieces-with-same-are : there is no upper bound on n, and for every specified n≥3 the maximum possible cardinality of the set of sources is the continuum. Indeed the set can contain a nondegenerate straight interval, in a C∞ strictly convex body. The body here can depend on n. The separate same-body disjoint-center question for two different n (MO516538), and the exact-one 3-fan follow-up in MO516441, are not claimed by this construction.

## A five-source square in one picture

Use square D={(x,y):|x|+|y|≤1}. Let b=1−1/√2. Choose S=(−√2 b,0), both x-axis endpoints A=(−1,0), C=(1,0), and B=(b,1−b) plus its reflection across the x-axis. The four rays from S to these boundary points cut convex pieces, as every adjacent angle is strictly less than π. The upper-right triangle SBC has area (1+√2b)(1−b)/2=1/2. The upper half has area 1, so the other upper piece has area 1/2 too. Reflect to obtain the bottom areas and perimeters. Upper exterior arcs A→B and B→C have lengths √2(1+b) and √2(1−b). The horizontal spokes have opposing length difference |SA|−|SC|=−2√2 b; the third spoke is common. Thus upper perimeters agree. Rotate by quarter turns for four distinct off-center sources, plus the center itself. The square already answers the explicitly posed three-different-source example.

## Explicit continuum example for n=4

The same area/perimeter cancellation can be forced along a smooth arc rather than at a single special location. Start at (0,1) and prescribe the boundary's first top-right arc by
```
d(t) = (1/2) log(sec t + tan t)
x(t) = sin t − d(t)
y(t) = cos t,          0≤t≤t0<π/8.
```
Differentiation in arclength d gives (x′,y′)=(cos 2t,−sin 2t). Extend the arc by its final tangent segment until x=y (it meets because x grows and y decreases); reflect across the diagonal, then across the coordinate axes. This is the boundary of a D4-symmetric convex body with x-axis endpoints ±1: on the upper-right arc the slope decreases from 0 to −tan 2t0; on crossing the diagonal it decreases to −cot 2t0 and then to −∞. The full upper boundary is concave by reflection across the y-axis, and the lower boundary convex by reflection across the x-axis. Also 0<d(t0)<1 and all endpoints S=(-d,0) are interior.

For each t take the four rays from (−d,0) to ± x-axis endpoints, B=(x,y), and B's lower reflection. Their angles are strictly less than π. Upper perimeter difference between lobes is outer arc length difference 2d plus horizontal spoke difference −2d; radii to B cancel. At t=0 the two top areas are equal by symmetry. Twice the subsequent signed area change of one of them is
```
F(d) = ∫₀ᵈ (y x′−x y′) dℓ − d·y(d).
```
This is the oriented area swept by the outer arc minus the triangle from moving the source; it also follows directly by Green's area formula with the two spokes. Its derivative is
```
F′ = y(cos 2t−1)+(x+d) sin 2t =0
```
because y=cos t and x+d=sin t. Reflection across x-axis gives the two bottom pieces. Thus this one body has fair 4-fans at all S=(-d,0) in a nontrivial interval.

## All n: prescribe the motion, then construct one fixed body

Fix n≥3, put angles φ_i=2π i/n, and let initial boundary points P_i(0)=(cos φ_i,sin φ_i), with indices modulo n. The source is S(s)=τs e_x for a sufficiently small nonzero constant τ, over a small closed interval about 0. We will make each P_i(s) a positively oriented local boundary arc of the same C∞ convex body. Write b_i=P_i−S=r_i n_i where r_i>0 and n_i unit; let t_i be n_i turned 90 degrees counterclockwise. The endpoint derivative is
```
P_i′ = α_i n_i + β_i t_i,
β_i = [1+det(S′,P_i)]/r_i.
```
The purpose of this choice is preservation of area. If the boundary has the prescribed paths, twice the signed area of the i-th sector equals det(S,P_i)+∫_(P_i→P_(i+1)) det(P,dP)+det(P_(i+1),S). Differentiating gives the next-minus-current of det(b_i,P_i′)−det(S′,P_i). This expression is exactly 1 for all i under the prescription, so every sector area derivative vanishes.

Let q_i=|P_i′|=sqrt(α_i²+β_i²)>0, r_i′=α_i−S′·n_i. Since all paths move counterclockwise, the derivative of the i-th sector's perimeter is
```
D_i := q_(i+1) − q_i + r_i′ + r_(i+1)′.
```
Impose D_i−mean_j D_j=0 and mean_i α_i=c, for a sufficiently small fixed c>0. At τ=0 and initial endpoints the solution is α_i=c, β_i=1, q_i=sqrt(1+c²), and D_i=2c. With α variations in the mean-zero subspace, the derivative of the D-minus-mean map is
```
v_i ↦ (1−λ)v_i+(1+λ)v_(i+1),     λ=c/sqrt(1+c²)>0.
```
It preserves that subspace and is invertible: a nonzero kernel vector would have consecutive entries with fixed absolute ratio (1−λ)/(1+λ)<1 around a closed cycle. Thus the ordinary finite-dimensional implicit function theorem gives smooth α as a function of (τ,s,P_0,…,P_(n−1)) near the baseline configuration. The prescribed P_i′ now form a smooth ODE with common regular initial points, and have solutions on a fixed small interval uniform for τ near 0. The curves smoothly depend on τ there.

At τ=0 the unique symmetric local ODE solution has all α_i=c, r_i=1+cs, and polar angle φ_i+s/(1+cs) (because θ′=1/r²). Thus the local radial curve near each φ_i is R_loc(φ_i+v)=1/(1−cv). For small fixed c>0 it is C²-close to the unit circle on any fixed small angular interval. Build a C∞ n-fold rotationally symmetric positive radial graph R_0 by installing these arcs on disjoint equal windows about each φ_i (smooth radial cutoffs to the unit circle). In one smaller angular interval between windows choose a tiny smooth radial modification that is a nonzero constant on a subinterval, keeping the radius one on another subinterval. Repeat in each wedge by rotation. Both smaller intervals are on circular arcs of different positive radii and hence different curvatures. All changes can be C²-small, so R_0 has positive curvature: the signed curvature numerator for a radial graph is R²+2R′²−RR′′>0. It is a simple closed regular curve, bounds a strictly convex region and contains an open disc about the origin. By n-fold symmetry its initial wedge areas and outer arc lengths are equal.

For τ small, all P_i(s) still have strictly increasing polar angle about the origin, so by smooth inversion write their local trajectories as radial graphs R_i^τ. Use fixed smaller angular windows that are covered by all trajectories on the ODE interval and in which R_i^0=R_0. These local graphs are C²-close to R_0 uniformly as τ→0. With fixed cutoffs equal to one in yet smaller windows, patch R_i^τ into R_0 and call the result the preliminary boundary. Reduce the final s-interval so all endpoints remain in the exact-agreement windows; the initial points and oriented paths stay fixed during the next adjustment. Positive curvature persists under this small C² change.

Restore the equal wedge scores at s=0 as follows. In each wedge between rays φ_i,φ_(i+1), choose two nonnegative, nonzero smooth radial bump functions with disjoint compact supports strictly inside the two unaffected circular subintervals of distinct curvatures. For a radial perturbation η, the first variations of wedge area and outer boundary arc length are ∫η W dφ and ∫κ η W dφ, where W=(radial unit vector·outward unit normal) (ds_arc/dφ)>0 and κ is the positive boundary curvature. These are the standard area/length normal-speed variations (or follow by differentiating ∫R²/2 and ∫sqrt(R²+R′²)); endpoint terms vanish because supports are interior. For each chosen bump the ratio of length derivative to area derivative is the constant curvature of its supporting circular arc, so the two columns are independent. By the 2D implicit function theorem, for τ sufficiently small a pair of small coefficients restores the area and outer arc length of this wedge to their baseline values, exactly. Work independently in all n disjoint wedge interiors. This does not affect the moving endpoints, and the final radial boundary is C∞ of strictly positive curvature. The n initial full perimeters are equal too, because every initial radial spoke has length 1.

For all s in the final interval the source S(s) is inside the fixed body, rays S(s)P_i(s) retain their cyclic order and have gaps strictly below π by closeness to regular gaps 2π/n<π. Thus they partition it into n convex sectors. The two differentiation formulas show that, along the s-interval, every sector area stays unchanged and every pairwise perimeter difference stays unchanged. They start equal, proving that every S(s) on a nondegenerate straight segment is a fair source on this one body. There can never be more than continuum many points in R². This proves the asserted maximum cardinality for every specified n.

## Scope and priority

The exact primary thread, dated October 27, 2026, explicitly asks for different sources for n>3, how large n and the source count can be, and the particular three-source n=4 example. The latest checked primary page contained only heuristic comments, no answer. Exact searches for this thread/LeftToSolve, distinct square sources and continua of moving fair n-fans did not identify prior resolution. Ramos–Steiger (EGC 2013) and Bárány–Blagojević–Szűcs address universal fair 3-fan existence or other equipartition variants, not the all-n maximum source cardinality. Universal unrestricted fair partition into n pieces is also distinct from a common-source ray fan. The example square, explicit 4-fan continuum, and all-n ODE proof answer the same main question and should be counted as one.
