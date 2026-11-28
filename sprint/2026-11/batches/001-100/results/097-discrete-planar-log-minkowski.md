# An exact algebraic construction for the discrete planar logarithmic Minkowski problem

**Primary source:** [original statement](https://cccg-wads-2025.eecs.yorku.ca/CCCG_2025_Open_Problems.pdf).

**Scope:** CCCG Question 1, the constructive planar problem: exact finite algebraic solver for prescribed facet normals and positive areas, plus separate closed formula for two antipodal pairs. Not the all-dimensional problem.

**Replay:** [097-proof-block-1.py](../replay/097-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

Primary task: Joseph O'Rourke's [CCCG 2025 Question 1](https://cccg-wads-2025.eecs.yorku.ca/CCCG_2025_Open_Problems.pdf), pp. 371–372: given unit facet normals and positive requested triangle areas, construct a convex polygon containing 0 with those facet normals and cone areas, or decide no such polygon. Sharpening: characterize actual positive vectors in Baumbach's [cone-volume set](https://arxiv.org/html/2601.13159v1), not just its convex hull. The result below is a constructive algebraic criterion for all planar inputs, using one univariate resultant and univariate gcd/root tests; it is not a short family of geometric inequalities.

Sources/scope: Zhu's known general-position theorem gives existence for all positive vectors when no normals are antipodal. Liu–Lu–Sun–Xiong solved quadrilaterals (survey in [Baumbach–Chen–Henk, arXiv:2610.21533v1](https://arxiv.org/html/2610.21533v1), Theorem C and Appendix A); the same October paper proves planar fibers have semialgebraic dimension at most one using the rational shooting recurrence below, and proves generic finiteness for irreducible U, leaving Conjecture 1.1 (all dimensions). The new pole/divisor theorem below proves its entire planar instance, not the full all-dimensional conjecture; crucially it also makes the geometric existence problem decidable by a single explicitly specified zero-dimensional algebraic test even at critical and nongeneric data. The earlier 2506.15370 semialgebraic description is not being claimed as new.

## 1. Data, exact support model, and positivity

For a positive-area polygon using exactly the prescribed distinct normals u_i (cyclic counterclockwise), positive masses γ_i imply all supporting distances h_i>0, hence origin interior. Reject fewer than three normals, duplicate outward directions under the one-facet-per-item convention, or failure of positive spanning; the last condition is equivalent to every cyclic angle gap α_i from u_i to u_{i+1} lying in (0,π). Arrays are cyclic modulo m. Put a_i=1/det(u_i,u_{i+1})=csc α_i>0 and b_i=cot α_{i-1}+cot α_i. The symmetric cyclic operator L is
  (Lh)_i=a_{i-1}h_{i-1}+a_i h_{i+1}−b_i h_i.
The adjacent intersection vertices v_i of u_i·v=h_i and u_{i+1}·v=h_{i+1} satisfy v_i−v_{i-1}=(Lh)_i J u_i with J rotation by +90°. This follows by resolving the other line's coordinate along J u_i. In particular L kills both translation coordinate vectors (u_i·t). Setting c_i=2γ_i, the polynomial equations are h_i(Lh)_i=c_i.

Conversely if h>0 solves these equations, all edge lengths Lh_i=c_i/h_i are positive. For each i, walk from v_i along subsequent oriented edges to v_{i-1}; the projection of each edge on u_i equals −(Lh)_j sin(angle(u_i,u_j)), nonpositive until opposite direction and nonnegative after. Start and finish both at height h_i, so all vertices and edges remain in the i-th inner halfplane, with strictness away from the i-th edge (there is a strictly negative step at the start and a positive final step because adjacent gaps<π). Each such supported segment is an edge of the convex hull of vertices; the hull equals the intersection of its facet halfplanes. Therefore the construction gives exactly all normals, origin interior, and cone areas h_i(Lh)_i/2=γ_i. This also handles triangles (m=3) and nonconsecutive antipodal pairs.

## 2. Main theorem: no complex curve through any real solution unless two antipodal pairs

Let Z={h∈ℂ^m: h_i(Lh)_i=c_i for all i} with all fixed c_i>0. A planar positively spanning distinct U is reducible precisely when it consists of two antipodal pairs (its only possible proper direct sum decomposition is as two independent lines, each positively spanned by exactly the two unit signs). If U is irreducible, no irreducible complex algebraic curve in Z can contain a real affine point. Consequently all real solutions, and in particular the desired positive realizations, are isolated complex-algebraic points and finite. Isolated-point affine Bézout gives at most 2^m real solutions as an optional global bound.

Suppose an irreducible affine complex algebraic curve C⊂Z is nonconstant. Use the smooth projective normalization of its closure. All coordinates h_i are meromorphic there and each nonconstant coordinate has at least one pole. At any point where all coordinates are bounded they extend and none is zero, by h_i(Lh)_i=c_i. Thus all coordinate zeros occur at points where some coordinate has a pole. At such a place take local uniformizer z, maximum pole order k>0, and leading vector v_i=lim z^k h_i. For every i with v_i≠0 the equation forces (Lv)_i=0.

**Translation leading vector excluded.** If Lv=0, v is (u_i·t) for t∈ℂ², because the cyclic homogeneous recurrence has at most two independent solutions and these translation vectors are two independent solutions. Since L is symmetric, summing (u_i·t)(Lh)_i gives 0. But \sum_i c_i (u_i·t)/h_i has leading term z^k\sum_{v_i≠0} c_i≠0: terms with v_i=0 are identically zero, and every other term has leading coefficient c_i. Contradiction. This argument includes translations with one or two zero leading coordinates.

**Leading support consists of one or two open semicircles with the same antipodal boundaries.** On any maximal cyclic block of nonzero v_i, its left and right neighbouring coordinates are zero (if support all, Lv=0 already excluded). At the block's beginning match its leading coordinate and the left zero to a complex translation u_i·t (adjacent normals independent). The homogeneous recurrence on the complete block then matches through its right zero, so the two boundary normals are perpendicular to a common nonzero t and hence parallel. If they are the same index, all other indices form the block and this is a global translation, excluded. With distinct boundary indices they are antipodal, the block fills the intervening open semicircle, and its values are a nonzero multiple of the positive sine measured from the boundary. There can be at most two cyclic blocks, and if two their two disjoint semicircles have the same antipodal endpoints p,q. Positive spanning ensures both open semicircles between p,q have at least one normal.

Let s^± be the vectors equal to positive sin(angle from p) on the indicated open semicircle, zero on its complement and endpoints (on the negative half use −sin(angle)). A direct recurrence substitution gives Ls^±=e_p+e_q: in the interior it is a translation, and adjacent sine divided by the angular-gap sine is 1 at each endpoint. Write v=λs^+ + μs^−, with one or both of λ,μ nonzero. If λ+μ=0 it is a translation excluded above. Thus (Lv)_p=(Lv)_q=λ+μ≠0, and h_p,h_q have zeros of exact order k with leading coefficients c_p/(λ+μ), c_q/(λ+μ). Dotting Lh with either s^± gives the exact half-sine identity
  \sum_{i on side ±} c_i s_i^±/h_i = h_p+h_q.
On each active side the leading left side is z^k C_±/λ_±, where C_± is that side's cone mass in c units. Consequently one active side forces c_p+c_q=C_active, and both sides force c_p+c_q=C_++C_− (sum the two corresponding equalities after multiplying by λ,μ).

**No intermediate poles and no other zeros.** If an inactive side has some pole of lower order ℓ∈(0,k), take its own maximum lower order. The same block argument restricted to this half-circle (with endpoint boundary values 0) forces every interior coordinate to have order ℓ and leading multiple ν s^±: the only possible antipodal boundaries within this closed half-circle are p,q themselves. Its half-sine identity left side then has exact leading order z^ℓ C_±/ν, nonzero, incompatible with RHS of order k. Thus all inactive coordinates are bounded; their two neighbours are bounded too, so their equations force nonzero finite limits. At this place, precisely p,q have zeros of order k; all coordinates on one or two full open semicircles have poles of order k; all others are finite and nonzero.

**Divisor balance almost rules out the curve.** Let r count antipodal pairs of U. For each pair i let B_i be the sum of k over its places with both active sides, and S_i the sum over places with a single active side; write B=\sum B_i, S=\sum S_i. Some place exists, so B+S>0; r=0 is already impossible. For any absent-antipode index h_j has no zeros anywhere and hence no poles, so is constant, never active. For antipodal pair i, the sum of zero orders of the two meromorphic coordinates is 2(B_i+S_i), while their sum of pole orders is 2(B−B_i)+(S−S_i): for any other pair's place exactly two or exactly one of this pair's coordinates are on active sides. Divisors have degree zero, giving
  4B_i+3S_i=2B+S,
hence (4−2r)B+(3−r)S=0. Cases r=1 or r≥4 are impossible. If r=2, S=0, so a both-active place forces all nonendpoint normals to be paired (no unpaired can be active). This is precisely the reducible four-normal case. If r=3, B=0 and each S_i=S/3>0.

**In r=3 all normals are paired.** Otherwise fix an unpaired normal. At every place this normal must be inactive, so for each pair j the only possible active side is the one opposite it. Order representatives of the three axes by angles θ_0<θ_1<θ_2 in [0,π); let σ_j∈{+1,−1} identify active side by the sign of det(u_j,·). For each individual representative i its zero degree is S/3, so exactly one of the other two pairs' active sides contains it: each category has weight S/3, all its places now have the same side. Since sign det(u_j,u_i)=sign(i−j), for i=0 this forces σ_1≠σ_2, for i=1 σ_0=σ_2, for i=2 σ_0≠σ_1. Hence sign pattern alternating (+,−,+) or (−,+,−). But an unpaired normal's orientations relative to the three axes in [0,π) have at most one change (restrict its own angle to that interval and use the sign of angle difference, or negate all signs if its angle is in the other half). Inactive signs would also alternate, contradiction.

**Last r=3 case: a real point is impossible.** Any three lines in RP¹ can be sent by a real invertible linear map to the three lines of the regular hexagon, with normals transformed contragrediently. Explicitly maps of the first two vectors determine the map up to scale of either image; choose their nonzero ratio to send the third line to its assigned third line. Supporting h_i are independently multiplied by positive real normalization factors, and cone areas by the common positive determinant of the geometric map. This gives an isomorphism respecting real solutions, cyclic order up to reversal/permutation, and vanishing/pole orders. In equally spaced normal order the equations become
  h_i(h_{i-1}+h_{i+1}−h_i)=A_i>0.
Every place at infinity still has a single active side of two adjacent poles, two antipodal zero endpoints, and two inactive finite h_i. The alternating sum T=\sum_{i=0}^5(-1)^i h_i has no pole at any place: rotating indices, suppose zeros h_0,h_3, poles h_1,h_2. Then h_2−h_1=A_1/h_1−h_0 tends to 0. The other terms of T are bounded. Therefore T is constant on the compact curve. At such a place the inactive limits h_4,h_5 satisfy h_4(h_5−h_4)=A_4 and h_5(h_4−h_5)=A_5, so T²=(h_4−h_5)²=−(A_4+A_5)<0, impossible if the curve has a real affine point. This closes the proof.

The induced theorem says every positive realizable planar γ has finite fiber iff U irreducible. In the reducible case below the nonempty positive fiber is exactly a 1D width family. It does not settle Conjecture 1.1 in higher dimensions.

## 3. Explicit necessary-and-sufficient construction for all planar data

**Reducible U:** two antipodal pairs ±u,±v. Put S=\sumγ. A solution exists exactly when γ_u+γ_{−u}=γ_v+γ_{−v}=S/2. Indeed widths W_u,W_v give parallelogram area W_u W_v/|det(u,v)| and each opposing facet pair has half this cone area. Conversely choose arbitrary W_u>0, W_v=S·|det(u,v)|/W_u, and assign h_u=W_u γ_u/(γ_u+γ_{−u}), h_{−u}=W_u−h_u, and analogously for v. These give every solution.

**Irreducible U, explicit one-resultant test:** start r_0=x,r_1=y and for i=1,…,m−2 form in the field of rational functions
  r_{i+1}=(b_i r_i−a_{i−1}r_{i−1}+c_i/r_i)/a_i.
The recurrence itself is known from October paper §3. Record its domain D≠0 by multiplying all denominators actually used, and the numerators divided by on each forward step; use reduced rational functions but do not silently restore previously excluded poles. A candidate will be kept only if D(x,y)≠0 and every r_i(x,y)>0. If any recursive dividend r_i is identically zero, the algorithm rejects (it cannot equal a positive h_i). Closing numerators F,G respectively come from substituting all r_i into h_0(Lh)_0−c_0 and h_{m−1}(Lh)_{m−1}−c_{m−1}; clear denominators, but require recorded domain and those denominators nonzero.

If one closing numerator is identically zero then there is no feasible real point: a second nonconstant polynomial through such a point would have a complex irreducible curve through it; if both vanish identically any line through the point within the rational domain gives a curve; a nonzero constant second numerator simply forbids it. If both are nonzero, compute H=gcd(F,G) in the ambient coefficient field, and replace by F/H,G/H. This cannot drop a feasible real point with H=0: any such point lies on an irreducible complex curve component of H; the rational recurrence is defined at the point, its image and closure give a nonconstant curve in Z through the real point (projection to x,y is inverse), ruled out by Section 2. This includes real acnodes or complex-conjugate branches whose only real point is isolated. Conjugate complex factors of real input polynomials come in pairs, so computing a gcd over the coefficient field captures all common complex curve components (equivalently gcd commutes with extension of characteristic-zero fields up to units).

If either reduced numerator is a nonzero constant then reject. If both reduced numerators are independent of y, coprimality means no common root and reject. Otherwise their y-resultant R(x) is a nonzero univariate polynomial; every common zero projects to one of its roots. For each positive real x-root, specialize and compute the univariate gcd in y, or take roots of the nonzero specialized polynomial if the other vanishes identically. The two cannot both vanish identically, since then both reduced polynomials would be divisible by x−root over ℂ. Positive real y-roots giving all r_i>0 and in recorded domain are exactly the feasible supports. Construct polygon by Section 1. If none pass, the given data cannot be realized. The conjunction of these finite univariate checks is the necessary-and-sufficient test, not numerical optimization or simply invoking unrestricted CAD. It handles e.g. m=3, arbitrary antipodal coincidences of nonadjacent normals, several or repeated roots, and degeneracy of the closing resultant before gcd removal. For m=3 one may also use the familiar unique, explicitly determinate triangle shape: every C_i/total target is the barycentric coordinate of the origin relative to vertex opposite facet i, and scale sets total area.

Arithmetic model: exact finite implementation for real algebraic unit normal components and γ (rational included), whose ordered real algebraic field supports exact arithmetic, gcd, resultant and sign/root isolation. Coefficients need no trig oracle: use det and dot products for csc/cot. Positive root expressions are defined by real algebraic isolation. For arbitrary exact real data this is a mathematical criterion in the real-arithmetic model with exact polynomial root/sign operations (not a computability guarantee for arbitrary uncomputable real inputs). Uniform scaling is optional: normalized Baumbach slice is S=1.

## 4. Exact replay: arbitrary antipodal and a genuinely shared closure component

Take U=((1,0),(3/5,4/5),(−3/5,4/5),(−1,0),(−5/13,−12/13)). Both triples (u_0,u_2,u_4) and (u_1,u_3,u_4) positively span, verified by positive consecutive determinants, so all five directions are of Baumbach's triangle type and the closed convex hull of the normalized cone-volume set is the whole simplex. There is one antipodal pair.

For c=2γ=(2,5/4,5/4,7/6,13/6), the gcd is 1 and the resultant up to nonzero scalar is
x³(x−1)(x+1)(124693632 x¹²−579571664 x¹⁰+622537696 x⁸−889258343 x⁶+5162182272 x⁴−6810656256 x²+7739670528).
The degree-12 factor has Sturm variation 6 at both 0+ and +∞, so x=1 is the only positive x-root. The specialized gcd is y−1. The recurrence yields h=(1,1,1,1,1) and exactly the polygon vertices (1,1/2),(0,5/4),(−1,1/2),(−1,−2/3),(1,−3/2).

For the same U and c=(3/5,4/15,4/15,3/5,4/15), the normalized masses lie in the simplex interior but are not realizable. The resultant up to scalar is x³ times the degree-14 polynomial
2583984375 x¹⁴+6105312500 x¹²+4841068750 x¹⁰−211307500 x⁸−1964861625 x⁶−885362400 x⁴+787188780 x²+416649744.
Its Sturm variation is 7 at both 0+ and +∞; the only nonnegative x-resultant root is 0 and thus no feasible x. Also independently excluded by the antipodal section inequality (sqrt(γ_p)+sqrt(γ_q))²≤sum γ, which follows by concavity of parallel section lengths and minimizing over the positive two support fractions. Here both γ_p,γ_q=3/10, giving 6/5>1. This example separates the actual set from Baumbach's polytope.

The shared-closure-component case really occurs in irreducible data. Use regular hexagon normals and equations h_i(h_{i−1}+h_{i+1}−h_i)=1 (i.e. each original γ_i=1/√3). The two unreduced closing numerators have common nonconstant factor
  H=1+2(x−y)²(xy−1)².
The raw y-resultant is identically zero, even though a polygon exists. Removing H gives resultant −(x−1)(x+1)(3x²+1), unique positive x=1, and the specialized gcd is y−1, furnishing the unique positive solution h_i=1. The discarded component is an actual complex curve but has no real points, illustrating why the finiteness theorem is stronger than the known dimension bound and why naive resultant shooting is insufficient.

Degree is singly exponential in m for the explicit elimination: if d_i=max total degrees of numerator and denominator of r_i, then d_0=d_1=1 and d_{i+1}≤2d_i+d_{i−1} by using common denominator N_i D_i D_{i−1}. A coarse d_i≤3^i suffices; the two closing polynomial degrees are at most d_{m−1}+2 and 2d_{m−1}+d_{m−2}+1. Sylvester expansion gives resultant degree at most twice their product. No claim of a polynomial-time algorithm or of a simple inequality list; all required algebraic sign decisions are exact.

## 5. Complete positive escape-boundary theorem, independent of genericity

For fixed U, a positive target γ is the limit of cone-area vectors of realizable polygons with unbounded support vectors if and only if some antipodal pair p,q has γ_p+γ_q=(\sum γ_i)/2. (With normalized data divide each approximate polygon by the square root of its resulting area.) This also says the cone-volume map is proper over compact subsets of the positive target orthant away from those explicit hyperplanes, even for partially antipodal U. In particular, the positive closure of the actual cone-volume cone is the union of the actual cone and these explicit hyperplanes in the positive orthant.

Necessity: Suppose c^{(j)}→c>0 and solutions h^{(j)}>0 with max h^{(j)}→∞. Divide by maximal height and take subsequential leading vector v≥0 with max1. For v_i>0, (Lv)_i=0. A nonzero nonnegative translation vector is impossible since the normals positively span, so the same leading block argument as §2 gives antipodal p,q and one or both positive semicircle multiples. Since (Lv)_p=(Lv)_q is positive, h_p,h_q are O(1/max h). For every interior index on either side its positive term c_i^{(j)}s_i/h_i^{(j)} is bounded above by h_p^{(j)}+h_q^{(j)} by the exact half-sine identity. This forces each remaining height to be at least a positive multiple of max h, excluding an inactive side. Taking the same leading half-sine identities now gives c_p+c_q=C_++C_−, i.e. the half-mass condition.

Sufficiency: For positive c with c_p+c_q=C_++C_−, put v=C_+s^+ + C_−s^−, and fix w_p=c_p/(C_++C_−) and w_q=c_q/(C_++C_−). Solve (Lw)_i=c_i/v_i at every interior index of both sides. The symmetric Dirichlet block on a half-circle has kernel exactly the corresponding positive sine vector: the recurrence with zero left boundary is determined by the first interior entry, and sine supplies a nonzero solution with right boundary 0. Solvability follows because the dot product of c_i/v_i with that sine is 1, matching the endpoint contribution w_p+w_q=1. Choose either solution on each side and set h(t)=t v+t⁻¹w. For large t all h_i>0 and all (Lh)_i>0: at endpoints the lengths are t(C_++C_−)+O(t⁻¹), and on interiors they are exactly t⁻¹c_i/v_i. Thus actual polygons with unbounded h and h(t)_i(Lh(t))_i=c_i+O(t⁻²). This shows all such positive hyperplane targets are approached, including those not themselves realizable. Off them, a convergent positive target sequence cannot have unbounded supports; a bounded subsequence has a limit h>0 since h_i(Lh)_i stays positive and lengths are bounded, so it realizes the limit. Consequently away from critical values and these explicit hyperplanes the finite number of real positive branches is locally constant by the inverse function theorem and properness.

```python
import sympy as s
Q=s.Rational
x,y=s.symbols('x y')
def check(U,c=None,expected=None):
 n=len(U); U=list(map(s.Matrix,U))
 det=lambda u,v:s.det(s.Matrix.hstack(u,v))
 a=[1/det(U[i],U[(i+1)%n]) for i in range(n)]
 b=[a[i-1]*U[i-1].dot(U[i])+a[i]*U[i].dot(U[(i+1)%n]) for i in range(n)]
 if c is None:
  c=[expected[i]*(a[i-1]*expected[i-1]+a[i]*expected[(i+1)%n]-b[i]*expected[i]) for i in range(n)]
 print('c',c)
 h=[x,y]
 for i in range(1,n-1): h.append(s.cancel((b[i]*h[i]-a[i-1]*h[i-1]+c[i]/h[i])/a[i]))
 def cl(i):return s.cancel(h[i]*(a[i-1]*h[i-1]+a[i]*h[(i+1)%n]-b[i]*h[i])-c[i]).as_numer_denom()[0]
 F,G=cl(0),cl(n-1);H=s.gcd(F,G)
 F,G=[s.cancel(p/H) for p in (F,G)]
 R=s.factor(s.resultant(F,G,y)); print('gcd',s.factor(H));print('resultant',R)
 print('positive x isolations',s.Poly(R,x).intervals(inf=0,eps=Q(1,1000)))
 if expected:
  assert F.subs({x:expected[0],y:expected[1]})==G.subs({x:expected[0],y:expected[1]})==0
  out=[s.cancel(k.subs({x:expected[0],y:expected[1]})) for k in h]
  assert out==expected
  print('witness h',out)
 print('x=1 gcd',s.factor(s.gcd(F.subs(x,1),G.subs(x,1))))
U=[(1,0),(Q(3,5),Q(4,5)),(-Q(3,5),Q(4,5)),(-1,0),(-Q(5,13),-Q(12,13))]
check(U,expected=[s.Integer(1)]*5)
check(U,c=[Q(3,5),Q(4,15),Q(4,15),Q(3,5),Q(4,15)])
U6=[(1,0),(Q(1,2),s.sqrt(3)/2),(-Q(1,2),s.sqrt(3)/2),(-1,0),(-Q(1,2),-s.sqrt(3)/2),(Q(1,2),-s.sqrt(3)/2)]
# equivalent regular hex operator normalized directly, no radicals.
def canonical(A):
 h=[x,y]
 for i in range(1,5):h.append(s.cancel(h[i]-h[i-1]+A[i]/h[i]))
 f=s.cancel(x*(y+h[5]-x)-A[0]).as_numer_denom()[0]
 g=s.cancel(h[5]*(h[4]+x-h[5])-A[5]).as_numer_denom()[0]
 H=s.gcd(f,g)
 print('canonical regular hex c=',A, 'factor gcd',s.factor(H))
 print('resultant',s.factor(s.resultant(s.cancel(f/H),s.cancel(g/H),y)))
canonical([1]*6)

```

## 6. Signed solution count by antipodal mass chamber (optional further corollary)

For irreducible U, on positive regular target data outside the escape hyperplanes, the number of positive solutions is odd if all antipodal pair sums are strictly below half total mass, and even (possibly zero) if one pair sum is strictly above half total. Work with the polynomial map c_i=h_i(Lh)_i on the open cone h>0,Lh>0 and normalize \sum γ_i=1 when convenient. Properness on every open chamber was just proved. Its Brouwer degree is constant on each connected chamber, equal to the signed sum of Jacobians at regular values. In any exterior chamber choose the same offending pair with equal endpoint masses and total >1/2; this is inadmissible by the antipodal section inequality above, while all other positive masses can be chosen within the chamber. Thus degree is zero, and the regular count is even.

For the inner chamber with every antipodal pair sum <1/2, here is the coercivity extension of [Baumbach–Chen–Henk §4](https://arxiv.org/html/2610.21533v1#S4) for non-general-position U. Use their area-one, translation-centered manifold M_γ = {b>0: area(P(U,b))=1, Σγ_i u_i/b_i=0} and equivalent entropy ψ_γ on their open convex space quotienting translations and scaling. Originate at the unique maximizer of weighted log supports in each translation class. Thus Ψ_γ(b)=Σγ_i log b_i is at least Σγ_i log(b_i−u_i·t) for each interior test point t in P. Their Lemma 4.4 provides a C¹ homeomorphism to the quotient and identifies critical points with true realizations, plus Lemmas 4.6–4.7 give the Morse degree once sublevel sets are compact.

To prove compact sublevels, take a putative sequence in M_γ without a compact subsequence, and write P=P(U,b), d=diam(P). If d→∞, choose John ellipse E inside P with center t and P⊂t+2(E−t). Its major radius is between d/4 and d/2, and area(E) is in [1/4,1], so its minor radius is bounded below and above by fixed positive multiples of 1/d. Pass to a subsequence whose major axis tends to e and whose normalized convex bodies (P−t)/d converge to a segment on ℝe containing a centered segment of length at least 1/2. That limit's support is zero precisely in normals perpendicular to e. Such normals in U must form a full antipodal pair: indeed every P is the intersection of the halfplanes in U at their actual support values (which may shrink unused original bounds, without removing any P). If only one or no perpendicular normal were present, the limiting intersection would contain a fixed open disc satisfying all finitely many constraints with strict inequalities (take a sufficiently small interior point on the inner side of the sole zero-support line). It would then lie in all late normalized P, contradicting their areas 1/d². For all normals other than the pair, the John's ellipse has support from t ≥ fixed positive multiple of d. For the pair support from t ≥ fixed positive multiple of 1/d. Since b_i−u_i·t contains these supports, the entropy is ≥(1−2(γ_p+γ_q))log d+O(1)→∞.

If d stays bounded, t stays bounded because 0∈P, and the John's ellipse has inner radius bounded below by fixed positive constant (area and diameter bounds). Thus any original b_i→∞ also makes entropy tend to infinity at t, while all other terms are bounded below. Finally, a bounded b sequence with some b_i→0 cannot lie in M_γ under this bounded diameter condition: normalize the positive vectors (γ_i/b_i)_i by their maximum and take a nonzero limit λ≥0 with Σλ_i u_i=0. All normals with λ_i>0 have b_i→0; a full-dimensional Hausdorff limit of the area-one P's would be required to have all those nonpositive projections whose λ-weighted sum is zero, hence each is zero, contradiction. These cases prove compact sublevels. The October paper's index argument then yields signed Jacobian sum (−1)^{m+1} and odd regular count in this inner chamber. This is not the general-position assumption or an all-n extension, and it does not decide individual critical solutions in the exterior chamber (the resultant criterion does).

## 7. Exact complex critical case classification (stronger than needed for the real algorithm)

For irreducible U and positive data, Section 2 can be strengthened: the complex polynomial fiber contains a curve **if and only if** U consists of exactly three antipodal pairs and the masses are alternating constants A,B,A,B,A,B in cyclic order (the canonical area units multiply all by the same fixed positive factor). All such complex curves have no real point.

Necessity: By divisor balance only the fully paired r=3 case survives, all pole places single-side, and each pair occurs as zero endpoints at some place. In the regular-normal coordinates, alternating T has no poles and is constant as proved above. At a place where pair j vanishes, let C denote total c mass and Γ_j the pair mass. The active two masses sum to Γ_j by the half-sine identity, so the inactive two sum to C−2Γ_j; the equation for T gives T²=−(C−2Γ_j). Since each pair j occurs, their pair totals all equal Γ=C/3. For each pair both possible half-side sums then equal Γ: one is Γ from an actual place, and the two together sum to 2Γ. Therefore every two consecutive canonical c masses (the interior of the semicircle between adjacent antipodal boundaries) sum to Γ, forcing c_{i+2}=c_i.

Sufficiency: In regular-normal form write x_i=(h_0,h_2,h_4), y_i=(h_3,h_5,h_1) so x_i,y_i are opposite and each x_i's two neighbours are the other y's. Set X=Σx_i, Y=Σy_i, T=X−Y. The equations are
  x_i(Y−x_i−y_i)=A,  y_i(X−x_i−y_i)=B.
Pick T=±i sqrt(A+B), and let Y be a free complex parameter. Let x_1,x_2,x_3 be all three roots of
  P(z)=T z³ +(A+B−YT)z² + A(T−Y)z + A²,
and let y_i=B x_i/(A+T x_i). For large generic Y the roots are distinct: after dividing by Y, two are close to simple roots 0 and −A/T of the limiting quadratic −z(A+Tz), while the third grows like Y. None is zero or equals z0=−A/T, since P(0)=A² and P(z0)=Bz0². Vieta gives Σx_i=Y+T because A+B=−T². Also Σ y_i=3B/T+P'(z0)/A=Y, using P'(z0)=3A²/T+A(Y+3T). The cubic definition directly gives x_i(Y−x_i−y_i)=A, and A/x_i−B/y_i=−T then gives the other equation. Thus the choices satisfy the polynomial system for varying Y, producing a positive-dimensional complex fiber; algebraic roots and y_i vary on a finite algebraic cover of the parameter line. Their alternating T is purely imaginary and nonzero, so the curves have no real points. This removes even the need to infer whether a genuine shared factor can arise in irreducible data: excluding mere denominator artifacts, it occurs exactly in this explicitly classified positive-data case.

Symbolic replay further simplifies the common numerator factor in the alternating canonical case (up to scalar, with reduced rational forward recurrence):
  H=A²B²+(A+B)[xy(x−y)−Bx+Ay]².
For A,B>0 this printed common factor is strictly positive on ℝ². The classification above proves any other possible common factors cannot meet the recorded positive domain even if generated by denominator clearing; the resultant construction does not require relying on this symbolic factorization.
