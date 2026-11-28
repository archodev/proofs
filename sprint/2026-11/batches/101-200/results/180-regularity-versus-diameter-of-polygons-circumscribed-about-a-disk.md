# Regularity versus diameter of polygons circumscribed about a disk

**Primary source:** [Original problem](https://www.impan.pl/shop/en/publication/transaction/download/product/92128).

**Verified scope:** Regular is uniquely optimal for odd n and for n=4; for even n≥6 regular is not even a local minimum. No classification of optimal irregular even polygons.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/180/embedded-01.py)

---

# Lassak's smallest-diameter polygon containing a disk: both parity statements settled

Primary Marek Lassak, *Approximation of convex bodies by polytopes with respect to minimal width and diameter*, Colloquium Mathematicum 149(1), 21–32 (2017), DOI https://doi.org/10.4064/cm6856-7-2016, the paragraph after Corollary 1.10 (printed p. 25), https://www.impan.pl/shop/en/publication/transaction/download/product/92128 . The exact objective is smallest polygon diameter divided by the given disk's diameter, among polygons containing it with at most n sides. The author conjectures that regular tangent polygons are optimal for even n and expects the same for odd n. The printed odd trigonometric ratio is a typo: direct regular-polygon geometry gives cos(π/(2n))/cos(π/n), not sin(π/n)/cos(π/(2n)), which is even below 1. Targeted exact searches by title, DOI, author, circle/disk and fixed-side minimum diameter, parity, the difference-body method and German terms located the primary exact questions and unrelated equilateral/discrete diameter work, but no exact prior for n≥5 odd or even counterfamilies. The n=3 case is prior as the source states; n=4 is elementary and not a separate novelty claim.

**Results.** The regular tangential n-gon uniquely minimizes the normalized diameter for every odd n≥3. It also does for n=4. For every even n≥6 it fails even to be a local minimizer among exactly n-sided tangential polygons. Thus even is disproved and odd proved; both properties form one bundle. This does not give the actual even optimum when n≥6.

## 1. Odd n: difference body gives exact optimal diameter

Take an enclosed radius-r disk centered at 0, and let P contain it with k≤n sides. Move each of its supporting side lines toward 0 until tangent to the disk, obtaining a subset Q still containing the disk. These k distinct supporting lines remain active because each contains its tangency point, which is strictly inside all other halfplanes. Consecutive normal angle gaps are 2a_i with a_i∈(0,π/2), since the polygon is bounded, and Σa_i=π. The two tangent segments adjacent to a vertex have length r tan a_i each, so
    L(P) ≥ L(Q)=2r Σ tan a_i ≥2rk tan(π/k)≥2rn tan(π/n).
The first inequality is perimeter monotonicity (Cauchy support formula); the second is Jensen for tangent; the last is strict when k<n because tan x/x is strictly increasing for x∈(0,π/2), as follows also by strict convexity.

Let D=diam(P), and consider P−P. Its farthest point from 0 has norm D by definition, and hence it lies in the centered disk of radius D. The side normals of a planar Minkowski sum are contained in the union of the summands' side normals: its support face in a direction is the sum of their respective support faces. Thus P−P has at most 2n sides. Cauchy's support formula and h_(P−P)(u)=h_P(u)+h_P(−u) give L(P−P)=2 L(P). The greatest perimeter of a polygon with at most 2n vertices in the radius-D disk is 4nD sin(π/(2n)); extend vertices radially from the center (P−P contains 0 in its interior), add distinct circle points if needed, and apply sine Jensen to the circle half-gaps of sum π. Combining yields
    D/(2r) ≥ tan(π/n)/[2 sin(π/(2n))] = cos(π/(2n))/cos(π/n).
For odd n the farthest vertex pair of the regular tangential n-gon subtends angle π−π/n at the circle center and has length 2r sec(π/n) cos(π/(2n)), attaining the bound. Equality also forces all a_i=π/n by strict Jensen and k=n; perimeter is strictly increasing under proper inclusion of compact convex bodies (strict inequality at some continuous support direction), so P=Q, the regular polygon. This proves the odd conjecture without requiring an exactly-n formulation.

For n=4, a tangential Q has area r L(Q)/2≥4r² by the same perimeter inequality. Its area is at most (1/2) times the product of its diagonal lengths, hence at most diam(P)²/2. Thus D/(2r)≥√2, attained by the square. A triangle gives the strictly larger bound √3 from the odd formula; no other equality case.

