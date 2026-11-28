# A pentagon requiring three affinely equivalent convex pieces

**Source:** [Original problem](https://mathoverflow.net/questions/515243/to-partition-convex-polygonal-regions-into-least-number-of-mutually-affine-equiv?r=31).

Primary source: R. Nandakumar, [MathOverflow 515243](https://mathoverflow.net/questions/515243/to-partition-convex-polygonal-regions-into-least-number-of-mutually-affine-equiv?r=31), first remarks. The explicitly asked existence (“I don’t know if there can be convex n-gons for which n−2 triangles is the least possible”) is affirmative. The polygon
P = conv{ (0,0), (3,0), (3,1), (1,3), (0,2) }
requires exactly three mutually affinely equivalent convex pieces. Source comments guess algebraically generic pentagons/hexagons but do not prove either. Searches on 2026-11-28 found no exact proof/witness; they find isometry partitions (e.g. MO 370302), equal-area/perimeter partitions, and unrelated convex minimum partitions. This note is separate from any nonconvex two-piece result.

Pieces are positive-area convex polygons, intersections of interiors are empty, and covering is exact. Affine equivalence means any invertible affine map, of either orientation. Triangulation yields the upper bound n−2, so only two pieces need excluding (a one-piece decomposition is the whole input, hence tautologically equivalent to itself; as the source's n−2 question is meaningful, its “partition” must mean at least two proper nonempty pieces; see below).

## Geometric reduction

A two-piece convex partition is exactly a straight split: by convex separation, one line weakly separates the two full-dimensional pieces. Because their union is P, the pieces equal the intersections with its two closed half-planes. The common chord has distinct endpoints on ∂P, and separating interiors forces its open interval into int P.

Let e be the number of chord endpoints in the interiors of sides. At each such point two new true corners arise; at each endpoint already a vertex, the original true corner is split into two true corners. Thus the total number of true piece corners is 5+2e+(2−e)=7+e. Affine equivalence forces equal counts, so e=1 and both pieces are quadrilaterals. If the vertex endpoint is A, followed cyclically by B,C,D,E, the other endpoint must be the relative interior of the opposite edge CD. Otherwise varying numbers of intervening original corners give unequal counts. Write X=(1−t)C+tD, 0<t<1. The only candidates are U=(A,B,C,X) and V=(A,X,D,E).

## Exact certificate

For a CCW quadrilateral Q=(Q₀,Q₁,Q₂,Q₃), let wᵢ(Q) be the positive doubled area of the triangle omitting Qᵢ, taken in cyclic order. Any affine equivalence maps true vertices cyclically or anticyclically and scales all these areas by the same absolute determinant. Thus necessary conditions are a₀b_{j+s k}−a_k b_j=0 for k=1,2,3, where a=w(U), b=w(V), j∈{0,1,2,3}, s∈{1,−1}, and subscripts are modulo four. For each of the five choices of A, these three integer polynomials in t have gcd 1 for every one of the eight (j,s). Here are the raw polynomial vectors (two coordinates per row, rotations start with the displayed ordering of P):

a=(2t,8t,6t+3,3), b=(4−4t,2,6−4t,8−8t)
a=(4t,5t,t+2,2), b=(2−2t,6,9−3t,5−5t)
a=(2t,6t,4t+4,4), b=(6−6t,3,3,6−6t)
a=(6t,9t,3t+2,2), b=(3−3t,2,8−6t,9−9t)
a=(3t,3t,6,6), b=(2−2t,4,5−t,3−3t).

Reproducer (Python/SymPy; it recomputes the rows geometrically and confirms all 40 gcds):

```python
from sympy import Poly, expand, gcd, symbols
P = [(0,0), (3,0), (3,1), (1,3), (0,2)]
t = symbols('t')
def area(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def w(Q):
    return [expand(area(Q[(i+1)%4],Q[(i+2)%4],Q[(i+3)%4]))
            for i in range(4)]
# Positive determinant for each cyclically ordered triple proves strict convexity.
from itertools import combinations
assert all(area(P[i],P[j],P[k]) > 0
           for i,j,k in combinations(range(5),3))
count=0
for i in range(5):
    A,B,C,D,E=P[i:]+P[:i]
    X=tuple(c+(d-c)*t for c,d in zip(C,D))
    a,b=w([A,B,C,X]),w([A,X,D,E])
    for sign in (1,-1):
        for j in range(4):
            f=[Poly(a[0]*b[(j+sign*k)%4]-a[k]*b[j],t)
               for k in (1,2,3)]
            assert gcd(gcd(f[0],f[1]),f[2]).monic().as_expr() == 1
            count += 1
print(count) # 40
```

Hence no two-piece convex partition is affinely equivalent, and three is the minimum nontrivial count. Zero-area pieces and collinear subdivision labels do not create additional true vertices. A classifying algorithm, arbitrary-order generic result, and allowance of nonconvex pieces are separate.

## Wording issue

Any convex input is itself a single convex piece and one piece satisfies mutual equivalence vacuously. Taken wholly literally with one trivial piece allowed, the optimization is always 1. The author's stated upper bound and existence question unmistakably signal exclusion of the trivial unsplit whole; the example directly answers the intended nontrivial convention, and does not rely on the loophole.

## Further: a generic strictly convex pentagon requires three pieces

The exceptional affine-splittable pentagons are contained in a proper real algebraic subset of the open set of strictly convex CCW vertex lists. For each of the 40 cut/correspondence types let F₁=a₀b_{j+s}−a₁b_j and F₂=a₀b_{j+2s}−a₂b_j, polynomials of degree at most two in t and with polynomial coefficients in all ten host coordinates. A common finite root forces the fixed-degree (2,2) Sylvester determinant to vanish, even if one polynomial has lower degree. The determinants for all 40 are nonzero simultaneously at another integer pentagon, namely (0,0),(9,0),(15,11),(7,12),(0,8). At that test pentagon both F₁,F₂ have degree two in each case, and their resultants modulo 101 are as follows. Within a row, entries run j=0,1,2,3 for s=+1, then j=0,1,2,3 for s=−1; rows cyclically rotate the test pentagon:

41 87 23 27 66 63 38 52
24 67 96 99 35 57 75 82
80 69 12 14 83 47 52 24
87 2 9 63 41 95 94 33
76 54 13 37 47 18 9 14.

To replay, use the prior code with this test pentagon and replace the gcd assertion by checking f[0].degree() == f[1].degree() == 2 and int(f[0].resultant(f[1])) % 101 != 0. A common cut parameter forces at least one of these 40 nonzero-polynomial determinants to vanish. The product is nonzero, so its real zero set is nowhere dense and has Lebesgue measure zero. In particular algebraic independence of the ten vertex coordinates suffices. This proves the generic pentagon guess explicitly made in source comments, but does not establish genericity at arbitrary order.

## Further: generic two-piece obstruction for every n≥5, and generic hexagon sharpness

Here “generic” means outside a proper algebraic subset in the 2n real coordinates of a cyclically ordered strictly convex n-gon, so this set contains an open dense subset of full measure. Normalize a common m-gon piece template by sending three of its true corners to (0,0),(1,0),(0,1), leaving 2m−6 template parameters. The placement of the first tile uses six affine-map parameters. When two endpoints of a shared interface are genuine vertices in both pieces, the affine placement of the second tile, with those two images fixed, has two parameters (image of a third vertex away from the cut line). If an endpoint of that interface is in the interior of a side of P and exactly two pieces meet there, their boundary-adjacent vertices must lie on the same outer side line. This cuts the attachment to one parameter: call the shared endpoints P₀,P₁ and let W be the unknown image of the third template vertex. The second piece's adjacent boundary vertex at P₀ has the form P₀+a(P₁−P₀)+b(W−P₀), where b≠0 since the corner is genuine. Prescribing that vertex to lie on the already placed adjacent outer edge from the first tile sets it to P₀+λZ for known nonzero direction Z, and gives W by rational formulas in known parameters and λ.

For two tiles, straight-cut corner counting at general order is 2m=n+2+e, where e∈{0,1,2} counts open-side endpoints. Thus the parameter count is 2m+2 if e=0, and at most 2m+1 if e≥1 by the preceding attachment. For n≥5 each count is less than 2n: when e=0, m≥4; when e=1, m≥4; when e=2, m≥5. Each host corner is one of the tile corners, and the template corner correspondences and choice of host corners form a finite discrete set. Its 2n coordinates are therefore rational functions of fewer than 2n free variables in every pattern, hence algebraically dependent. Taking the product of one nonzero vanishing polynomial per pattern proves the claim. This is a generic two-piece result only for n≥7, where it does not itself rule out three or more pieces below n−2.

For a hexagon, also rule out three pieces generically. Use the planar subdivision graph with interior and boundary atomic edges, discarding straight subdivision labels of degree two. Denote by v the number of interior vertices, b the number of non-corner boundary vertices, e the number of interior edges, and f the number of flat (π-angle) incidences of a tile at an interior vertex. Euler gives e=v+2. Each interior vertex has degree at least three, and contributes at most one flat incidence, so f≤v. Interior edges form a simple graph: a straight segment with a given pair of endpoints is unique. Let e_II count edges with both endpoints interior. Summing the internal vertex degrees gives 3v≤2e, hence v≤4; more precisely 3v≤e+e_II, so e_II≥2v−2. This contradicts e_II≤binom(v,2) for v=2,3. If v=4, then e=e_II=6, so no inner edge touches the outer boundary. In that event one tile contains the entire outer boundary, since nothing can change the incident tile, and by convexity that tile is all of P. Thus v≤1.

Every boundary angle incidence is a true corner (a flat boundary node would have no internal edge and was discarded), so counting corners gives 3m=6+b+2e−f=10+b+2v−f. The patterns and parameter counts are:

- v=0: e=2, so b≤4. The corner count forces m=4,b=2. Two straight cuts only meet if they have a shared boundary endpoint; their tile dual is a tree. At least one of the two distinct open-side endpoints is incident to a single cut (both being incident to two would make the cuts identical). Root the dual at an incident tile and attach across that cut first. The template uses two parameters, first placement six, second attachment one by the boundary collinearity argument, third attachment two: eleven in all.
- v=1,f=0: the three inner edges make a genuine Y with junction O and boundary endpoints P₁,P₂,P₃. Now b≤3 and the count gives either b=0,m=4 or b=3,m=5. Each tile placement is uniquely fixed by O and its two interface endpoints, which are three noncollinear genuine vertices. Thus ten parameters suffice when m=4 (two template parameters plus eight coordinates). For m=5, at P₁ use the collinearity of the outer adjacent edges of the two tiles touching there. Fix the four template parameters and O,P₁,P₂ (six coordinates), thereby placing the first tile between P₁,P₂. The other tile's outer-boundary vertex next to P₁ is an affine combination of O,P₁,P₃ with nonzero coefficient on P₃ (that vertex is not on its interface O P₁). That vertex must lie along the already fixed first tile's adjacent outer-edge line. One scalar along that line determines P₃ by a rational affine equation. This again uses eleven parameters.
- v=1,f=1: the three inner edges make a T, O strictly between P₁,P₂ on the through-chord, and P₃ on the stem. The count with b≤3 forces b=1,m=4. Fix P₁,P₂,P₃ (six parameters) and O on P₁P₂ (one parameter). Two true-corner tiles are fixed by their three noncollinear interface points each. The flat tile attaches across the full chord P₁P₂, using two more parameters. With the two template parameters, the count is eleven.

The finite-pattern rational parametrization argument again gives a nonzero exceptional polynomial in twelve host coordinates. No case involves an infinite combinatorial family; the incidence drawings are just two chords, Y, or T, finitely chosen piece vertex correspondences, and a finite way of taking the six host vertices from their corners. Hence generic hexagons cannot be partitioned into two or three equivalent convex polygons. Triangulation gives exactly four. The two generic theorems prove, in particular, the pentagon/hexagon intuition in Steven Stadnicki's source comment, not an arbitrary n−2 generic theorem.
