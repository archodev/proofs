# Fair radial partitions can have disjoint sets of centers

**Source:** [Original problem](https://mathoverflow.net/questions/516538/on-fans-of-rays-that-convex-fair-partition-planar-convex-regions-2).

**Status: full affirmative solution of the main existential question, and of its current explicit example.** [Nandakumar, MathOverflow 516538](https://mathoverflow.net/questions/516538/on-fans-of-rays-that-convex-fair-partition-planar-convex-regions-2) asks whether one planar convex region can have fair fans of distinct orders with their entire source sets disjoint. An interior n-fan uses n rays and an exterior n-fan n−1, and all pieces are convex, equally sized by area, and equal by perimeter. The current live post specifies, separately, whether there can be one fair 4-fan and one fair 5-fan at different sources. It previously used orders 3 and 4, and Willie Wong noted the known ellipse example for the weaker coexistence version, prompting the author's revision. The earlier primary [Nandakumar arXiv:1208.6508](https://arxiv.org/pdf/1208.6508), Introduction and §4(2), likewise mentions the ellipse and asks more generally about distinct origins. Targeted searches surfaced neither the result for entire disjoint source sets nor the regular pentagon proof for the revised explicit example. Ordinary fair partitions, where the cut lines need not form a fan, are a different problem.

**The main example is the regular 1001-gon of circumradius 1.** Its only fair 1001-fan source is its center; it has fair 4-fans, but none is sourced there. This includes exclusion of all exterior competing fair 1001-fans, so it compares the entire two source sets, without needing to classify the other 4-fan sources. **The regular pentagon** also gives the current explicitly requested existence of a fair 4-fan and a fair 5-fan at different sources; no claim is made that all the pentagon's sources for those two orders are disjoint.

## 1. The only fair N-fan source for a regular N-gon, for N ≥ 1001

Put the center at O=0, let c=cos(π/N)≥.99 and k=sin(π/N)<.004. Write L=2k for one side length, T=NL for perimeter and A=cT/2 for area. The N equal sectors from the center aimed at the vertices are congruent, giving a fair N-fan.

### Interior

Suppose the source S is interior and r=|S|>0. Parametrize the polygon boundary counterclockwise by arclength x(t), extending periodically. The radial area in the sector between t and t' is
```
1/2 ∫_t^t' det(x(u)−S, x'(u)) du
  = (c(t'−t) − det(S,x(t')−x(t)))/2.
```
Indeed det(x,x')=c on each open side. For successive equal-area cut endpoints, lift t_0≤t_i≤t_0+T in their cyclic order. Because a single sector has area A/N=cL/2, the formula gives
```
|t_i − (t_0+iL)| ≤ 2r/c.
```
The boundary radius R(t)=|x(t)| is L-periodic and k-Lipschitz. On one side it is (c²+u²)^(1/2) in the tangent coordinate |u|≤k, with absolute derivative at most k. Thus each endpoint radius differs from R(t_0) by at most 2kr/c; any two differ by at most 4kr/c.

For comparison choose a far boundary interval on which ξ=x(t)·S/(|x(t)|r)≤−3/4 and a perpendicular interval (either one of its two components) on which |ξ|≤1/4. Each subtends an angular interval of length at least 1/2 radian at O: the lengths are 2 arccos(3/4) and 2 arcsin(1/4), respectively. These have boundary arclength at least c/2, since polar angle θ satisfies θ'=c/R²≤1/c along each side. The outward normal n to a side makes angle at most π/N with the position vector of any point on it, so |n−x/|x||≤2k. On both selected intervals, n·S/r≤1/4+2k<1/2. The side distance h=c−S·n is therefore at least 1/3. Each interval has S-radial area at least c/12, more than 2A/N (A≤π and N≥1001). Since consecutive cut endpoints in the cumulative S-radial measure are spaced A/N apart, each interval contains the entire boundary arc between two consecutive endpoints. Call these a far piece and a perpendicular piece.

Compare any ray endpoint in the far piece to one in the perpendicular piece. With both boundary radii set to the same R∈[c,1], the distances from S are bounded in opposite directions by (R²+r²+3Rr/2)^(1/2) and (R²+r²+Rr/2)^(1/2). The difference of these two bounds is at least cr/4: the difference of squares is Rr and the sum is at most 4. Restoring one endpoint's actual boundary radius changes its distance by at most 4kr/c, by the triangle inequality and the uniform endpoint radius comparison above. Each far radial side is thus longer than its paired perpendicular radial side by at least cr/4−4kr/c. The outer boundary arclength ℓ of either piece satisfies ∫h dt=cL, so ℓ≤3cL and |ℓ−L|≤rℓ/c≤3rL. Therefore the far piece perimeter exceeds the perpendicular piece perimeter by at least
```
r(c/2 − 8k/c − 12k) > 0.
```
This contradicts fairness at every noncentral interior source.

### Exterior (also boundary and infinity, if included)

Order the n−1 useful rays through the angular aperture of the polygon as seen from an exterior source. Their chord lines cut cumulative portions of areas iA/N. In particular the first cuts a cap of area A/N. For a finite external source every useful ray contains its full chord (the opposite ray cannot intersect the polygon), and the cumulative portion is the polygon intersected with a half-plane. Ordinary half-plane arguments also cover a boundary origin and parallel cuts, if those variants are included.

The first cap's cutting line must have outward signed distance greater than .9 from O. Otherwise the cap contains a rotated copy of [.9,.93]×[−.2,.2] in the inscribed disk: .93²+.2²<.99². Its area .012 would exceed A/N≤π/1001. The first cap is therefore in a rectangle of width .1 and height 2√.19, using the circumscribed disk. Its perimeter is at most 2(.1+2√.19)<2, by monotonicity of convex perimeter under inclusion.

For the chord indexed by floor(N/2), both complementary portions have area greater than 1, using A≥π(.99)² and N≥1001. Its unsigned distance from O is less than .5, since otherwise one portion lies in a disk cap enclosed in a rectangle of width .5 and height 2, with area at most 1. Consequently the length of this chord, already in the inscribed disk, is greater than 2√(.99²−.5²)>1.7. An adjacent piece has the entire chord on its boundary, and its remaining boundary path between chord endpoints has at least the same length; its perimeter exceeds 3.4. The two pieces have unequal perimeters.

## 2. No centered fair 4-fan for any odd regular N-gon

At the center equal area requires four equal outer boundary arc lengths, by constant inradius. The four perimeters are equal only if opposite radial lengths agree: r_0=r_2 and r_1=r_3. Measure arclength phase modulo a single side, normalized to [0,1). For N odd, successive phases advance by N/4≡±1/4 modulo 1. The radius is strictly decreasing from phase 0 to 1/2 and strictly increasing to 1, and its only equal distinct phases are reflections about 1/2. As opposite phases differ by 1/2, equality in the first pair forces phase 1/4 or 3/4 for the first ray. The other pair then has phases 0 and 1/2, hence distinct radial lengths. This excludes every centered fair 4-fan.

## 3. Off-center fair 4-fans on both the 1001-gon and pentagon

For odd N put one vertex at A_0=(1,0), and let B_0=(−c,0) be the midpoint of the opposite edge. These points lie on an axis of reflection symmetry. Take an interior source S on the segment OA_0, two rays along the axis in opposite directions, and an upper ray meeting the polygon boundary at P(S), chosen to split the upper half into equal areas. Take the fourth ray to be its reflection. Then the four areas are equal, each piece is convex (the relevant two rays make an angle at most π), and the reflected pairs already have equal perimeters. The difference between the two upper perimeters is
```
D(S) = |A_0 S| − |B_0 S| + arc(A_0,P(S)) − arc(P(S),B_0).
```
Here the arcs lie on the upper boundary chain, and both perimeters include the same radial length |SP(S)|. The boundary position P(S) is unique by the strictly advancing radial-area cumulative function on the upper chain for interior S. It is continuous there. At S=A_0 the corresponding area is flat on the initial incident side, where it is zero, then strictly increasing along the rest of the upper chain, so the endpoint still has a unique limit; continuity follows by compactness and the radial-area formula. At O equal areas give equal arc lengths and D(O)=1−c>0.

For N=1001 take a test point on the upper boundary at angle θ=3π/4 from positive x. For any boundary arc from angle 0 to θ, arclength is between cθ and θ/c, using dθ/dt=c/R² and c≤R≤1. With source A_0, the square-free formula from §1 gives twice the cap area up to this point at least c²θ−sinθ>π/2, since c≥.99 and θ=3π/4. This exceeds twice the required area A/4. Thus P(A_0) occurs before the test point along the upper chain, and the upper chain's entire arclength is at least πc. Hence
```
D(A_0) ≤ π(3/(2c)−c) − (1+c) < 0.
```
The intermediate value theorem gives D(S)=0 with S strictly between O and A_0. This and §§1–2 prove the main disjoint-source conclusion with N=1001.

For N=5 put c=cos36°=(1+√5)/4 and L=2sin36°. At S=A_0, the area up to the second upper vertex V_2 is the triangle A_0 V_1 V_2, of area sin72°−sin36°/2. It exceeds the required quarter area 5sin72°/8 because c>2/3. Thus P(A_0) precedes V_2. Its arc from A_0 is shorter than 2L and its remaining arc to B_0 is longer than L/2. Therefore D(A_0)<3L/2−(1+c)<0. The last inequality is equivalent to 3 tan18°<1, which follows from c>4/5 and tan²18°=(1−c)/(1+c). The same IVT gives an off-center fair 4-fan. The five angular sectors at O aimed at the vertices are congruent and give a fair 5-fan, proving the live explicitly requested (4,5) coexistence. The entire pentagon fair-source sets are not classified here.

## Related older square example

An explicit [-1,1]² fair 3-fan uses S=(0,−1/3) and rays toward (0,−1) and (±1,1). Each piece has area 4/3 and perimeter 16/3, whereas the central coordinate axes give fair 4. This is only weaker coexistence. Indeed a numerical check suggests the square admits many off-center fair 4 sources as well; the main proof does not rely on a square classification.
