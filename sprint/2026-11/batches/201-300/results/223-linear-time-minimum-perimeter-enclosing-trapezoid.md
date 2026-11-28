# Linear-time minimum-perimeter enclosing trapezoid

**Source:** [Original problem](https://mathoverflow.net/questions/442153/smallest-trapeziums-containing-a-given-convex-n-gon).

**Complete result for the perimeter part of Nandakumar's question.** A minimum-perimeter trapezoid containing a convex n-gon in cyclic order can be found in O(n) exact ordered-field operations and comparisons, with fixed-size algebraic output. No numerical approximations are required. The result allows parallelograms. Over the closure including triangles, the only input for which an optimum can have a collapsed base is a triangle, in which case the input triangle itself is the relaxed optimum. This is distinct from the separate minimum-area result.

## Scope and priority

The perimeter part of [Nandakumar, MathOverflow 442153 (2023)](https://mathoverflow.net/questions/442153/smallest-trapeziums-containing-a-given-convex-n-gon) asks for an algorithm linear in n for the minimum-perimeter enclosing quadrilateral having at least one parallel opposite pair. Joseph O'Rourke's answer only treats area, and Nandakumar explicitly points out that its leg-flushing argument does not apply to perimeter. [Mitchell–Polishchuk 2008](https://itn-web.it.liu.se/~valpo40/pages/MinPKgon.pdf) finds minimum-perimeter unrestricted k-gon enclosures in polynomial time and also handles specified sequences of angles; it does not impose only one pair of parallel opposite sides and does not give the exact linear trapezoid result. [Bousany–Karker–O'Rourke–Sparaco 2010](https://www.science.smith.edu/~jorourke/Papers/SweepTwiceFull.pdf) gives a linear algorithm and monotone contacts for the strictly smaller family of parallelograms. Searches on the exact trapezoid problem and these related papers found no correct prior exact linear algorithm; this is a bounded priority check, not a novelty guarantee.

## 1. Tight bases and two independent strictly convex optimizations

Let K be the input polygon, with positive area. Consecutive collinear or repeated vertices can be removed in O(n); use counterclockwise order. For a unit vector d directed along the bases let u=R d be its CCW quarter turn. Use h=h_+−h_−>0, m=(h_++h_−)/2, where h_+=max_{x∈K}u·x and h_−=min_{x∈K}u·x. By tightening both base lines to those support levels, any circumscribed trapezoid can only lose perimeter: the tightened convex polygon is contained in the original, and convex perimeter is monotone under inclusion (or apply the triangle inequality for the removed caps). A zero-width base is permitted in this relaxed argument.

Choose any c∈K on the middle line u·c=m; when the two support vertices a,b are fixed, use c=(a+b)/2. All points below are represented by x=d·(p−c), y=u·(p−c), so the bases are y=±h/2. Write the right leg as x=s_R y+t_R, the left leg as x=s_L y−t_L. For tight leg supports use
```
t_R(s_R) = max_{v∈K} (d−s_R u)·(v−c),
t_L(s_L) = max_{v∈K} (−d+s_L u)·(v−c).
```
The two tight support half-planes always define a valid bounded covering trapezoid in the strip, possibly with a zero-width base. Their allowed x interval is nonempty at every level because K has a point at every intermediate level and satisfies both constraints. Thus the two legs may be optimized independently: the sum of base lengths is 2(t_R+t_L), and the two leg lengths are h√(1+s_R²), h√(1+s_L²). Fixing the slopes, shifting either leg outward only increases the base-length sum, establishing tightness.

The right contribution is therefore the minimum over s∈R of
```
g_θ(s) = h√(1+s²)+2 max_{v∈K}(d−s u)·(v−c).
```
It is strictly convex in s (strictly convex first term, convex maximum of affine functions), and coercive since c∈K makes the maximum nonnegative. Hence it has a unique minimizing slope. The left is identical in the rotated frame (−d,−u), with the same c and h. The unique slopes are uniformly bounded over all directions, since w_min=min_θ h(θ)>0, g_θ(s)≥w_min√(1+s²), and g_θ(0)≤h_max+2 diam(K). The slopes depend continuously on θ: the expression with V measured in global coordinates, h√(1+s²)+2 max_v(d−su)·v+2sm, differs only by the constant 2d·c, and is continuous in θ and s; apply uniqueness and uniform compactness to sequences of minimizers. This handles even discontinuous choices of c along the same middle line at support events.

## 2. The nonbase support normals rotate monotonically

Let d(θ) rotate counterclockwise, and consider the right optimum on an open interval where the base support vertices a,b are fixed and the optimal right normal supports at a single fixed vertex v. Put
```
W=b−a,   Z=2v−a−b,   h=u·W,
X=d·W,   Y=d·Z,      f=(u·Z)/h.
```
Differentiating the strictly convex right objective in s gives its stationarity equation
```
s/√(1+s²) = f.
```
In this state |f|<1 since the slope is finite. Write k=√(1−f²)>0. The outward unit normal of the right leg is n=k d−f u, with continuous angular lift β=θ−arcsin f. Also u'=−d, so
```
f'=(fX−Y)/h.
```
Both a and b belong to K, and v supports n, hence n·(v−a)≥0 and n·(v−b)≥0. Equivalently
```
kY−f²h = n·Z ≥ |n·W| = |kX−f h|.
```
Therefore
```
k(fX−Y) ≤ f(kX−fh)−|kX−fh| ≤ 0.
```
It follows that f'≤0 and β'=1−f'/k≥1 on every open vertex-contact arc.

When n supports along an edge rather than a fixed single vertex, β is simply that edge's constant outward normal. These two descriptions give finitely many analytic pieces for β on any fixed-base-support interval; one justification is that the vertex-normal-cone and edge subgradient conditions below are bounded-degree semialgebraic conditions in any affine direction chart, and there are finitely many edges and vertices. At all breakpoints β is continuous by the slope argument above. Consequently β is nondecreasing on the full sweep. Moreover β−θ always lies in (−π/2,π/2) and returns to its initial value over a full turn, because the slope is periodic. Thus β winds exactly once. Apply the same proof to the left leg by using the frame rotated by π, with its own angular lift.

In total, each base support point advances monotonically through its usual n hull vertices; each leg normal visits each of the n edge normal rays and n intervening vertex normal cones at most once per full turn, in their CCW order. A direction state consisting of two base contacts and two leg features (each a vertex or flush edge) therefore changes only O(n) times, not once per leg feature for every base pair.

## 3. Exact constant-cost event sweep

It is enough to use four direction charts, with unnormalized D=(1,z), (−z,1), (−1,−z), (z,−1) respectively where z runs from −1 to 1 in each chart. In each, d=D/√(D·D), u=R d; a chart endpoint is an extra constant-count event. Below use the signed frame of the chosen leg, so for the left replace D,u by their negatives and exchange a,b when writing W=b−a to keep h positive.

**Leg state tests.** For each vertex v and known base pair, set q=u·Z. Its candidate optimal slope is q/√(h²−q²) when |q|<h. It belongs to the vertex-only open state exactly when the corresponding normal
```
d√(h²−q²) − u q
```
lies strictly inside v's outward normal cone (test by determinants against its two neighboring edge normals). This follows from the convex first-order condition; it only requires local features because the entire convex polygon lies behind the supporting lines in that cone. At cone endpoints a supporting edge is active too and we classify the state as an edge.

For a hull edge with nonzero outward normal N, unit n=N/||N||, and endpoints v,w, being the optimal flush leg is equivalent to
```
N·d>0, and h(−n·u) ∈ [min(u·Z_v,u·Z_w), max(u·Z_v,u·Z_w)].
```
Here Z_v=2v−a−b and Z_w similarly. Indeed s=−(N·u)/(N·d) is the slope with that normal, and the subgradient of the convex maximum term is the interval generated by its two active extreme endpoints. The displayed condition is exactly 0∈∂g_θ(s). Thus both contact types are characterized by constant-size expressions, not by a new maximization over all n vertices per event.

**Initial and next states.** Find the initial two base support vertices by one scan, resolving ties for the forward open state. Find each initial leg normal by scanning all n vertices and edges and the tests just given (use closed cone for this initial normal lookup including a tie). The first right-open feature follows by testing only the at most three features incident to that normal. Whenever a chart begins with angle at a hull normal, this one-sided test regards a flush edge as active for a right interval if its closed inequalities hold there; otherwise use the next vertex cone, since β cannot decrease. This handles an edge contacted at only one angle.

For each subsequent state, each base's next candidate angle is the usual normal of its next outgoing edge, or the chart limit. On the current fixed-base slab, to find the next event of a leg, follow the connected interval where its state test holds, beginning immediately to the right of the current angle. That interval cannot have a later disconnected reappearance because β is monotone and the state corresponds to a single normal ray or a single open cone. For a vertex the forward boundary can only be the next CCW edge normal. For a flush edge it can only be the neighboring vertex cone after that edge. The equality for a possible leg boundary is
```
h(−n·u) = u·Z_v
```
at the relevant cone endpoint/edge endpoint. In a chart write U=RD, Q=D·D=1+z², so the equality is
```
−(W·U)(N·U) = ||N|| (Z_v·U)√Q.
```
Squaring gives a polynomial of degree at most four, and the unsquared equality, sign, and forward state tests filter extraneous roots. Include both possible endpoint formulas if doing a uniform flush interval test. Tangential roots that leave the edge feasible on both sides are not real state exits. The polynomial cannot vanish identically: W·U and N·U are nonzero affine polynomials; if Z_v·U is nonzero, the factor 1+z² of the squared right side cannot divide their product squared over any subfield of the reals; if Z_v·U is zero it is immediate. Uniform slope boundedness rules out losing a valid branch at a zero denominator or at |q|=h before an actual transition.

Choose the earliest candidate among the two base events, two leg-state interval endpoints, and the next chart endpoint. At simultaneous events first advance all affected base support vertices, then use the continuous leg normals at the event with the outgoing base pair in the one-sided state tests. If the leg normal is inside a cone it stays there locally by continuity. If it is an edge normal, consider just that edge and its next vertex cone; pick the right-open feature, not an invalid zero-length interval. Normal monotonicity and continuity preclude skipping a positive-width cone. The next event and all tie tests take constant exact algebraic cost as described below. Tracking cyclic feature indices yields the O(n) event count. No per-base rescan is needed.

## 4. Constant-cost exact perimeter minimization per event interval

On a fixed contact state, the optimal contribution of a leg is explicit. In its signed frame:
```
Vertex v:  G_v = d·Z + √(h²−(u·Z)²).
Flush N:   G_e = (||N|| h + N·Z)/(N·d)
            for either edge endpoint v in Z.
```
The first follows by substituting the stationary slope into g_θ(s); the second by substituting s=−N·u/(N·d) and the support offset. Both evaluate continuously on each state's closed interval (using limiting contact formulas at ties). Their sum is the perimeter. At chart s/z endpoints or branch changes use either limiting state. Compactness ensures each closed state interval has a minimizing direction.

**Exact operation model.** The field of the input coordinates is an ordered subfield of R. We count ordered-field arithmetic and comparisons, permit output as fixed-degree algebraic data over that field, and do not claim a bit-linear implementation. In any chart the objectives and feasibility tests above use only constantly many polynomial relations of bounded degrees: introduce positive square-root variables with their equations, and clear only nonzero denominators with signs checked. State interval endpoints are chart/support rational slopes or a selected real root of one of the above quartics with its distinguishing root index/Thom data. Ratios, root signs, one-sided validity, and comparisons of two such endpoints use only fixed-size real algebraic queries. [Basu–Pollack–Roy, *Algorithms in Real Algebraic Geometry*](https://doi.org/10.1007/3-540-33099-2) provides fixed-variable, fixed-degree quantifier elimination and root sign procedures with bounded ordered-field operation count. Equivalently, eliminate each of the finite query templates once treating their coefficient tuples as free parameters; each instance is then a fixed Boolean combination of exact polynomial sign tests in a constant number of stored coordinates.

To see concretely why this is enough for global minimization, keep the best state descriptor found so far, not a growing symbolic expression. Comparing a new state with the stored one is the constant-template question “is there a z in the new closed interval whose perimeter is strictly below the perimeter at every t of the stored closed interval?” It introduces only two directions plus constantly many square-root variables and root endpoint definitions. Replace the best descriptor exactly when true. For the winning state, define z_* to be the least z in the interval at which the state perimeter is minimal; the same quantifier elimination on a constant template produces a fixed-size exact algebraic description of this unique number. By univariate root sign determination it may also be returned as a polynomial with a distinguishing Thom encoding. This avoids falsely assuming that the exact optimum is always expressible by square roots alone. Symbolic comparisons cost O(1) ordered-field operations per event and no algebraic degree grows with n: endpoints use only their own local coordinates and root index; two-state comparisons involve just two constant-sized records.

Recover d,u from z_* and evaluate the two support normals/offsets from the vertex or edge formulas. Intersect the two legs with the two base lines at u·x=h_±, which uses constant-size linear systems since leg normal dot d is nonzero. The four vertices can be returned as fixed-size algebraic expressions in z_* and the local rational/algebraic data. In addition to the cleaned input array, the sweep and comparisons require O(1) working geometry records. The total arithmetic cost is O(n).

## 5. Triangles, strictness, and what this does not claim

For full-dimensional nontriangular K, no minimum in the relaxed completion is a triangle T. Otherwise some vertex of T is outside K: if all three were in K, convexity would give K=T. Truncate that absent vertex by the parallel support line of K to T's opposite side. The cut is strictly inside the triangle, changes it into a proper circumscribed trapezoid, and strictly cuts perimeter by replacing the two nonzero removed side pieces by the chord joining their other endpoints (strict triangle inequality). Thus any optimum from the algorithm is proper unless K is triangular. When K is triangular, the input triangle is the relaxed optimum by containment. If strict four-sided trapezoids are demanded, convex-hull the two base vertices with a short segment at the apex height parallel to the base, extending on either side of the apex; these proper covers tend to the input triangle and its perimeter, so the same value is the strict infimum. Parallelograms are permitted throughout.

This does not assert a linearly computable perimeter optimum in a model that requires outputting an actual floating/scalar approximation of specified precision independently of input bit lengths, or that admits only square-root-expressible output. It asserts O(n) exact arithmetic decisions with a constant-size algebraic result. No isosceles-trapezoid, prescribed-aspect-ratio, or simultaneous area/perimeter orientation claim is made.
