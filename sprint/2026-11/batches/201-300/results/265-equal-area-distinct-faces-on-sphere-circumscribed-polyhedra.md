# Equal-area distinct faces on sphere-circumscribed polyhedra

**Source:** [Original problem](https://mathoverflow.net/questions/466956/polyhedra-inscribed-in-a-sphere-with-mutually-non-congruent-equal-area-faces).

For the second, genuinely distinct question of [Nandakumar MO466956](https://mathoverflow.net/questions/466956/polyhedra-inscribed-in-a-sphere-with-mutually-non-congruent-equal-area-faces), this note proves n=5 and every even n≥6. The companion the odd-case appendix below proves the remaining odd n≥7, completing the universal circumscribed claim. The distinct sphere-inscribed question is also fully affirmative by its own construction.

## Every even n≥6

Set m=n−1 odd, m≥5. Put a unit sphere at (0,0,1), base plane z=0, and apex (p,h) with h near m+1 and p near 0. Set side i horizontal outward normal u_i at successive increasing azimuths with gaps δ_i near 2π/m summing to 2π. Keep the orientation of the first normal fixed. Give side i of the base the equation u_i·x=r_i, where t_i=u_i·p and

   r_i=(sqrt(t_i²+h(h−2))−t_i)/(h−2).

This defines the tangent lateral supporting plane through this side and the apex. Indeed its plane equation is h u_i·x+(r_i−t_i)z=h r_i, whose distance from the sphere center is ((h−1)r_i+t_i)/s_i with s_i=sqrt(h²+(r_i−t_i)²). The positive branch r_i above solves (h−2)r_i²+2t_i r_i−h=0, giving s_i=(h−1)r_i+t_i. For small perturbations the genuine convex base has all m sides and apex off the base, and all planes enclose the unit sphere. Let l_i be the base side lengths, B the base area, and A_i=l_i s_i/2 the lateral area.

At p=0 every r_i=r=sqrt(h/(h−2)), all s_i=(h−1)r, and l_i=r[tan(δ_(i−1)/2)+tan(δ_i/2)]. The base area is r Σl_i/2. At regular δ_i, the m area conditions A_i=B hold when h=m+1. The derivative of the m-vector A_i−B at regularity in the variables (h,δ) is

   (r l/2) dh + C(dδ_(i−1)+dδ_i),     C=m r² sec²(π/m)/4>0,

where l is the common side length and Σdδ_i=0. The first term is constant across i; the derivative in h of each common factor cancels since h−1=m. The second term sums to zero. The adjacent-sum map on the zero-sum subspace is invertible when m is odd, since the only cyclic alternating vector is zero. Thus (h,δ) solve the exact equalities smoothly near the regular configuration as functions of p by IFT.

At fixed h=m+1 and δ, the p derivatives are dr_i=−u_i·dp/(m−1). This is the derivative of one global horizontal translation of the base, so first derivatives of B and l_i in that direction are zero. The slant heights change by ds_i=m dr_i+u_i·dp=−u_i·dp/(m−1). Hence the p source term in A_i−B is −l u_i·dp/[2(m−1)], with total zero. Averaging the full differential yields dh=0 along the IFT solution. The δ term has zero derivative on B, so dB=0 along this solution, and d(l_i s_i)=0 gives dl_i=l u_i·dp/[m r(m−1)]. Select dp=v distinguishing all projections u_i·v; then for all sufficiently small positive p=tv the m base side lengths are pairwise distinct. At regularity each l_i is shorter than either apex edge, strictly; this persists. Thus the m triangles have distinct shortest sides and the m-gonal base is a different polygon type.

## Explicit oblique tangential triangular prism with n=5

Let b be the unique zero of 3b³−24b+4 in [2.74109020956,2.74109020957], bracketed by exact signs. Write w=(1,1,b), W=2+b, and define three unit independent Euclidean vectors n_i by their Gram matrix G, with diagonal 1 and off-diagonal entries

   Y=(3b²−2b−4)/(4(1−b)),  X=1−b²−2bY,
   G_12=(X−2)/2,  G_13=Y/2+1/25,  G_23=Y/2−1/25.

The exact interval check below gives det G>.008 and the leading two-by-two minor positive, so these vectors exist. The equations X+2bY+b²=1 and 4X+4(b+1)Y+(b+1)²=1 show that both p=Σw_i n_i and q=−Σ(w_i+1)n_i are unit. In linear coordinates x_i=−n_i·y, define the prism by x_i≥0, w·x≥W−1, (w+1)·x≤W+4. Along each coordinate ray the near intercept a_i=(W−1)/w_i is positive and strictly below the far intercept A_i=(W+4)/(w_i+1), since 5w_i>W−1. These two triangular sections together with the three coordinate planes produce exactly the prism with six vertices a_i e_i,A_i e_i; the near and far planes cannot cross inside this coordinate cone below the far plane, since the entire far triangle lies strictly above the near plane by linearity. The unit sphere centered at the point x=(1,1,1) has distance 1 to each supporting plane in the original Euclidean y coordinates: unit outward normals are n_i,p,q and each plane slacks its center by one.

Let N be the matrix with rows n_i. The triangle formed by a coordinate section v·x=d with positive v has area vector in x-coordinates d² v/(2∏v_i). A linear transformation x=−Ny sends its area magnitude to |det N|^−1 d² |N^T v|/(2∏v_i). For both caps the last norm equals 1. Therefore the caps have equal Euclidean area iff (W−1)²∏(w_i+1)=(W+4)²∏w_i, precisely the defining cubic. As the five unit normals sum to zero and area-weighted normals always sum to zero by flux, subtract the common cap area times the first equation from the second. Independence of the three n_i shows all three lateral areas equal the cap area.

The squared distance in x-coordinates is (x−x′)^T G^−1 (x−x′). The longest squared side lengths of the triangular caps are in (406,407) and (554,555); for the three quadrilaterals they are in (144,145), (156,157), and (554,555). Thus no two faces of the same side count are congruent, and differing side counts cannot be congruent. The following Python code verifies every numerical inequality with exact rational interval arithmetic.

```python
from fractions import Fraction as Q
class I:
 def __init__(self,a,b=None): self.a=Q(a);self.b=self.a if b is None else Q(b)
 def __neg__(self): return I(-self.b,-self.a)
 def __add__(self,y):
  y=y if isinstance(y,I) else I(y);return I(self.a+y.a,self.b+y.b)
 __radd__=__add__
 def __sub__(self,y): return self+(-y)
 def __rsub__(self,y): return -self+y
 def __mul__(self,y):
  y=y if isinstance(y,I) else I(y); T=[a*b for a in [self.a,self.b] for b in [y.a,y.b]]; return I(min(T),max(T))
 __rmul__=__mul__
 def __truediv__(self,y):
  y=y if isinstance(y,I) else I(y); assert y.a*y.b>0; return self*I(1/y.b,1/y.a)
 def __rtruediv__(self,y): return I(y)/self
 def __pow__(self,n):
  if n==0:return I(1)
  return self*(self**(n-1))
 def report(self):return float(self.a),float(self.b)

a,b=Q('2.74109020956'),Q('2.74109020957')
f=lambda b:3*b**3-24*b+4
assert f(a)<0<f(b) and 9*a*a-24>0
b=I(a,b)
Y=(3*b*b-2*b-4)/(4*(1-b))
X=1-b*b-2*b*Y
j,k,l=(X-2)/2,Y/2+Q(1,25),Y/2-Q(1,25)
d=1+2*j*k*l-j*j-k*k-l*l
assert d.a>Q(8,1000) and (1-j*j).a>0
print('PD determinant',d.report())
G=[[1-l*l,k*l-j,j*l-k],[k*l-j,1-k*k,j*k-l],[j*l-k,j*k-l,1-j*j]]
W=2+b
assert (W-1).a>0 and (6-W).a>0 and (5*b-W+1).a>0
t=(W-1,W-1,(W-1)/b);u=((W+4)/2,(W+4)/2,(W+4)/(b+1))
P=[[length if i==k else I(0) for i in range(3)] for L in [t,u] for k,length in enumerate(L)]
F=[[0,1,2],[3,4,5],[1,2,5,4],[0,2,5,3],[0,1,4,3]]
B=[(406,407),(554,555),(144,145),(156,157),(554,555)]
for f,box in zip(F,B):
 s=[]
 for ii,jj in zip(f,f[1:]+f[:1]):
  v=[x-y for x,y in zip(P[ii],P[jj])]
  s.append(sum(v[i]*G[i][j]*v[j] for i in range(3) for j in range(3))/d)
 q=I(max(x.a for x in s),max(x.b for x in s))
 assert box[0]<q.a<=q.b<box[1]
 print('longest squared',q.report())
print('PASS')

```

Priority checked against unanswered MO466956 and the related MSE 5117620 and 5117641, whose tangential prism identities are special parallel/vertical variants and do not produce a fully inequivalent five-face construction or all even counts. The distinct unrestricted existence question or equal area alone is not this spherical restriction.

## Completion update
The companion note the odd-case appendix below proves every odd n≥7 by a full-rank two-ring construction with exact area and intrinsic shape separation. Taken together these arguments answer the circumscribed half affirmatively for every n≥5.

## Odd-case appendix

This completes the second question of [Nandakumar, MO466956](https://mathoverflow.net/questions/466956/polyhedra-inscribed-in-a-sphere-with-mutually-non-congruent-equal-area-faces). Combine with the explicit n=5 and all even n≥6 construction in equiareal-spherical-circumscribed-polyhedra.md. Separate from the already complete sphere-inscribed result. For n=2m+1, m≥3, build a tangential polytope with one bottom facet and two rings of m lateral facets. First find a symmetric equal-area point, then use a controlled smooth perturbation breaking every congruence while preserving area equality.

## 1. Exactly equal areas at a two-ring reference

Let a=1/m. Take the unit sphere centered at the origin, the bottom supporting plane z=−1, and two aligned rings of outward unit normals (s u_i,c) and (t u_i,d), i cyclic modulo m. Here u_i are unit equatorial directions in cyclic order, c=u+a, d=−u with 0<u<1−a, s=√(1−c²), t=√(1−u²). The 2m lateral support planes have right-hand side 1. Put slopes k=c/s>0 and l=d/t<0. At height z the horizontal space is the common tangential polygon with supports at the smaller of R_P(z)=1/s−kz and R_Q(z)=1/t−lz. The top ring defines the polygon from the seam to apex z=1/c; the lower ring defines it from bottom to seam. The meridian seam (r,z_*) is

    r=(c−d)/(ct−ds)=(2u+a)/(ct+us),
    z_*=(t−s)/(ct+us)>0.

It lies between polar contact heights d and c, since as an intersection of two tangents to the unit circle it is (cos((θ+φ)/2),sin((θ+φ)/2))/cos((θ−φ)/2), where sin θ=c, sin φ=d. The upper height T_P=1/c−z_*=r/k, the lower height T_Q=1+z_*. The bottom radius b=(1+d)/t; b²=(1−u)/(1+u) and r>b.

At first take regular azimuth gaps 2π/m. More generally when m is even allow small alternating gaps δ_a,δ_b with δ_a+δ_b=4π/m. In either case every edge at horizontal support radius R has length g R, with g=2tan(π/m) or g=tan(δ_a/2)+tan(δ_b/2), respectively. Thus the bottom area is B=m g b²/2 and each top facet area is P=g r²/(2c). Each lower facet has a common area Q. The vertical component of the area-vector balance is cP/B+dQ/B=a. Therefore if P/B=1 and u>0 then Q/B=1.

There is a simple interior solution of r²/b²=mc. Indeed 1/r=t−a u/(t+s), because t−s=a(2u+a)/(t+s). The latter expression is positive, decreasing and concave: t and s are concave decreasing, so their positive sum has increasing convex reciprocal, and multiplication of such a function by u≥0 preserves convexity and increase. Thus r²/b², the product of the positive increasing convex functions (1/r)^−2 and (1+u)/(1−u), is strictly convex. At u=0 it equals mc=1; its derivative 2+2a/(1+√(1−a²)) is less than m. At u↑1−a it tends to (2m−1)²>m. There is one further zero in (0,1−a), and its derivative against m(u+a) is strictly positive. Fix this exact solution, for both regular and alternating azimuths.

## 2. Smooth area map across nonsimple vertices

Now allow independent azimuths and slopes k_i, l_i of the upper and lower rings, keeping every plane tangent to the unit sphere and keeping the bottom fixed. Each facet survives locally and the resulting polytopes stay uniformly bounded: the original normals positively span space and an interior ball persists. Face area is C¹ in these variables locally even when vertices split. In moving orthonormal coordinates in a given supporting plane, each facet is a polygon cut out by smoothly varying lines. Each positive-length edge at the reference has exactly one active additional facet inequality, since an edge of a convex 3-polytope lies on exactly two facets. All other active lines tie only at vertices and make positive angles with the reference bounding edges. Consequently for a perturbation of size ε, near each reference vertex the possibly reordered boundary occupies a region of diameter O(ε), contributing O(ε²) to the area change; along the remaining edges the first area derivative is the integral of its line's normal velocity. This also follows by moving edge quadrilaterals and discarding the O(ε²) corner regions. The derivative is continuous: old edges converge in length and their integrated velocities converge, whereas any newborn edges have length tending to zero and uniformly bounded line velocities. Here all distinct interacting normals stay nonparallel (at the reference a cap and a band cannot be antiparallel since c+d=a>0); projected line velocities are therefore uniformly bounded. The same reasoning gives local regularity at every point. In particular these differential calculations do not assume the nonsimple cap apex and seam vertices survive as single vertices.

The area-equality map has 2m components P_i−B and Q_i−B. We show it has full rank at a suitable reference.

### Constant azimuth-index mode

Changing both ring slopes uniformly gives output constant on each ring. In this two-by-two system work with ratios f=P/B, h=Q/B and coordinates (c,d), since slope conversion is nonsingular. The exact identity cf+dh=a shows at f=h=1 that c·df+d·dh=−(dc+dd). On the tangent line dc+dd=0, df is nonzero by the simple crossing proved in Section 1. This gives rank two.

### Nonconstant, nonalternating modes

Start at regular azimuths and write α=π/m. Vary azimuths β_i of one ring at fixed slopes. The horizontal edge length change at fixed z is

    δ L_i(R) = (R sec²α/2)(δβ_(i+1)−δβ_(i−1)),

by differentiating the two adjacent half-gap tangent terms. The shift of the seam line caused by the relative azimuth of its two participating planes is odd in the horizontal coordinate along the edge, so it contributes zero net first area change: the reference edge is centered. The same applies to changes viewed from either ring. Apex clipping contributes only O(ε²). Thus the two independent azimuth variations induce diagonal ring operators, each a common positive multiple of β_(i+1)−β_(i−1), with bottom area derivative zero. Their only kernel Fourier modes are the constant and, when m is even, alternating modes. The nonconstant, nonalternating subspace is therefore handled by these angles. For even m perturb to an arbitrarily small alternating pair of gaps. The same projected blocks stay invertible by continuity, and neither mixes with the constant/alternating subspace, since shift of the index by two is still a rotational symmetry. The subspace fixed by this shift is precisely constant plus alternating.

### Alternating mode when m is even

Write ζ_k=(c−z_*)/(k−l)>0 and ζ_l=(z_*−d)/(k−l)>0. For fixed azimuths, infinitesimal slope motion shifts the same-index seam by δz_i=ζ_k δk_i+ζ_l δl_i. Indeed dR_P=(c−z)δk_i, dR_Q=(d−z)δl_i and their difference has slope −(k−l). A horizontal edge length for arbitrary support offsets R_i and adjacent angular gaps δ_-,δ_+ is

    [R_(i−1)−cos δ_- R_i]/sin δ_- + [R_(i+1)−cos δ_+ R_i]/sin δ_+.

Under alternating support displacements its derivative equals −g η δR_i, with η=1/[tan(δ_a/2)tan(δ_b/2)]. Define

    C_P=T_P[c−(z_*+1/c)/2],   C_Q=T_Q[d−(z_*−1)/2].

The metric surface factors for a horizontal slice are 1/s and 1/t; their slope derivatives are c and d respectively. Differentiate P_i=∫_(z_*)^(1/c) L_P dz/s and Q_i=∫_(-1)^(z_*) L_Q dz/t, including the seam displacement and zero-length apex. After scaling upper/lower rows by s/(g r) and t/(g r), respectively, obtain

    [[A−ζ_k, −ζ_l], [ζ_k, D+ζ_l]],
    A=c s T_P/2−η C_P/r,
    D=d t T_Q(r+b)/(2r)−η C_Q/r.

There is no bottom area variation on alternating inputs because bottom edges all have the same length. The matrix output is purely alternating.

Its determinant AD+Aζ_l−Dζ_k is a nonzero polynomial in η. First C_Q≠0: otherwise z_*=1−2u>0 and the lower seam equation yields r/b=1+2u. Then equal area r²/b²=1+mu yields u=(m−4)/4, impossible for even m≥4 and 0<u<1/2 (m=4 gives zero; m=6 gives 1/2; larger gives still more). If C_P≠0 the determinant has nonzero quadratic coefficient. If C_P=0, then z_*=2c−1/c and r=2s. The constant A_0=c s T_P/2 satisfies A_0≠ζ_k: equality, using T_P=r s/c and c−z_*=s²/c, gives st=cu; lower seam equation 2st−u(2c−1/c)=1 would then imply u=c, contrary to c−u=a>0. Therefore the linear coefficient is nonzero in this last case as well. As δ_a,δ_b vary with fixed sum arbitrarily near their regular common value, η ranges over an interval, so choose slight alternating gaps avoiding this finite root set. Together with the other modes this proves full rank for every m.

## 3. All congruences break on the equal-area manifold

An old macroscopic face edge persists, and any new edges have length tending to zero. Thus the persistent edges can be intrinsically recognized by a length threshold for sufficiently small perturbations. In each cap facet extend its three persistent supporting edge lines to a triangle. Its seam side is intrinsically identified at the regular reference by having different length from either apex edge; its length remains a smooth congruence invariant near that reference, also for slightly alternating gaps. In fact the regular cap triangle would be equilateral precisely if c=1/(√3 tan(π/m)), by comparing seam edge 2r tan(π/m) with the apex edge of length √(T_P²+r² sec²(π/m)). For m≥6 this requires c≥1. For m=3 this requires c=1/3, while its actual c>1/3. For m=4 the root c is <14/25<1/√3: at u=31/100, t<951/1000 and s<829/1000, so the expression (1+u)/(1−u)/(t−a u/(t+s))² already exceeds 56/25 by rational substitution. For m=5 the root c<7/10 since at u=1/2 the same expression is ≥4>7/2 by t²=3/4; the equilateral value exceeds 7/10 since tan²(π/5)=5−2√5<3/5. In each band, the bottom and seam are the only parallel pair among persistent edges at the reference: the trapezoid has distinct top and bottom lengths r g,b g and nonparallel remaining sides. Thus the small angle between those two lines near the reference is a congruence invariant. Their signed angle is smooth locally in oriented face coordinates; the unsigned angle is its absolute value.

We construct a tangent vector to the exact equal-area submanifold having distinct invariant derivatives in all m caps and all m bands. Calculate first at the regular azimuths. Let x_i=v·u_i be a first harmonic with phase given by v. Take δk_i=K x_i, δl_i=L x_i. The fixed-slope-normal derivative of each horizontal support vector, at any fixed z, is a translation pattern, because it is proportional to v·u_i, so it contributes zero edge length change. Equivalently the neighboring sum in the support formula has eigenvalue 2cos(2π/m). The bottom area derivative is zero. Solve uniquely for first-harmonic azimuth motions of each ring that preserve every area to first order, as above. Normalized by area, both azimuth operators equal the same positive multiple of β_(i+1)−β_(i−1), because the length variation is proportional to R. Metric factor changes relative upper/lower areas by cs δk_i, dt δl_i, respectively, and the seam move changes their unnormalized areas by −g r δz_i/s and +g r δz_i/t.

For the completed cap triangle's seam length, the relative first derivative is

    −cs δk_i + δz_i/T_P.

Indeed preservation of upper area forces relative azimuth length change −cs δk_i+2δz_i/T_P, whereas moving the height of the seam reduces its radius by k δz_i, subtracting δz_i/T_P. A seam tilt from differing azimuths has antisymmetric endpoint contributions at the regular centered edge, and its length metric has no first-order change from nonhorizontal slope. More explicitly, a first-order affine seam shift z(y)=z_*+δz_i+ε y moves its two endpoint ordinates by opposite-height contributions whose first-order length corrections cancel since the two reference cap sides are reflections; extrapolation uses the actual persistent lines. Thus the stated expression is the completed triangle's actual first derivative. Its coefficient on δl_i is ζ_l/T_P>0, so some slope combination gives a nonzero first-harmonic amplitude.

For the band invariant, the signed angle's derivative is a nonzero common factor times Δ_i=δβ^P_i−δβ^Q_i. In the i-th band plane, with y the horizontal coordinate perpendicular to its outward azimuth and x_r=√(1+l²)−lz, its seam plane reads (k−l cos Δ_i)z+sin Δ_i y=√(1+k²)−cos Δ_i√(1+l²). Hence the seam slope relative to the bottom line is first-order −Δ_i/(k−l), in intrinsic coordinates up to a fixed nonzero metric factor. Some slope combination makes Δ_i a nonzero first harmonic. Otherwise the upper and lower normalized area changes due to polar slopes alone would be identical for both δk and δl, since the two azimuth operators agree and are invertible on this mode. Equality for both would require

    cs/(ut)=ζ_k/ζ_l=(c−z_*)/(z_*+u).

But z_*=(t−s)/(ct+us); the implied identity z_*(cs+ut)=cu(t−s) would force cs t²+ut s²=0, impossible.

Choose K,L avoiding the two exceptional linear sets giving zero amplitude. A generic phase v makes each of these two first-harmonic arrays pairwise distinct; only finitely many phase lines give any collision. The band entries can be made all the same strict sign while retaining distinctness by adding enough constant relative azimuth motion, which is a zero-area tangent at the regular reference. This constant also has zero cap seam-length derivative.

When m is even, continue the constructed nonconstant tangent to the chosen sufficiently small alternating-gap reference. The character spaces corresponding to first harmonic under the preserved rotational shift-by-two symmetry lie in the complement of constant/alternating, so solve the same azimuth linear system restricted to that complement, which is invertible continuously near regularity. Thus no inverse of the tiny alternating block enters, and the strict differences continue. A uniform relative ring azimuth rotation lies in the subspace fixed by the index shift by two. Its area derivative therefore lies entirely in the constant plus alternating output blocks. Cancel these outputs with the already invertible constant and alternating polar-slope blocks. The corrective polar slopes do not affect the signed seam-vs-bottom angle to first order, since that derivative depends only on the relative azimuth in the seam equation. The resulting area-preserving tangent therefore adds the same nonzero angle derivative to every band. Add a generic sufficiently small multiple of it to the earlier nonconstant tangent: pairwise signed difference stays unchanged, and each pair has at most one exceptional constant offset for which their absolute values tie. The earlier cap differences remain distinct by continuity in this multiplier; there is no need for any uniform bound on the correcting polar slopes as the reference tends to regularity.

Finally at the reference the three orbit types are mutually incongruent: cap triangles and band trapezoids differ; bottom m-gon differs by side count unless m=3 or 4. If m=3 the bottom equilateral triangle differs from cap triangles, and if m=4 the band seam edge r g>b g distinguishes each band from the equilateral bottom. These differences persist locally by shape continuity. IFT gives an actual C¹ curve of equal-area polytopes with any valid tangent vector just found. Distinct first derivatives of the two invariants then break every same-orbit congruence for a sufficiently small positive parameter; the curve maintains all sphere tangencies and all 2m+1 true facets.


Priority: the exact MO source still shows no posted answer; targeted searches for the exact spherical-equal-area question, equal area tangential pyramids, and tangential prisms returned related special identities but no earlier universal construction.
