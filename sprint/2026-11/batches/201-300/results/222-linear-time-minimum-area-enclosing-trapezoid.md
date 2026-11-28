# Linear-time minimum-area enclosing trapezoid

**Source:** [Original problem](https://mathoverflow.net/questions/442153/smallest-trapeziums-containing-a-given-convex-n-gon).

**Status: complete proof for Nandakumar's linear-time area question.** A minimum-area circumscribed trapezoid of an input convex n-gon in cyclic order is found in O(n) exact arithmetic operations (real RAM with square roots, or constant-degree algebraic output). Parallelograms are included. The only case in which a minimum over the triangle completion can be triangular is an input triangle. No perimeter, isosceles, or direction-comparison claim is made.

## Source and priority

The area part of [Nandakumar, MathOverflow 442153 (March 2023)](https://mathoverflow.net/questions/442153/smallest-trapeziums-containing-a-given-convex-n-gon) expressly asks whether the minimum containing trapezoid can be found in time linear in the number n of convex hull vertices. At least one pair of parallel sides is meant; Nandakumar accepts the triangle degeneration when the input is a triangle. Joseph O'Rourke's answer proves that with fixed bases one can make both other supporting sides flush and suggests an O(n³) search; it does not supply the middle-chord rotating event sweep. Standard [Toussaint 1983 rotating calipers](https://www-cgrl.cs.mcgill.ca/~godfried/publications/calipers.pdf) addresses rectangle and other different constraints.

A [2016 Math.SE answer](https://math.stackexchange.com/questions/1924405/what-properties-will-a-minimum-enclosing-trapezoid-over-a-set-of-points-have/1924454) does claim O(n), but asserts it suffices to try the n base directions parallel to hull edges without justification. The exact pentagon below disproves that restriction, so this is not a correct earlier resolution. Targeted searches of the exact question and related computational-geometry literature returned no correct exact-linear algorithm for this constraint. This is a bounded priority check, not proof of novelty.

## 1. Exact fixed-direction problem: a middle chord

Let K be the filled input polygon with nonempty interior, and d a unit vector along the two prospective bases. Let u=R(d), where R is a counterclockwise quarter turn. Set
```
h_− = min_{v∈K} u·v,   h_+ = max_{v∈K} u·v,
w = h_+−h_− > 0,        m = (h_+ + h_−)/2,
L_d = {x: u·x=m}.
```
Any circumscribed trapezoid with base direction d can be intersected with the tight strip h_−≤u·x≤h_+ without increasing its area or losing K. Its two nonbase supporting half-planes are unchanged; the tightened figure is a trapezoid, possibly a triangle if a base shrinks to zero. A tight trapezoid has area w times the length of its intersection with the middle line, because its slices parallel to the bases have affine length. It therefore has area at least w·length(K∩L_d).

This bound is attained. The middle line passes through int K, since it lies strictly between the parallel support lines. At each of its two boundary endpoints, choose an incident edge line of K and its inward supporting half-plane. Neither edge line is parallel to L_d: such a line through a middle-level boundary point would be a supporting line strictly between the parallel supports. The two half-planes bound opposite ends of the middle chord because each contains the relative interior of the chord. They therefore remain the designated left and right half-planes along the entire strip. Their allowed width is nonnegative at every level in the strip because K has a point on every level between its extrema. Thus their intersection with the strip is a bounded trapezoid (including the limiting triangle), attaining the lower bound. At a vertex either incident edge is valid. In particular,
```
F(d) = w · length(K∩L_d)
```
is exactly the least area for that fixed base direction, and the four supporting lines are easy to reconstruct.

## 2. Four monotone contacts and linear combinatorial complexity

Preprocess the cyclic list to delete repeated and collinear consecutive vertices, and use counterclockwise order, in O(n). Rotate the directed base vector d around one full turn, defining u=R(d) consistently. The extreme vertices a,b maximizing respectively −u·v and u·v advance monotonically around the boundary by the standard convex support-vertex scan; each makes a single traversal. At edge-flush ties use the pair just after the event. On each open angular interval where a,b are fixed, the middle line is the line through their fixed midpoint c=(a+b)/2 with direction d.

Let p_+ and p_− be the forward and backward endpoints of the middle chord, with the forward orientation given by d. On a subinterval where p_+ lies on a fixed oriented counterclockwise boundary edge e, write p_+=c+t d=X+s e with t≥0. For unit d(θ), differentiation and crossing with d gives
```
s' det(d,e) = det(d,t' d+t R(d)) = t.
```
The determinant det(d,e) is strictly positive: the chord enters the interior immediately on moving backward from p_+, and the polygon interior is to the left of e. Thus s'≥0. The backward endpoint follows the same argument with −d as its ray and likewise advances counterclockwise. This includes a stationary endpoint c on the relative interior of an edge. The midpoint of two different vertices cannot be a vertex of this strict-vertex polygon; if c is on the boundary it lies in some edge interior. No middle line can be a polygon support line, so an edge containing a chord endpoint is never parallel to it.

The support function values h_±, the middle line, and the oriented chord endpoints are continuous at **every** direction, including where a or b changes. For the endpoints, compactness ensures all limits are in the limiting polygon chord; each point in the relative interior of that chord lies in int K and is approximated by points of nearby lines in K, so the extreme coordinates converge to the correct limiting endpoints. A discontinuous choice of midpoint c along the same limiting line has no effect. Consequently the oriented endpoints never jump backwards at contact changes.

A careful winding argument bounds how many times the chord endpoints can advance. Fix o∈int K. At p_+, any outward supporting normal n has (p_+−o)·n>0 and d·n>0, the latter using the direction from the interior midpoint of the whole chord to p_+. Thus p_+−o and d are never opposite. Their continuously varying angular difference lies in a single branch (−π,π) and is periodic over one full d turn. Hence the polar angle of p_+−o winds exactly once, as does d; similarly for p_− with −d. Because the endpoints advance monotonically around the boundary, each advances through at most one boundary cycle. The four support/exit indices thus have O(n) total changes, including all ties, not merely O(n) changes per support interval.

## 3. Event implementation without angle calculations

Initialize direction d=(1,0). Scan all vertices to find both extreme support vertices, resolving ties in favor of the infinitesimal forward rotation (lexicographically compare the support value, then its directional derivative). Compute the chord endpoints and their incident edges from one pass through the boundary. A chord endpoint exactly at a vertex is assigned its outgoing CCW edge for the open state after that direction; it cannot remain fixed at a strict vertex through a positive angular interval, because c is not that vertex. Initialise four indices: the two extreme support vertex indices and the two exit-edge indices.

On a current open state, the next possible events are:
- **Support vertex advance:** the direction d perpendicular to the outgoing edge's outward normal, with the correct sign so u equals that normal for b, or −u equals it for a. More explicitly, if e is that outgoing directed edge, the candidate ray is −e for b and e for a.
- **Chord exit advance:** let V be the next CCW endpoint of the current exit edge and c the current fixed support midpoint. The candidate direction is V−c on the forward ray, or c−V on the backward ray. This is exactly the condition that V lies on the correctly oriented ray through c. Only a direction strictly ahead in this full-turn sweep can be a next event. If the exit lies at c on its supporting edge, any putative event requiring that edge to be tangent cannot occur before a support event, since the middle line crosses int K. A zero vector could be discarded until the next support change (impossible for a true polygon vertex here).
- **Chart endpoint:** introduce four coordinate-sector boundaries so each direction uses one bounded affine slope chart, and stop after one full turn.

Take the earliest cyclically forward contender by determinant and quadrant tests. All candidates are explicit nonzero vectors. The current state remains valid up to that event: until a support changes the line pivots at c, and each endpoint can leave its edge only through the next CCW vertex, whose time is given above. At a tie, advance every affected index, including an endpoint at a vertex when a support and exit event coincide. Continuity makes the limiting exit position the same before and after a support change, and monotonicity makes the outgoing edge the correct next edge. There are only constantly many candidate events per state and only O(n) individual advances total. At most one strict polygon edge per support can be tied at the same direction; two distinct parallel supporting faces may tie simultaneously and are handled together. Support changes cannot silently replace a chord endpoint by a nonincident edge. A full turn permits repeated representation of directed state index values modulo n, tracked by at most one wrap; using π instead is optional since F(−d)=F(d).

## 4. Exact constant-time optimum within a state

Let e_± be the fixed directed boundary edges with starts X_± on this state, and use *unnormalized* direction vector D in the direction of d. The signed chord parameters t_± with p_±=c+t_±D are
```
t_± = det(X_±−c,e_±) / det(D,e_±).
```
The Euclidean width is det(D,b−a)/|D|; the chord length is (t_+−t_−)|D|. Therefore
```
F(D) = det(D,b−a) · [
             det(X_+−c,e_+)/det(D,e_+)
           − det(X_−−c,e_−)/det(D,e_−) ].
```
Each chart parametrizes D as (±1,s) or (s,±1), |s|≤1, with a constant component of the appropriate sign. Thus F=N(s)/D_0(s) where numerator and denominator have degree at most 2. The denominators are nonzero on the entire state closure: if a limiting exit edge were parallel to the middle line, continuity and incidence would place that middle line on a support, contrary to its interior level. Formula also holds at a support tie by continuity, or by using the corresponding limiting a,b from the current side.

Evaluate the two state endpoints and every real root in the state of N'D_0−ND_0'. This derivative numerator has degree at most 2 because the cubic terms cancel. If identically zero just use an endpoint. Each state therefore yields its minimum and a minimizing direction with O(1) arithmetic/comparison/square-root operations. Store the best state and direction. Intersect the two retained edge support lines with the tight base lines to return up to four vertices; these are constant-size linear systems. The total cost, including preprocessing, is O(n) arithmetic operations, O(n) input storage, and O(1) extra working records once the cleaned cyclic array exists.

The operation count is for the real-RAM model, not a claim of input-bit-linear complexity. On rational input all combinatorial event directions are rational projective vectors; stationary directions satisfy linear or quadratic equations in a rational slope chart. Exact algebraic numbers of bounded degree suffice for all comparisons and the output (one can use quadratic expressions and compare candidate pairs at degree at most four).

**Degeneracy.** Were a globally optimal cover in the relaxed feasible set a triangle T strictly containing a nontriangular K, some vertex of T would be outside K. Cut off that vertex by the support line of K parallel to the opposite side of T. This is a strictly interior parallel cut with positive remaining height and positive new base length, gives a proper trapezoid covering K, and strictly decreases area. Hence a nontriangular input cannot have a degenerate optimum. If K itself is a triangle, K is the relaxed minimum by containment and is the limiting optimum if strict quadrilaterals are required. For the strict infimum, enlarge K slightly by intersecting a parallel strip with its two legs, taking the new short base just below the apex after scaling outward slightly about an interior point; proper covers approach K. Parallelograms are allowed without any special case.

## 5. Exact counterexample to restricting bases to hull-edge directions

Take the CCW pentagon K=[(1,6),(-2,-2),(-2,-8),(8,-1),(7,5)]. By the exact fixed-direction formula, the minimum area with those base directions is:
```
D               exact area
(-3,-8)         313159/3009
(0,-6)          305/3
(10,7)          145299/1340
(-1,6)          4087/35
(-6,1)          203145/1768
```
Their minimum is 305/3. The non-edge direction D=(1,29) yields 5034091/49525, smaller by 2852/148575>0. So *no* globally optimal trapezoid for this K has either parallel base aligned to a hull edge. This does not contradict O'Rourke's correct result about the two nonbase sides. To replay with only rational operations: for each direction D compute y_i=det(D,v_i) and z_i=D·v_i; interpolate z_i linearly along each edge crossing the middle height (max y_i+min y_i)/2. Then area is (max y_i−min y_i)(max z_cross−min z_cross)/(D·D).

Equivalent direct strict-trapezoid approximation for a triangular input: if its selected base is AB in direction d and its apex is C, replace C by the small segment [C−εd,C+εd] and take its convex hull with A and B. This gives proper trapezoids containing the triangle with areas decreasing to its area as ε↓0.
