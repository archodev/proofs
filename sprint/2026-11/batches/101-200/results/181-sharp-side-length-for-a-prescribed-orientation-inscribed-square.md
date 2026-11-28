# Sharp side length for a prescribed-orientation inscribed square

**Primary source:** [Original problem](https://www.impan.pl/shop/en/publication/transaction/download/product/92128).

**Verified scope:** Every planar width-one convex body contains a square of any desired orientation with side √(2−√3); sharp through an equilateral triangle orientation.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Lassak's prescribed-orientation square and triangle

Primary Marek Lassak, *Approximation of convex bodies by polytopes with respect to minimal width and diameter*, Colloquium Mathematicum 149(1), 21–32 (2017), DOI https://doi.org/10.4064/cm6856-7-2016, §1 printed p.23, https://www.impan.pl/shop/en/publication/transaction/download/product/92128 . He conjectures that for each prescribed direction of a side, any planar convex body of minimum Euclidean width 1 contains a translated equilateral triangle of altitude 1/2 and a translated square of side √(2−√3), and that these are sharp for suitable orientations of an equilateral triangle container.

**Status:** The square conjecture is proved exactly below, including equality. The triangle conjecture is an immediate corollary of classical Blaschke–Steinhagen inradius and is not claimed as new. Targeted exact searches for size .517638 or √(2−√3), prescribed orientation, the title/DOI, and rotated square/minimum width found the exact primary but no later full proof of the square claim. The stronger-or-weaker-looking Eggleston .536 constant mentioned next to it is for a square allowed to select its orientation, a different problem. Not the square peg problem on Jordan curves. The containment definition allows square vertices inside the body, as the primary explicitly states.

## 1. Three active supporting lines suffice

Fix the prescribed orientation as coordinate axes and write S=[−1/2,1/2]². For compact convex K with nonempty interior, maximize t so a translate z+tS lies in K. This maximum t>0 is attained by compactness, and the constraints are
    z·u+t h_S(u)≤h_K(u) for every unit u,
where h_S(u)=(|u_x|+|u_y|)/2. At an optimal center let A be the compact set of active directions (equality holds). Then 0 lies in conv A. Otherwise there is a vector v with v·u<0 uniformly on A, by strict separation; this remains negative in an open neighborhood of A. Take a small fixed positive η so v·u+ηh_S(u)<0 there. Modifying (z,t) by ε(v,η) preserves all constraints for small ε>0: the inequalities on that neighborhood improve, and the compact complement initially has uniformly positive slack. This contradicts maximal t.

By Carathéodory, choose at most three active directions whose convex hull contains 0, removing any redundancies. If two directions suffice they are opposite, and the two parallel support lines of K bound a strip of width W≥w(K). Their two active equations give t=W/(|u_x|+|u_y|)≥w(K)/√2, strictly above the desired coefficient. If three directions are needed, 0 is strictly inside their triangular convex hull, so their supporting halfplanes form a bounded nondegenerate triangle T containing K. The three positive balancing weights showing ∑λ_i u_i=0 show also that the three constraints alone do not permit any increase of t: sum the three support inequalities with those weights. Consequently t equals the largest side of a translated axis-aligned square in T, and w(T)≥w(K).

## 2. Exact square scale in a triangle

Let the side lengths and outward unit normals of T be ℓ_i and u_i, with supports h_i=h_T(u_i). Edge-vector closure gives ∑ℓ_i u_i=0. The optimum translation and scale solve the three boundary equations, so
    t_T = (∑ ℓ_i h_i)/(∑ℓ_i h_S(u_i)) = 2 area(T)/(w_x(T)+w_y(T)).
For clarity this remains an exact formula without appealing to a preselected active triangle: the same balancing relation gives an upper bound, and at that value the three right sides h_i−t_T h_S(u_i) lie in the two-dimensional image of z↦(z·u_i)_i, as that image is the hyperplane orthogonal to (ℓ_i)_i. Thus a center attaining all three constraints exists. The numerator identity follows by decomposing T into three triangles from an interior point and using translation invariance. For the denominator, each ℓ_i |(u_i)_x| is the absolute y-coordinate change along side i, and ℓ_i |(u_i)_y| is the absolute x-coordinate change. Their cyclic absolute sums are twice the respective coordinate ranges. Here w_x, w_y denote these ranges. The triangle's minimum width is its least altitude, 2 area(T)/diam(T), since a polygon's minimum width occurs at an edge normal.

## 3. Two coordinate widths of a triangle

Write D=diam(T). If the same two vertices realize both coordinate ranges, their sum is at most √2D by Cauchy–Schwarz. Otherwise the two pairs share exactly one vertex; translate it to 0 and reflect axes so w_x+w_y=U_x+V_y for the other two vertices U,V. Then
    U_x+V_y
      = (U+V)·(1,1)/2+(U−V)·(1,−1)/2
      ≤ (|U+V|+|U−V|)/√2
      ≤ (√(4D²−|U−V|²)+|U−V|)/√2
      ≤ (√3+1)D/√2 = √(2+√3) D.
The penultimate step uses the parallelogram identity and |U|,|V|≤D. The last uses |U−V|≤D and that r↦√(4D²−r²)+r increases for r≤D. Thus
    t_T/w(T) = D/(w_x+w_y) ≥ 1/√(2+√3)=√(2−√3).
By the active-support reduction this holds for K in every prescribed orientation.

For sharpness in diameter-one units choose the triangle with vertices 0, (cos 15°,sin 15°), and (sin 15°,cos 15°). It is equilateral and saturates both vector inequalities. Scale to Euclidean width one if desired. Equality in the proof forces precisely this type of equilateral orientation up to axis symmetries, translation and scaling: all three pairwise distances must equal D; U+V parallels (1,1) and U−V parallels (1,−1) with the appropriate positive signs. Equality under reduction also requires w(K)=w(T). No proper convex subset of an equilateral triangle has the same minimum width: at least one vertex is omitted, lowering the support value in its altitude normal direction (the vertex is the unique maximizer in that direction) and hence lowering the width below its altitude. Thus the container itself is one of the stated equilateral triangles.

## 4. Triangle: immediate classical argument and exact sharpness

By classical planar Steinhagen / Blaschke inradius inequality, K contains a disk of radius at least w(K)/3 (see e.g. Betke–Henk, *A generalization of Steinhagen's theorem*, https://page.math.tu-berlin.de/~henk/preprints/betke%20henk%26a%20generalization%20of%20steinhagens%20theorem.pdf). An equilateral triangle of altitude w(K)/2 has circumradius w(K)/3, so every orientation fits in this disk. For sharpness take an equilateral container of altitude W, centered at 0, with its three outward side normals u_i at 120° and support W/3 in those directions. A centered equilateral triangle of the reversed orientation and altitude g has support 2g/3 in all three directions. Translating it by z changes these three values by z·u_i, whose sum is zero. Thus containment implies 2g≤W, and equality is attained by the concentric reversed triangle. This is a classical immediate implication, no separate tally.

## Optional exact rectangle extension and Helly viewpoint

For a fixed prescribed rectangle template of horizontal side A>0 and vertical side B>0, the largest universally guaranteed homothety factor is w(K)/√(A²+B²+√3 AB). The same active-support proof applies, with denominator A w_y(T)+B w_x(T) in the enclosing triangle; a strip only costs the smaller denominator √(A²+B²). If the coordinate extremes use the same vertex pair, A w_y+B w_x≤D√(A²+B²). Otherwise write it B U_x+A V_y with U,V measured from the common vertex and |U|,|V|,|U−V|≤D. For a unit-scale extremizer choose U₀=(cos θ,sin θ), V₀=(cos(θ+π/3),sin(θ+π/3)), where tan θ=A/(2B+√3A), so 0<θ<π/6. Then μ=B sin θ/sin(π/3)=A cos(θ+π/3)/sin(π/3)>0, and
    B e_x=λ U₀+μ(U₀−V₀),   A e_y=η V₀+μ(V₀−U₀)
with λ=B cos θ−μ/2>0, η=A sin(θ+π/3)−μ/2>0. The two formulas follow by taking cross and dot products with U₀ and V₀. Consequently B U_x+A V_y≤D(λ+η+μ), attaining equality at U=D U₀,V=D V₀. The value B cos θ+A sin(θ+π/3)=√(A²+B²+√3 AB) follows by substitution. This is an optional extension of the same theorem, not a separate source posed problem.

An alternate lower-bound proof of reducing K to triangles or strips applies Helly directly to a proposed scale's translation halfplanes. Every triple of normals spanning the plane positively gives a bounded enclosing triangle. If a triple does not span positively, either all its normals admit a common strict decreasing direction, so constraints are immediately satisfiable by translation far along it, or there is an antipodal pair. In the latter case first meet the two parallel bounds (the strip of K has at least its minimum width), then translate along the strip to meet a nonparallel remaining constraint. If the remaining direction is parallel it is a duplicate. Helly yields feasibility for every finite subfamily, and the four axis-normal inequalities bound the set of translations; compactness yields a common point for the full infinite family.
