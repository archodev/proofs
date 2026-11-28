# Exact convex Heilbronn constant for seven points in a unit square

**Primary source:** [Original problem](https://arxiv.org/html/2611.33233v1#S5).

**Verified scope:** Trela's exact C₇ in strict convex position is 1/[2c(c+1)²] with c=2cos(2π/7); not unrestricted seven-point Heilbronn.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Exact convex-position Heilbronn optimum for seven points in a square

## Result and scope
For the unit square Q and exactly seven points in strictly convex position,
    C₇(Q)=1/[2c(c+1)²]=0.0794168018485…,
where c=2 cos(2π/7), equivalently the unique root >1 of c³+c²−2c−1=0. This answers the n=7 case of Trela's arXiv:2611.33233v1 §5 last question between successive multiples of four. It is not the unrestricted seven-point Heilbronn optimum. The constancy of convex-heptagon minimum at a cyclic ear is Trela's Lemma 2.1, also prior as Zeng–Lu–Dehbi–Chen–Wang Prop.1, DOI 10.1007/978-3-030-41258-6_23. Goldberg's historical unrestricted conjectural value 0.079416 is already this construction numerically; the new contribution is the sharp global upper bound with the convex-position restriction, not the construction alone.

## Reduction to equal ears inside the same container
Given any strictly convex heptagon H with minimum doubled triangle area d>0, consider cyclically labeled heptagons inside H with all 35 increasing-order triple determinants at least d. This is a nonempty compact subset of H⁷, and all its elements are strictly convex with the given cyclic order. Pick one of minimum hull area. If the ear centered at vertex p_i has doubled area strictly greater than d, move p_i a small positive fraction of the way toward p_(i+3) (indices modulo 7). Strict convexity persists by openness. The central ear remains strictly above d for small displacement. The only other affected ears are those centered at i−1 and i+1. Their area determinants vary linearly on the move; at its target p_(i+3) they are positive ordered triple determinants of the original polygon, hence at least d (each consists of distinct vertices in the indicated cyclic order). Thus their areas stay at least d even when a tied ear remains exactly tied. All other ears are unchanged, and the ear lemma gives all 35 triple bounds. The moved vertex lies in the hull of H and its previous hull shrinks strictly in area (the original extreme point is absent, and small inward motion cuts off a positive-area cap). This contradicts the minimum-area choice. Hence all seven ears equal d in this optimized subpolygon.

This inward perturbation is essentially Zeng et al., Prop.2; the compact minimum choice replaces an informal repeat-until argument and does not require strict increase of adjacent tied ears.

## Two edge normals suffice for the enclosing parallelogram
For a nonzero linear form ℓ let W(ℓ)=max_P ℓ−min_P ℓ. A parallelogram enclosing P with independent normals u,v has area at least W(u)W(v)/|det(u,v)|. For fixed u, replace v by v+t u: its determinant with u is fixed, and W(v+t u) is convex piecewise linear in t, tending to infinity in both directions because W(u)>0. Choose a minimizer at a breakpoint (if a flat minimum interval, choose an endpoint). A breakpoint means that a maximum or a minimum supporting vertex changes, so this chosen v+t u is normal to a polygon edge. Now fix this normal and repeat the same operation on u. It retains the first chosen edge normal and makes the other one also an edge normal, while never enlarging area. It therefore suffices to lower-bound circumscribed parallelograms with two distinct edge normals. The corresponding chosen edges have cyclic separation 1, 2, or 3 after choosing which is the starting edge.

## Exact upper bound for all heptagons
Apply the equal-ear reduction; write p₀,…,p₆ counterclockwise. Apply an affine transformation of determinant 1/d sending p₀,p₁,p₆ to (0,0),(1,0),(0,1). This is possible because their oriented determinant was d. The original unit square maps to an enclosing parallelogram of area 1/d, and every doubled ear area is now exactly 1. We will show every enclosing parallelogram of such a normalized shape has area at least J₀=c(c+1)². Since normalization can be carried out after cyclically relabeling either selected edge as edge 0, no location of the first edge has been assumed.

The remaining coordinates necessarily have the following form:
    p₂=(1+a,1), p₃=(a y,y), p₄=(z,b z), p₅=(1,1+b).
The first and last two ear identities give these formulas, with a,b>0 because p₃,p₄ lie in the strictly positive quadrant bounded by the two edges incident to p₀. Strict triple orientation gives y>1 via det(p₃−p₂,p₆−p₂)=(1+a)(y−1), and z>1 via det(p₄−p₁,p₅−p₁)=(1+b)(z−1). Also det(p₃,p₄)=(ab−1)yz>0, so p=ab>1. Put s=a+b, A=b(a+1), B=a(b+1). The central two ear equations read
    (p−1)yz + y + z − A z = 1,
    (p−1)yz + y + z − B y = 1.
Hence y=A t, z=B t for t>0. With J=(a+1) b z=ABt, using AB=p(p+s+1) and A+B−AB=(1−p)(p+s) yields
    J[J−(p+s)]=p(p+s+1)/(p−1).

Take e₀=p₁−p₀=(1,0); its normal width is at least b z. For a second edge e_j=p_(j+1)−p_j the determinant of these normal covectors in absolute value is |e_(j,y)|. Difference determinants with any two vertices give valid lower bounds on the second width. For the three cyclic separations:
* j=1: e₁=(a,1); the projection difference from p₁ to p₅ is det(e₁,p₅−p₁)=a(1+b)=B≥a+1 since p>1. The quotient by |e_(1,y)| is just B. Area ≥ b z(a+1)=J.
* j=2: e₂=(a y−1−a,y−1); the projection difference from p₂ to p₆ is (a+1)(y−1), whose quotient by |e_(2,y)| equals a+1. Area ≥ J.
* j=3: e₃=(p−1)t(−a,b). The projection difference from p₃ to p₀ is (p−1)t B y=(p−1)t J; dividing by the vertical component gives J/b. Area ≥ z J>J.

Now bound J. At fixed p, it is the positive root of a monic quadratic whose nonleading coefficients are both strictly decreasing functions of s, hence J increases with s. By AM–GM, s≥2√p. Put r=√p>1 and replace s by 2r to lower-bound J by the positive zero of
    X² − (r²+2r)X − r²(r+1)/(r−1).
Set J₀=c(c+1)². The exact cubic identity
    (r−1)J₀² − (r−1)(r²+2r)J₀ − r²(r+1)
      = −(r−c)²[(J₀+1)r+J₀²/c²]
follows by expansion modulo c³+c²−2c−1=0. Equivalently the left cubic has a double root at c by that relation, its leading coefficient is −(J₀+1), and its constant coefficient is −J₀², yielding the displayed factorization. Thus the quadratic evaluated at J₀ is nonpositive for r>1. Its roots have opposite signs, so its positive zero is at least J₀. This holds for every normalized candidate, hence the original enclosing transformed unit square of area 1/d has area ≥ J₀ and the original minimum triangle area ≤1/(2J₀).

## Exact construction meeting the bound
In normalized coordinates take, with c as above,
    (0,0), (1,0), (c+1,1), (c(c+1),c+1),
    (c+1,c(c+1)), (1,c+1), (0,1).
Its consecutive edge vectors satisfy e_(i−1)+e_(i+1)=c e_i by the cubic, and e₀=(1,0), e₁=(c,1) have determinant 1. This is an affine image of a regular heptagon: the unit successive edge directions of a regular heptagon obey the same recurrence with c=2cos(2π/7); their first two vectors determine an orientation-preserving linear map to e₀,e₁. Hence the displayed vertices are strictly convex and every doubled ear area equals 1 (also follows by taking determinants in the recurrence). The ear lemma makes the minimum triangle area exactly 1/2 before scaling.

The strip coordinates y and v=−x+y/(c+1) have widths c(c+1) and c+1 respectively on these points, and their covector determinant has absolute value 1. For v its minimum and maximum are −(c+1)+1/(c+1) and 1/(c+1), explicitly on p₂/p₃ and p₆. The identity needed to check p₃ ties p₂ is (c²−1)(c+1)=c. Thus an enclosing parallelogram has area c(c+1)²=J₀. Affinely map this parallelogram onto the unit square to obtain the construction with minimum area 1/(2J₀). Equivalently use x_i=(cos(2π i/7)+cos(π/7))/(1+cos(π/7)), y_i=1/2+sin(2π i/7)/(2 sin(4π/7)), which gives the reflection-symmetric orientation found by the independent numerical probe.

## Priority and limits
Trela primary: https://arxiv.org/html/2611.33233v1#S5, v1 in the source still asks the between-multiples question. The 2019/2020 Zeng et al. source explicitly lists 0.079416 as Goldberg's old candidate for unrestricted H₇, improved in that problem to 0.083859; its main theorem concerns hull-area normalization, not the enclosing unit square in convex position. Goldberg was reported as proposing, not proving, the affine-regular candidate, which was false without convexity. Targeted exact numerical, exact title, and journal queries found no matching theorem giving the all-convex-heptagon upper bound. Sites titled “Convex Heilbronn” may mean the optimizable convex container, not mutual convex position; their 1/9 configuration has a central point and is a different result. No claim is made here for n=7 in a different fixed container, any larger n between multiples of four, or the unrestricted H₇.
