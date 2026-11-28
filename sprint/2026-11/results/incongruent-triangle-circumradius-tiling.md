# Incongruent triangles of one circumradius tile the plane

**Complete positive answer** to the explicit circumradius-only question in Note 2 of Nandakumar R., [MathOverflow 423942, “Tiling with triangles of same circumradius and inradius”](https://mathoverflow.net/questions/423942/tiling-with-triangles-of-same-circumradius-and-inradius), June 2022. In fact the tiling can be edge-to-edge and locally finite, all triangle vertices and side lengths rational, all shapes pairwise noncongruent, with triangle areas uniformly bounded below. The common circumradius is 1, or any prescribed positive R after scaling (rational strengths preserved when R is rational). **The equal-inradius-only question is solved in the separate companion `incongruent-triangle-inradius-tiling.md`**, by a different construction. The simultaneous fixed inradius–circumradius question over all ratios is not solved; §4 excludes an explicit interval.

## 1. Three independent lists of vectors

Let A_i, B_j, C_k for i,j,k∈Z be unit vectors, uniformly within ε=1/100 of
$$
A=(1/2,\sqrt3/2),\qquad B=(1/2,-\sqrt3/2),\qquad C=(1,0),
$$
respectively. We choose them so every side length in the following global list is different unless its type and both indices agree:
$$
L_{AB}(i,j)=|A_i-B_j|,\qquad L_{AC}(i,k)=|A_i+C_k|,\qquad L_{BC}(j,k)=|B_j+C_k|.
$$
Also ensure each sequence has distinct vectors.

To do this, enumerate the disjoint union of the three sets of indices. Upon choosing a new vector V, there are finitely many relevant lengths involving already chosen vectors of other types. The squared lengths have the form 2+2V·W, where W is the signed partner from the displayed list. For a new A, the partners are −B_j and +C_k; for B they are −A_i and +C_k; for C they are +A_i and +B_j. They are always nonzero and pairwise distinct, using the disjoint small neighborhoods of the corresponding reference directions and the no-duplicates invariant. Equality of a newly defined squared length with an already fixed length is a linear equation in V with nonzero normal. Equality of two new lengths is also such an equation, since their signed partners differ. These finitely many lines and the finitely many earlier same-type vectors exclude only finitely many locations on the unit circle. In the prescribed open arc, there remain infinitely many choices of V=u² with u a rational unit complex number; rational circle points are dense by the Pythagorean parametrization and squaring maps them densely again. Thus each V can have rational coordinates.

Moreover, if V=u² and W=v² for rational unit complex numbers u,v, then |u²+v²|=2|Re(u conjugate(v))| and |u²−v²|=2|Im(u conjugate(v))|, both rational. This proves all three lists of side lengths are rational globally. The finite exclusions at each stage are enough: every pair of code values has appeared after finitely many choices. One can make the construction explicit by choosing the first admissible rational square on a fixed enumeration at each step.

## 2. Coordinates with radius one

Define signed prefix sums a_i,b_j,c_k by a_0=b_0=c_0=0 and a_(i+1)−a_i=A_i, b_(j+1)−b_j=B_j, c_(k+1)−c_k=C_k, for all integer indices, including negative ones. Let
$$
P_{ij}=a_i+b_j+c_{i+j}.
$$
In each unit square of the integer (i,j)-lattice place the diagonal from (i+1,j) to (i,j+1). Map all vertices (i,j) to P_ij and extend affinely on each triangular face. In the mapped upper triangle based at P_ij, putting k=i+j, the three vertices relative to center P_ij+C_k are
$$
-C_k,\quad A_i,\quad B_j.
$$
In the other triangle based at the opposite corner P_(i+1)(j+1), the three vertices relative to center P_(i+1)(j+1)−C_(k+1) are
$$
C_{k+1},\quad -B_j,\quad -A_i.
$$
These are on unit circles and the triangles are nondegenerate (also follows from the global embedding argument below). Each of their side-length triples is the code list AB(i,j), AC(i,k or k+1), BC(j,k or k+1). Equality of unordered length triples would imply equality of the individual code labels, because all entries across different codes are different. This forces equality of i,j and of the upper/lower choice. All tiles are therefore pairwise noncongruent.

## 3. No gaps, no overlaps, no limit pathology

At the constant reference vectors the map is the linear map L with columns A+C=(3/2,√3/2) and B+C=(3/2,−√3/2), an equilateral triangular grid. Its minimum singular value is √(3/2). For the actual piecewise affine map F write E=F−L. On each domain triangle both derivative columns of E have norms at most 2ε, by direct coordinate differences on the two horizontal/vertical domain edges of that triangle. Thus its derivative operator norm is at most 2√2ε on each triangular cell. A line segment crosses only finitely many domain triangles, so the global function E is 2√2ε-Lipschitz.

In particular |F(x)−F(y)|≥(√(3/2)−2√2ε)|x−y|, proving injectivity. For every output z the map x↦L⁻¹(z−E(x)) is a contraction of complete Euclidean space with a unique fixed point x, giving F(x)=z, so F is also surjective. The map and its inverse are Lipschitz, therefore the mapped lattice triangles give a genuine edge-to-edge locally finite tiling; only finitely many preimage triangles can hit any compact set. Their areas are uniformly bounded below by the uniformly positive smallest singular values of the affine restrictions (equivalently compare each determinant to the reference). This also keeps all circumcenters strictly inside if desired, since all tile shapes are uniformly close to equilateral.

## 4. Simultaneous r,R obstruction for high ratios

There is no such pairwise incongruent tiling when √2−1≤r/R<1/2. For any triangle angle A set s=sin(A/2). Then
$$
r/R=4s\sin(B/2)\sin(C/2)\le4s\sin^2((\pi-A)/4)=2s(1-s).
$$
If A>π/2, the last expression is strictly below √2−1 (because s>√2/2 and the expression decreases on s>1/2). If A≤π/6, then s≤sin(π/12)<2/7, and the expression is below 20/49<√2−1. The radical inequality follows, e.g., from √6<5/2 and √2>7/5 in sin(π/12)=(√6−√2)/4; the last comparison squares 69/49<√2.

Thus all angles are in (π/6,π/2]. The compact fixed-ratio shape set has all side lengths uniformly in [a_min,2R] with a_min>R, by the sine law and the strict lower-angle exclusion (the condition r/R>0 excludes every degenerate boundary of the closed angle simplex). The tiling is necessarily locally finite because diameters are at most 2R and areas at least πr². Apply Kupavskii–Pach–Tardos [Tilings with noncongruent triangles, Theorem 5](https://arxiv.org/html/1711.04504): after division by a_min, all side lengths are in [1,2), so two of its triangles share a full side. In this acute/right regime that side fixes the opposite angle by the sine law. The other two angles have a fixed sum and a fixed product of half-angle sines, so their unordered pair is unique (product-to-sum determines the cosine of their difference). Thus the two triangles are congruent, contradiction. The cited source's comment by Petrov suggests using the full shared-side theorem but does not give this explicit ratio regime. This is a partial ratio classification, not an independent tally.


## Scope and exact priority


Credit general construction background: Richard Kenyon–Jean-Marc Schlenker, [Rhombic embeddings of planar quad-graphs](https://arxiv.org/abs/math-ph/0305057), and papers on isoradial train-track deformations (e.g. [Perturbing isoradial triangulations](https://doi.org/10.4171/aihpd-178)), already give ordinal angular flexibility; the elementary sum formula above avoids needing those theorems. The contribution for the exact posed question is the explicit radius-one infinite arrangement with a greedy algebraic proof of no repeated triangle, strengthened to rational coordinates and side lengths, not a claim that isoradial deformations themselves are new.

**Visual certificate.** Draw one up/down index square in the reference tiling, with both circumcenters marked. Draw three unit-vector arrows from each: first center sends (−C_k,A_i,B_j) to its corners; second sends (C_(k+1),−B_j,−A_i). Color these by the three independent diagonal, row, and column index lists. View the distinct coded edge lengths as a coloring in which distinct pairs of track indices have distinct lengths.
