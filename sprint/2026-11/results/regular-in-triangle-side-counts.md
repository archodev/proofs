# Exactly which regular polygons can maximize area in a triangle?

Primary source: Nandakumar R, “To find the Largest Regular n-gon contained in a given convex region,” MathOverflow 342037, September 19, 2019, https://mathoverflow.net/questions/342037/to-find-the-largest-regular-n-gon-contained-in-a-given-convex-region . **Answer to Question 2:** the possible side counts of a largest-area regular polygon in a triangle are exactly **3, 4, 5, 7, 9, 10, 11, 12, 13, 15**. All ten occur as a strictly unique optimal count; ties cannot introduce any other count. In particular the incircle never wins, and 15 is the sharp maximum side count. A general polygon extension addressing Question 1 is below; no claim to solve the arbitrary curvature oracle model. O'Rourke's posted response (2019) explicitly treats Question 3 and literature for fixed 3/4 only, not Question 2. The distinction matters: bounded maximizing side count uniformly across triangles is stronger than just saying that the incircle never wins.

Priority screen (2026-11-28): exact MO ID absent from prior project notes; direct canonical thread has just that answer. Targeted title/author/Question 2/largest regular polygon in a triangle/incircle/potential sharp cutoff searches produced old work on the largest inscribed equilateral triangle and square, exscribed/circumscribed problems, and regular polygons in fixed circles, but no exact classification of optimal count across triangle shapes. This is a private prior screen, not a universal priority guarantee.

## 1. Exact scalar formula for each n

Normalize the host triangle's inradius to 1 and put its incenter at the origin. Its three constraints are n_j·x≤1 with distinct outward unit normals in positive cyclic order. Name the three interior angles aπ,bπ,cπ, choosing the order by up to reflection so 0<a≤b≤c, c=1−a−b. The outward normal arguments in turns, with a suitable cyclic labeling, may be written
`t=(0,(1−a)/2,(2−a−b)/2)`.
Their positive dependence coefficients can be chosen as
`w=(sin(π b), sin(π c), sin(π a))`;
in fact w_0=det(n_1,n_2), w_1=det(n_2,n_0), w_2=det(n_0,n_1) and the exterior gaps are (1−a)π,(1−b)π,(1−c)π. Put λ_j=w_j/Σw_j.

A unit-circumradius regular n-gon with vertex-phase ψ has supports g_j=cos d_j, where d_j is the unsigned angle to its nearest vertex direction. For circumradius R, translate by x. The three constraints are n_j·x≤1−R g_j. A necessary condition is R Σλ_j g_j≤1. It is sufficient: choose x satisfying equality for the first two constraints (their normals are independent), and the third follows from the positive dependence and the stated weighted inequality. For given orientation, the maximum R is therefore 1/(Σ λ_j g_j). The weighted sum is a strictly concave function of phase between successive nearest-vertex branch changes, since all the cosines have positive value (angles absolute≤π/n≤π/3) and second derivative equal to minus their value. Thus the minimum over orientation is attained at a switch, with one triangle side normal centered between two adjacent regular vertex directions. Modulo rotations by 2π/n, there are only three such phases.

Write x_n=π/n, and at phase anchored by side i let
`d_ij = x_n·(1−2 dist(n(t_i−t_j), Z))`.
This expression for nearest-vertex displacement follows because the vertex phase is a half-step away from the aligned side normal i. Consequently, with S_n=sin(2x_n)/(2x_n),
`H_n = 1−max_i Σ_j λ_j(1−cos d_ij)`,
`A_n / π = S_n/H_n²`.
Here A_n is the maximum area for the regular n-gon in a triangle of inradius 1; A_infinity=π is the maximal disk area. All finite maxima are attained, including the optimal translation. The formula is symmetric under relabeling.

## 2. Uniform certified tail and degenerate corner

