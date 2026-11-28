# Sharp right-angle gap between area- and perimeter-optimal trapezoids

**Source:** [Original problem](https://mathoverflow.net/questions/442153/smallest-trapeziums-containing-a-given-convex-n-gon).

## Exact question, answer, and status

R. Nandakumar's independent further question in [MathOverflow 442153](https://mathoverflow.net/questions/442153/smallest-trapeziums-containing-a-given-convex-n-gon) and [his March 5, 2023 note, question 3](https://nandacumar.blogspot.com/2023/03/non-congruent-tiling-18-and-oriented.html) asks how different the optimal parallel-side orientations can be for the same convex input. Measure two undirected lines by their smaller angle in [0, π/2]. The sharp maximum is **π/2**, attained with neither ambiguity nor degeneration. Specifically, let

K = conv{ (0,0), (2,0), (2−3ε,1−2ε), (0,1) }, with ε=1/1000000.

Its unique area-minimizing enclosing trapezoid has vertical bases. Its unique perimeter-minimizing enclosing trapezoid has horizontal bases. Both are proper and neither is a parallelogram. The same proof covers every real 0<ε≤1/1000000. Thus the result holds even if comparison of nonunique solutions were defined using the *minimum* distance between their sets of optimal orientations. Merely taking a square and choosing two distinct pairs of sides of the same optimal rectangle would not meet this robust interpretation.

Bounded priority searches on 2026-11-28 for the exact MO/blog question, orientation/angle differences of minimum-area and minimum-perimeter enclosing trapezoids, and perpendicular extremizers found only the primary question or results on rectangles, parallelograms, and the separate MO question 407397 on triangles. The sole answer to MO 442153, Joseph O'Rourke's, is about the area algorithm and does not address orientations. No priority claim beyond this limited search. This is separate from the linear-time algorithms and the isosceles variants.

## Fixed orientation

A positive-area K can be enclosed at a fixed base direction by a (possibly limiting) trapezoid with tight base supports. Indeed, clipping any unused base portion gives a proper convex subset still of that type; both area and perimeter strictly decrease. For perimeter, use the Cauchy width formula: strict inclusion of convex bodies makes a support function strictly smaller on a nonempty open interval, with weak inequality everywhere. Alternatively the base/leg length triangular inequality gives the same monotonicity here.

Use orthonormal coordinates (X,Y) in which the bases are Y=±h/2. A supporting right leg at slope s has X≤sY+F(s), where F(s)=max_{x∈K}(X−sY). Its independent contribution to area is hF(s), and to perimeter is 2F(s)+h√(1+s²); the corresponding left contribution is given by reflection X→−X. Both legs can indeed be selected independently: at each end of the strip K contains a point between their supporting lines, so the intersection with the strip has nonnegative base widths, even if a limiting triangle occurs. If the leg touches endpoints with vertical coordinates Y₋<0<Y₊, the area slope optimum is unique at that leg: the slopes −Y₊ and −Y₋ are subgradients of F and strictly straddle zero. For perimeter the same holds if the slopes shifted to −2Y₊+hs/√(1+s²) and −2Y₋+hs/√(1+s²) strictly straddle zero. The minimum-area value also equals h times the actual length of the midpoint chord of K: its endpoints are the most inward possible leg offsets, and support lines at them can be chosen with nonzero transverse component since the midpoint level is strictly between the extreme levels.

## Part I. Local exact optimization

Treat a perturbed a×b rectangle with vertices (0,0), (a,0), (a+U,b+V), (0,b), where {a,b}={1,2}, −3ε≤U,V<0; later use (a,b,U,V)=(2,1,−3ε,−2ε) or its transposition. Consider a nearly horizontal base direction (1,t), |t|≤δ=1/100. Write p=U/(b+V), so the original left and right supporting legs are x=0 and x=a+py. Use unnormalized base height z=y−tx, with extremes z₋,z₊ and H=z₊−z₋, m=(z₋+z₊)/2.

The horizontal-cluster optimum for both objectives uses those two original legs, throughout |t|≤δ. To verify the subgradient criterion above uniformly, each endpoint at the original bottom has z within .021 of 0, each top endpoint has z within .021 of b. After centering at m and dividing by √(1+t²), these bottom and top endpoints have respectively Y<−.45 and Y>.45. Also h=H/√(1+t²)<2.1. The rotated leg slopes (dx'/dy') are t and (p+t)/(1−pt), absolute value <.011, since |p|<.000004. Thus the perimeter shift has absolute value <.024, far less than .9. Both objectives choose these legs uniquely. The intersection widths are positive throughout this cluster.

Let D=1−pt. At z fixed the base endpoints have x=0 and x=(a+pz)/D, so its length is (a+pz)√(1+t²)/D. The left and right leg lengths are H and H√(1+p²)/D, respectively. Consequently exact fixed-orientation minima are

A(t)=H(a+pm)/D,
P(t)=H+H√(1+p²)/D+2(a+pm)√(1+t²)/D.

There are three support regimes, with t₀=V/(a+U)<0:

- t≤t₀: z₋=0, z₊=b+V−(a+U)t; hence H=z₊, m=H/2.
- t₀≤t≤0: z₋=0, z₊=b; hence H=b, m=b/2.
- 0≤t: z₋=−at, z₊=b; hence H=b+at, m=(b−at)/2.

The support claims follow by comparing the two tops and separately the two bottoms; throughout |t|≤δ each top remains strictly above each bottom. In the middle interval A'(t)<0 since p<0. Also P'(t)<0 there: the nonconstant terms are positive constants times 1/D and √(1+t²)/D, whose derivatives have signs p<0 and t+p<0, respectively.

For clarity, exact rational-size derivative bounds also establish that both objectives decrease on the left regime and increase on the right regime, without any appeal to numerical sampling. Put G=(a+pm)/D. Here .99<D<1.01, |m|<1.1, |m'|≤1, .99<|H'|≤2, 0<H<2.1, so .98<G<2.1 and |G'|<.000013, by differentiating the quotient. (For the bound use |p|<4e−6 times [1.01+2+4e−6·1.1], divided by .99².) In A'=H'G+HG' the sign is therefore sign(H'). In
P'=H'(1+√(1+p²)/D)+H√(1+p²)p/D²+2G'√(1+t²)+2Gt/√(1+t²),
the first term has absolute value >1.9 and the others total under .05, so the same sign applies. This proves each local optimizer on |t|≤δ is uniquely t=0. Reflection (x,y)→(y,x) proves the analogous result for the nearly vertical orientations.

## Part II. Exclude all remaining orientations

K contains the coordinate rectangle R=[0,a']×[0,b'] where a'=2−3ε and b'=1−2ε. In fact its right and top lines lie weakly outside R, as follows from their negative slopes and from the shared vertex (a',b'). For any direction outside the two clusters, take the absolute cosine and sine c,s>0. Then min(s/c,c/s)≥δ and min(c,s)>δ/2.

For R, midpoint chord length at that orientation is min(a'/c,b'/s) and the strip width is a's+b'c, yielding fixed minimum area
a'b'+min(a'²s/c,b'²c/s) ≥ a'b'+b'²δ >2.
For the strict inequality use a'b'≥2−7ε and b'>.99. The horizontal and vertical candidate areas for K are both below 2, by Part I.

For perimeter we only need a uniform lower bound exceeding 6 for rectangle covers outside the two axis clusters. Center the rectangle and use reflection through the origin. The supporting-leg formulas of section 2 for the right leg and its image on the left have identical cost, hence their unique minimizing slopes yield a parallelogram. Uniqueness follows from strict convexity of the square-root term, and coercivity from the positive height and nonnegative supporting offsets. Reflecting coordinates if needed, let d=(c,s)=(cosθ,sinθ), u=(−s,c), h=a's+b'c. An optimal right support normal has positive dot product with d. If it supports an edge, the possible normals are (1,0) and (0,1); the half-perimeters are respectively (h+a')/c and (h+b')/s. The first equals b'+a'(1+s)/c≥a'+b'+a's, and the second equals a'+b'(1+c)/s≥a'+b'+b'c. Outside the clusters both are at least a'+b'+b'δ/2>3.

If the right support normal instead selects a unique vertex v, first-order stationarity of 2F(slope)+h√(1+slope²) requires slope/√(1+slope²)=2u·v/h. The two off-diagonal vertices are extreme in the u direction, making this impossible at finite slope; the southwest vertex cannot be supported by a normal having positive dot product with d. The only remaining vertex is v=(a'/2,b'/2). Put f=(b'c−a's)/(a's+b'c)=(b'−a't)/(b'+a't), where t=tanθ. The outward normal angle for the stationary slope is α=θ−arcsin f, strictly increasing from −π/2 to π as θ runs from 0 to π/2, because f decreases strictly. The northeast vertex is admissible exactly on the closure of the single interval with 0<α<π/2. This entire closed interval is outside the two axis clusters: at t=δ=1/100, f>.9>s, hence α<0; at t=1/δ=100, f<−.9<−c, hence α>π/2. At either endpoint the stationary line instead touches an edge (normal (1,0) or (0,1)), so the edge formula above applies. In the interval, the half-perimeter from the stationary leg is exactly 2d·v+√(h²−(2u·v)²)=a'c+b's+2√(a'b' sc), with no extra term. It is concave in θ: the first two terms are positive in this range with negative second derivative, and the last is a positive multiple of √(sin 2θ), which is concave by composition. Its minimum on the interval occurs at an endpoint, both already known to exceed 3. This also excludes all northeast-stationary rectangle covers outside the axis clusters.

Therefore the perimeter of any K cover outside the clusters exceeds 6. From Part I the horizontal/perimeter candidate of K has perimeter below 6: p<0 and √(1+p²)<1−p. Thus all global minima of both objectives lie in one of the two clusters, and Part I determines the unique minimizing direction within each.

## Part III. Compare the two axes, including strictness

Set p=−3ε/(1−2ε), q=−2ε/(2−3ε); q is the perturbed right-leg slope after transposition. Part I yields

- Horizontal minimum area: 2+p/2; vertical minimum area: 2+2q.
- Horizontal minimum perimeter: 5+p+√(1+p²); vertical minimum perimeter: 4+2q+2√(1+q²).

The vertical area is strictly smaller because 2q−p/2 has signed numerator ε(−2+7ε) after multiplying by the positive denominator 2(1−2ε)(2−3ε). For perimeter, P_H≤6+p+p²/2, whereas P_V≥6+2q. We have p+p²/2≤−3ε+8ε²<−(21/10)ε<2q, proving the horizontal perimeter is strictly smaller. All comparisons are rational except the explicitly bounded square roots.

The minimizing horizontal trapezoid is bounded by y=0, y=1, x=0, x=2+py, and the minimizing vertical one by x=0, x=2, y=0, y=1+qx. Both have strictly positive bases and nonparallel legs, because each perturbed slope is nonzero. Therefore allowing parallelograms or limiting triangles makes no difference to the example; both optimal undirected parallel-base orientations are unique and perpendicular. This attains the maximum angle available between two unoriented lines.

## Optional smooth-shape robustness

Although not needed for the maximum (convex polygons are allowed), arbitrarily close to π/2 is still possible for smooth strictly convex inputs. Approximate this K in Hausdorff distance by smooth strictly convex bodies, using convolution of its support function on the circle with smooth approximate identities and a vanishing disk term. For sufficiently small distance the approximants contain a fixed disk. A uniform bound on the optimum area then bounds the containing bodies' diameters (convex hull of that disk and any remote point has area linear in the distance), and a uniform bound on perimeter likewise bounds diameter. Area/perimeter and support directions pass to subsequential limits for these compact convex covers. Covers touching K can be made feasible for an approximant by adding a vanishing common outward relaxation to the same four supporting lines; these remain proper trapezoids for the particular optimal covers proved above. Consequently every cluster point of the approximating optimal sets is an optimal cover and base orientation for K, so all their optimal area directions approach vertical and all optimal perimeter directions approach horizontal. No exact smooth attainment or classification of all maximizers is asserted.