## 2. Even n=2m≥6: all antipodal diameter pairs shrink together

Use r=1, set A=π/(2m), and let t>0 be sufficiently small. Construct tangency normals successively with half-gaps a_i. For i=0,…,m−1 choose
    s_0=s_(m−1)=A−t²,      s_i=A+2t²/(m−2)  for 0<i<m−1,
    v_0=t, v_(m−1)=−t,     v_i=0 otherwise,
    a_i=s_i+v_i,            a_(i+m)=s_i−v_i.
These are positive, less than π/2, and sum to π. Let v have anti-period v_(i+m)=−v_i. The vertex at the tangent intersection from half-gap a_i lies in that gap's midpoint direction and has norm R_i=sec a_i. The deviation of the angle to the oppositely indexed vertex i+m from π is 2 k_i in absolute value, where k_i=|Σ_(j=1)^(m−1) v_(i+j)|. This is seen by subtracting the two midpoint directions, exactly as in the elementary angle formula for the inscribed counterpart. Here k_0=k_(m−1)=t, and k_i=2t for all other i.

Let D_i be the distance between vertices i and i+m. By the cosine law,
    D_i²=(R_i+R_(i+m))²−4R_i R_(i+m) sin² k_i.
Write s_i=A+c_i t². The Taylor formula for secant at A (sec′=sec tan, sec″=sec(1+2 tan²)) gives
    (D_i/2)/sec A
     =1+t²[c_i tan A +(1+2tan² A)(v_i/t)²/2 −(k_i/t)²/2]+O(t³).
At either end pair the coefficient is tan² A−tan A<0. At every interior pair it is −2+2tan A/(m−2)<0, as m≥3 and tan A≤1/√3<1. Thus all m formerly-antipodal distances decrease strictly from 2sec A simultaneously for small positive t. Every other vertex-pair distance starts strictly below 2sec A in the regular polygon and stays below it by continuity. Diameter is the largest vertex-pair distance (convexity of the norm first in one argument then in the other), so the new exactly 2m-sided tangential polygon has strictly smaller diameter than the regular polygon. This refutes the even conjecture in every even n≥6, not merely by using a prior odd polygon with fewer sides.

## 3. Tiny rational visual witnesses for n=6 and n=8

Use a radius-one disk; divide coordinates by 2 for a diameter-one disk. Unit tangent normals are (1,0), the normals given by the increasing positive rational parameters q in the upper half-circle, then (−1,0), then the reflections of those rational normals about the x-axis in reverse order. The rational circle parametrization is n(q)=((1−q²)/(1+q²),2q/(1+q²)). Intersecting adjacent tangent lines u·x=1 gives upper vertices
    (1,q_1),  ((1−q_j q_(j+1))/(1+q_j q_(j+1)),(q_j+q_(j+1))/(1+q_j q_(j+1)))  for j=1,…,k−1,
    (−1,1/q_k),
and then their reflections. The lower polygon includes the disk because it is the intersection of these tangential halfplanes and consecutive normals have gaps below π; each tangency point is uniquely of maximal dot product 1 only for its own normal, so all sides are active.

- Hexagon with q=(7/10,9/4): upper vertices (1,7/10), (−23/103,118/103), (−1,4/9). Largest squared distance is 43009/8100, attained between (1,7/10) and (−1,−4/9), versus regular 16/3=43200/8100.
- Octagon with q=(1/2,11/9,7/2): upper vertices (1,1/2), (7/29,31/29), (−59/95,17/19), (−1,2/7). Largest squared distance is 905/196, attained between (1,1/2) and (−1,−2/7). Regular normalized-to-radius-one squared diameter is 4 sec²(π/8)=16−8√2>14/3>905/196 by √2<17/12.

Exact replay for both finite distance checks:
```python
from fractions import Fraction as F
from itertools import combinations
for q, answer in [([F(7,10),F(9,4)],F(43009,8100)),([F(1,2),F(11,9),F(7,2)],F(905,196))]:
    p=[(F(1),q[0])]
    p += [((1-a*b)/(1+a*b),(a+b)/(1+a*b))
          for a,b in zip(q,q[1:])]
    p += [(-F(1),1/q[-1])]
    p += [(x,-y) for x,y in reversed(p)]
    d2=max((x-u)**2+(y-v)**2 for ((x,y),(u,v)) in combinations(p,2))
    assert d2==answer
    print(d2)
```