Any regular n-gon inside the triangle has an incircle of radius ≤1, so its area is ≤n tan(π/n). For n≥24 its area divided by π is at most T=tan(π/24)/(π/24) < 1.005750996562 using the checker, and T>1, also bounding the disk. This tail bound is decreasing in n: derivative of tan x/x in x has sign x−sin x cos x >0.

If b≤1/100, in the above representation the normals differ from one of the two horizontal orientations by at most (a+b)π≤π/50. The centered axis-aligned square of side 2/(1+π/50) is inside the triangle: its support in that direction is at most half this side times (1+π/50), using cos angle≤1 and |sin angle|≤π/50. Its area is above 7/2, since π<3.15 and 8·10^6>7·1063². Every n≥6 has area at most 6 tan(π/6)=2√3<7/2. Therefore the maximizing count is 3,4,or 5 in that corner, and the disk is also strictly worse. This separate branch avoids division by vanishing w-sum near the degenerate triangle.

## 3. Exact finite certificate for all triangle shapes

Run the [C++17 certificate](../replay/cert.cpp) with assertions enabled, from the replay directory. Recommended audit: `g++ -std=c++17 -O2 -fsanitize=undefined -fno-sanitize-recover=all cert.cpp -o cert && ./cert`.

The search is a **cover by proved boxes**, not point sampling. Start the single square [0,1/2]² covering every feasible (a,b) and split a failed box into four closed dyadic boxes. Boxes violating a≤b or a+2b≤1 are detected by simplified lower bounds and discarded (any not detected are harmless overcoverage). Boxes with upper b≤1/100 use §2. On every other box compute rectangle interval bounds for every w_j and angular expression; the box may be intersected with a≤b by the safe coordinate range bounds a≤upper_b and b≥lower_a. The dist-to-nearest-integer expression is enclosed using its 1-Lipschitz property and the exactly represented midpoint and radius of the interval. The sum of weight losses and their weighted mean are interval arithmetic, and maxima across the three possible phases use componentwise intervals. If a weight denominator cannot yet be shown positive, split the box. The interval for H_n can safely be intersected with [1/2,1] since all d_ij≤π/n≤π/3. All denominators used in area computation are positive. The stopping condition on a box is strict: the largest lower bound among n=3,4,5,7,9,10,11,12,13,15 exceeds the upper bounds of each excluded n=6,8,14,16,17,18,19,20,21,22,23 and the universal tail T. Thus every possible excluded count is dominated at every point in each certified box.

All interval arithmetic is exact, via signed endpoints in units 2^−40, exact 128-bit products/quotients and mathematically correct floor/ceil. For elementary trig, monotonicity of sin on [0,π/2], reflection sin(π−x)=sin x, and monotonicity of cos on the range used reduce interval sin/cos to endpoints. The recurrence evaluates twelve terms beyond the initial 1 of the alternating Taylor polynomials for cos and sinc, each with outward-rounded operations. The omitted term magnitude is at most (21/10)^26/26!<2^−40 (all arguments≤2π/3<21/10) and decreasing thereafter, so one extra endpoint unit suffices. For π, use 3.14159265358979<π<3.14159265358980. Independent exact bounds follow by applying alternating-tail bounds to Machin's identity π=16 arctan(1/5)−4 arctan(1/239), with 12 and 4 terms respectively, as the supplied Python arithmetic snippet verifies. We checked explicit 64-bit narrowing and ran with UBSan.

Complete replay: 7,805 visited nodes = 5,801 strictly certified leaf boxes + 53 analytically discarded or empty boxes + 1,951 split nodes. Maximum leaf depth 12. Minimum certified normalized area margin is at least 1,619,901/1,099,511,627,776 >0. The finite certificate never encounters its emergency cutoff (22).

## 4. Exact witnesses for all ten counts

The same interval checker compares each reported witness n against all other 3≤k≤23 and the global ≥24/disk tail. Inradius 1, angles shown as multiples of π/1000. Last column reports conservative convenient lower bound on the strict area gap divided by π.

