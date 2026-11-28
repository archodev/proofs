# The widest quadrilateral in a diameter-one disk

**Primary source:** [Original problem](https://www.impan.pl/shop/en/publication/transaction/download/product/92128).

**Verified scope:** Lassak: exact width 4√3/9 with uniform upper for at most four vertices; the extremal kite lower bound was already published.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

---

# Lassak's widest quadrilateral in a disk, with equality

**Complete proof.** Marek Lassak, *Approximation of convex bodies by polytopes with respect to minimal width and diameter*, Colloquium Mathematicum 149(1), 21–32 (2017), DOI https://doi.org/10.4064/cm6856-7-2016, §1 just after Proposition 1.6, printed pp. 23–24, publisher PDF https://www.impan.pl/shop/en/publication/transaction/download/product/92128. The source asks whether the largest minimal width among at-most-four-vertex polygons in a disk of width (=diameter) 1 is 4√3/9=4/(3√3)≈0.7698 as fixed by the printed decimal and the displayed coordinates (the symbolic typography in the source text is ambiguous). The same source provides the sharp lower witness; the new part is the uniform upper proof. Searches for author/title/DOI/citation, .7698, the exact conjecture and "widest quadrilateral/quadrangle in a disk" found no later exact solution. This is not the different unrestricted problem of largest width among polygons of diameter 1. By the statement in Lassak citing Gritzmann–Lassak its value also equals the sharp guaranteed width ratio over centrally symmetric planar convex bodies; this is an immediate consequence of the same one result, not a separate count.

## 1. Reduce to four points on the circle

Scale to unit radius; divide widths by the disk diameter 2 throughout. Width is monotone under inclusion. Extend the four vertices radially from any interior point o to the circle. The new hull contains o: if o=Σ λ_i p_i and P_i=o+t_i(p_i−o), t_i≥1, then o=Σ (λ_i/t_i) P_i / Σ (λ_i/t_i). Each old p_i lies on [o,P_i], so the new hull contains the old. For a nondegenerate triangle, extend its three vertices then add any fourth distinct boundary point; a segment or point has width zero. Thus it suffices to prove the upper bound for strictly cyclic quadrilaterals.

For any nondegenerate convex polygon minimum width occurs perpendicular to one of its edges. Indeed between normals where a support vertex changes, directional width is a positive sinusoid u·(p−q) with second derivative minus itself, so the minimum in that interval is at an endpoint. Such endpoints are edge normals or their negatives. For a cyclic edge subtending half-gap a and the next arc half-gap b, the other vertex at cumulative angle a+2b to the edge midpoint has distance cos a−cos(a+2b)=2 sin(a+b)sin b from its line. The analogous predecessor formula uses the previous half-gap. This is valid even if one half-gap exceeds π/2 (the arc midpoint always gives the outward edge normal).

## 2. Four finite width expressions collapse to a one-variable maximum

Call the consecutive half-gaps a,b,c,d>0, so their sum is π. Relabel by rotations and reflections to arrange a≥c and b≥d: a reflection preserving one of the two opposite pairs as positions swaps the other two; combining with rotation by two can reverse either desired comparison. For positive x,y with x+y<π, sin x≥sin y iff x≥y, so the same inequalities hold for the sines. Set
    X=sin(a+b)=sin(c+d),   Y=sin(a+d)=sin(b+c).
Then X−Y=−2 sin((a−c)/2)sin((b−d)/2)≤0. (Use Y=sin(b+c).)

The four normalized widths associated to the four edges are
    max(X sin b,Y sin d),
    max(X sin a,Y sin c),
    max(Y sin b,X sin d)=Y sin b,
    max(Y sin a,X sin c)=Y sin a.
The third is at least the first, and fourth at least the second. Hence the normalized minimum width is the minimum of the first two maxes, i.e. the maximum of the four two-term minima made by selecting one term from each. Bound each minimum:

- The XX pair equals X min(sin a,sin b)≤sin(a+b) sin((a+b)/2).
- The YY pair is at most min(sin c,sin d)≤sin((c+d)/2)≤sin(π/4), since c+d≤π/2.
- The mixed pair min(X sin a,Y sin d)≤Y min(sin a,sin d)≤sin(a+d) sin((a+d)/2).
- The other mixed pair similarly uses Y=sin(b+c).

The elementary inequality min(sin r,sin s)≤sin((r+s)/2) for r+s<π follows by monotonicity of sine on [0,π/2] for the smaller angle. Finally for 0<S<π, set z=cos(S/2). Then
    sin S sin(S/2) = 2z(1−z²) ≤ 4/(3√3)=4√3/9,
with equality when z=1/√3. This establishes the upper bound since sin(π/4)<4√3/9.

For attainment take A0=arccos(1/√3), a=b=A0, c=d=π/2−A0. In the formula for the minimum of the first two maxes both X terms attain 4√3/9 and all other terms are bounded. In unit-radius Cartesian coordinates the same construction is Lassak's kite with right vertex U=(1,0), upper and lower vertices V=(−1/3,2√2/3), W=(−1/3,−2√2/3), and left vertex (−1,0). Scale each coordinate by 1/2 for the source's width-one disk.

## 3. Exact cyclic equality

In the canonical order equality holds exactly when a=b=A0, c+d=π−2A0 and c,d≤A0. Indeed equality in XX forces a=b and cos((a+b)/2)=1/√3. YY is strictly too small. In a mixed branch, e.g. min(X sin a,Y sin d), equality forces a=d=A0 with X=Y; equality in the sine identity for X−Y requires a=c or b=d. The first alternative would make all four half-gaps at least A0, impossible since A0>π/4. Thus b=d=A0, already included in XX. The other mixed branch is the same. The cyclic classification is Lassak's described one-parameter family, with the three fixed vertices U,V,W and the fourth moving on an arc between V and W.

## 4. Optional: all noncyclic maximizers as well

There are maximizing quadrilaterals whose fourth vertex is interior to the disk; the source used the word "inscribed" for the cyclic family. In the full contained formulation all maximizers are as follows, up to orthogonal orientation around the disk center. Keep U,V,W above. Write h=2√2/3 and the remaining point as D=(−1/3−u,y), u>0. Then D can be any point of the disk satisfying
    u/√2 ≤ h−y ≤ 5u/√2,
    u/√2 ≤ h+y ≤ 5u/√2.
This optional equality extension is not a separate solved conjecture.

**Why three fixed original vertices are necessary.** Maximal triangles have strictly smaller normalized width, at most 3/4. To see this, extend to a cyclic triangle; its three half-gaps sum to π and the width is the smallest of the pair products of their sines (by the chord formulas). The smaller two angles sum to ≤2π/3, and their sine product is at most sin²(π/3)=3/4. Hence the four-vertex hull cannot drop any vertex while handling a maximizing quadrilateral. For any interior-to-disk vertex p, extend it *alone* along the ray from a variable interior point o of the quadrilateral. The proof that the extended hull contains the old applies with other t_i=1. The boundary image varies over an open arc because o varies in an open set. Choose it so its circle angular distance from each previously boundary vertex is not 2A0 in either cyclic direction; only finitely many angles are excluded. Repeat for all originally interior vertices. Width stays maximal. By cyclic equality, three consecutive vertices of the final quadrilateral have two successive angular gaps 2A0; each of the three must have been originally on the circle because all pairs involving a moved vertex were barred. This proves the asserted fixed triple. There can be at most one originally interior vertex. If D is interior, choose the preceding extension origin inside triangle UVW and generically to avoid a gap 2A0 to its three vertices. Cyclic equality then forces the image onto the left arc between V and W, lying on the same respective sides of UV and UW as triangle UVW. That segment from o to the image stays in those two halfplanes, so D must be to the left of VW (otherwise it would be in triangle UVW). If D is on the circle the same assertion follows directly from cyclic equality.

**Why the two inequalities characterize D.** The edges UV and WU already have width at least 8/(3√3) in radius-one units by considering the fixed opposite vertex W or V. For edge VD put t=(h−y)/u≥0. In the strip width normal to VD the two candidates are U at distance F(t)=(h+(4/3)t)/√(1+t²) and W at distance 2h/√(1+t²). The analogous edge DW uses t'=(h+y)/u. If t<1/√2, the disk condition at D=V+u(−1,−t) gives
    u ≤ 2(ht−1/3)/(1+t²) <4/9.
The last expression is increasing on 0≤t≤1/√2. Hence t'=2h/u−t>5/√2. At this large ratio the farthest vertex for DW is U (since (4/3)t'>h), but F(t')<8/(3√3), a contradiction. By reflection t'<1/√2 is impossible as well. Therefore for each edge the farthest is U, and the two inequalities F(t),F(t')≥8/(3√3) are exactly t,t'∈[1/√2,5/√2] after squaring and factoring. Conversely, they ensure both other edge widths reach the optimum, so the stated region is sufficient. For example D=(−3/5,0) is a strictly interior fourth vertex attaining equality.