| n | angles | normalized strict gap > |
|---|---|---|
|3|206,327,467|0.0788|
|4|45,278,677|0.0444|
|5|205,238,557|0.0849|
|7|165,355,480|0.0026|
|9|95,316,589|0.0069|
|10|191,401,408|0.0011|
|11|78,267,655|0.0041|
|12|161,339,500|0.0037|
|13|75,224,701|0.0089|
|15|70,194,736|0.0024|

All are genuine nondegenerate triangles. The source's suggested isosceles triangle template cannot characterize possible n because many n including 6 and every n≥16 are universally excluded. The exact covering proof and ten exact witnesses fully answer the sharp interpreted Q2.

## 5. An additional exact finite bound for any polygon (supplementary)

For a convex polygon C with m sides, normalize its largest inscribed disk to radius 1 at zero. Every original facet's offset is at least 1. Align one side normal of a regular n-gon to one host facet normal. For the relative (turn) phases α_1,...,α_{m−1} of all other facet normals, simultaneous pigeonhole approximation of 5α_j by Q=20 boxes in each coordinate gives 1≤q≤20^(m−1) with dist(5q α_j,Z)≤1/20 for every j. For n=5q, the nearest regular vertex direction to every facet normal makes angle at least 0.9 x from it, x=π/n. Consequently the centered regular n-gon of circumradius sec(0.9x) fits, by the host offsets≥1. Its area divided by π is at least sinc(2x)/cos²(0.9x) ≥1+x²/20. Here sinc(2x)≥1−2x²/3 and cos²(0.9x)≤1−0.81x²+(0.9x)^4/3 by alternating Taylor; since x²≤(π/5)²<2/5, their difference exceeds x²·(0.81−2/3−0.9^4(2/5)/3)>x²/20. Since cos²≤1, the quotient gap is at least as big. Thus the disk is never optimal in a polygon. For every n≥5 the ordinary incircle upper bound tan(π/n)/(π/n)≤1+(π/n)² follows from sin x≤x, cos x≥1−x²/2, and (1+x²)(1−x²/2)≥1 for x²≤1. Therefore no n>25·20^(m−1) can maximize, comparing against our explicit witness n≤5·20^(m−1). This gives a finite exact search domain for algebraic polygon inputs, with no claim of efficiency in m. For each fixed n, standard real-algebraic optimization can decide feasibility for a given R and optimize it: use variables for center, radius and unit rotation (u,v), fixed algebraic coefficients e^(2πik/n), and each vertex–facet halfplane containment inequality. Translation and rotations are unrestricted. An arbitrary convex compact body C of inradius r has A_n→πr² by the regular n-gon lower bound inside its largest disk and circumscribed regular n-gon upper bound n r² tan(π/n). Thus a finite maximizing side count or the disk always suffices for existence when n=infinity is permitted; the disk itself supplies the no-finite-optimum example in the arbitrary-body scope.


## Original blog companion: infinitely many strict oscillations (same source bundle)

Nandakumar's original 2019 post https://nandacumar.blogspot.com/2019/09/largest-regular-polygons-that-fit-into.html separately wonders whether the consecutive differences of A_n can change sign arbitrarily many times. The MO answer exhibits a small finite nonunimodal pattern in the equilateral triangle, but an exact formula proves infinitely many oscillations for this very shape. The t_j are spaced 1/3 turn and λ_j=1/3. If 3 divides n, all d_ij=x_n at a side-flush phase, so A_n=n tan(π/n)>π. Otherwise every side-flush phase has one d=x_n and two d=x_n/3, so H_n=(cos x_n+2 cos(x_n/3))/3. For n≥4, H_n≥1−(11/54)x_n²>0, whence H_n²≥1−(11/27)x_n². But sinc(2x_n)≤1−(2/3)x_n²+(2/15)x_n⁴ < 1−(11/27)x_n² since x_n²≤π²/16<1. Thus A_n<π whenever 3 does not divide n, and every positive multiple of 3 from 6 onward is a strict local maximum between consecutive subdisk values. This is an explanatory supplement, not an additional tally.
