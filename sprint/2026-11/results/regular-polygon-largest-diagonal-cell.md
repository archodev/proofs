# Largest noncentral cell in the complete diagonal arrangement of a regular polygon

2026-11-28, private. Primary [Dan, MathOverflow 436753](https://mathoverflow.net/questions/436753/regular-n-gon-with-diagonals-bounds-on-area-of-largest-cell), December 2022, and [his MSE 4593337 twin](https://math.stackexchange.com/questions/4593337/regular-polygon-with-diagonals-bounds-on-area-of-largest-cell). The main post asks for the exact infimum and supremum of n times the largest noncentral cell area; its separately explicit fallback (edit) asks whether a finite upper bound exists. This note proves the fallback in full, indeed matching the known boundary-cell lower bound in order. It does not determine the sharp constants.

## Theorem

Draw every diagonal of a regular n-gon of side length 1, n≥4. If n is odd omit the one open cell containing its center; if n is even no open cell contains the center and omit none. Let A_n be the maximum area of the remaining cells. For an absolute constant C,
  (1/4) tan(π/n) ≤ A_n ≤ C/n .
In particular the answer to the quoted boundedness question is yes. The n=3 polygon has just its central cell, so it has no noncentral maximum to include.

Prove the normalized upper bound O(n^−3) with circumradius one. Let ε=π/n. Write u(θ)=(cosθ,sinθ). With coordinates rotated so one vertex is u(0), the entire arrangement consists of chords on
  u(mε)·y = cos(jε),       1≤j≤n−1,  m≡j mod 2.
Indeed their endpoints are u((m±j)ε), distinct vertices. Each such line intersects the disk exactly in its chord, and the polygon in this same chord. Chords for j=1 or n−1 are edges and may also be used as boundaries. All open cells are convex, being specified by their side of every chord.

### 1. Coarse diameter bound

For any fixed integer m, the possible angle indices j of the prescribed parity in [1,n−1], augmented by the virtual bounding planes at offsets +1 and −1 (take j=0,n for these two only), have successive gaps at most 2 in their j-indices. Hence the projection range of any cell onto u(mε) has width at most 2π/n, since |cos a−cos b|≤|a−b|. The virtual planes bound the polygon whether or not themselves chords. Using m=0 and m=floor(n/2), normals whose sine of separation is at least cos(π/(2n)), shows that every cell has diameter at most D/n, with D=8π ample. For example the first component of y−y' is at most 2π/n in absolute value, and its transverse component is at most [2π/n+(2π/n)|cos(floor(n/2)ε)|]/sin(floor(n/2)ε), which stays below 6π/n for n≥4.

Fix an interior point x of a noncentral cell C0. Set r=|x|, σ=√(1−r²). Write x=r u(φ) for r>0. Fix a large absolute K, say 10^8.

### 2. The two extreme regions

If r≤K/n, the coarse bound puts the whole cell in the disk of radius (K+D)/n. Its n rotations by multiples of 2π/n are distinct: invariance under any nonidentity rotation would put the barycenter of an orbit of an interior point, namely the origin, inside the same open convex cell. For even n the origin lies on diameter chords, and for odd n its unique open cell was excluded. The rotated cells have disjoint interiors and are all within that disk. Thus the area is at most π(K+D)²/n³.

If σ≤K/n instead, choose m with |mε−φ|≤π/(2n). Then
  1−u(mε)·x ≤ σ²+π²/(8n²),
so F=arccos(u(mε)·x)=O(K/n), since 1−cos F≥2F²/π² for 0≤F≤π. In this fixed normal direction take the two consecutive available angular offsets (including the virtual endpoints) which bracket F. The angle gap is ≤2π/n and both are at most F+2π/n. Their cosines differ by O(K/n²) using |sin t|≤t. Therefore the cell lies in a strip of width O(K/n²) in this normal. Combining with the transverse diameter bound gives area O(K/n³).

### 3. Two fine bracketing strips away from the extremes

Now r>K/n and σ>K/n, giving M=nrσ>K/√2 since max(r,σ)≥1/√2. Parameterize normals as u(φ+α), where available values of α belong to the lattice εZ−φ. The angle describing the offset through x is
  F(α)=arccos(r cos α).
On 0≤α≤(7/10)σ, elementary differentiation gives
  F'(α)=r sin α / sqrt(σ²+r² sin²α),
  F''(α)=rσ² cos α / (σ²+r² sin²α)^(3/2).
Thus (r/(3σ)) ≤ F'' ≤ r/σ there: cos α≥1−(7/10)²/2, and (1+(7/10)²)^(3/2)<2. Also σ≤sin F≤sqrt(1+(7/10)²)σ. We will find fine brackets near two stationary points of G(α)=F(α)−(p/q)α.

* First set p/q=0/1, with stationary point α*=0.
* Second set q=ceil(2/r), p=1. Then r/3≤p/q≤r/2, while q≤3/r. The stationary point occurs at
    sin α* = (p/q) σ / (r sqrt(1−(p/q)²)).
  Consequently σ/3≤α*≤(2/3)σ. For the upper bound use sin α*≤σ/√3 and convexity of arcsin on [0,1/√3] to get α*≤σ arcsin(1/√3)<(2/3)σ (e.g. sin(2/3)>1/√3 by the cubic lower bound).

The following construction applies to both. Put δ=√(σ/(nr)), and take a lattice subsequence with spacing h=2qε: from any fixed m0 use m=m0+2qℓ. Note h≤6π/(nr)≤δ and 9δ≤σ/30 because M≫1 (explicit K above). Take its first normal α_a≥α*, so α_a−α*<h. Let α_b be its first normal ≥α*+8δ, so α_b−α*≤9δ and all these normals lie in [α*,(7/10)σ]. On the subsequence, allowable j=j0+2pℓ with j0≡m0 mod 2 give a constant candidate intercept jε−(p/q)α. As j0 varies among all integers of this parity the intercepts have spacing 2π/n. Temporarily allow unrestricted j0; validity of the two chosen chord indices will follow below.

Choose the first such intercept L strictly above G(α_a). Its gap from G(α_a) is at most 2π/n. Since G'(α*)=0, the curvature bounds show
  G(α_b)−G(α_a)
    ≥ (r/(2σ))[(8δ)²/3−h²]
    ≥ (64/3−1)/(2n) > 2π/n.
Hence the values of G−L cross zero at two adjacent subsequence points. At both crossings points their absolute values are at most
  E=9hδr/σ ≤ 9/n.
This uses that the spacing is h and G' is bounded above by 9δr/σ throughout. At these two normals the candidate j satisfies jε=F+(L−G); since F≥σ>K/n, F≤π/2, and E≤σ/10, the indices are in 1,…,n−1. If equality G=L occurred, its candidate would also be valid and x would lie on a chord, contrary to choice of an interior x. Thus the two valid lines have x on opposite offset sides. By the mean value theorem and sin F≤sqrt(1+(7/10)²)σ, their signed projection distances to x have absolute values ≤2σE =18hδr.

The two line normals differ by h, so they are not literally parallel. Let u_a denote the first normal, u_b the later normal. Since F is arccos of the projection, G<L at u_a means the projection of x is above its chord offset, while at u_b it is below. For all y in the cell and w=y−x, this gives
  u_a·w≥−18hδr,   u_b·w≤18hδr.
By the coarse bound |w|≤D/n and |u_a−u_b|≤h, the two inequalities place the cell in one actual strip in direction u_a of width at most 36hδr+Dh/n ≤(36+D)hδr. The last relation holds since nrσ≥1.

For the stationary direction with q=1, hδr=O(√(rσ)/n^(3/2)). For the one with q=ceil(2/r), it is O(√(σ/r)/n^(3/2)). Their product is O(σ/n³). The stationary angles are separated by at least σ/3, and each first crossing normal lies between its stationary angle and that angle+9δ. Thus their separation is between σ/4 and 7σ/10, and its sine is at least σ/(2π). The intersection of the two strips is a parallelogram of area equal to the product of their widths divided by this sine, hence O(n^−3). This proves the desired normalized upper bound in the last region also.

Since side length in the circumradius-one model is 2 sin(π/n) and sin(π/n)≥2/n, division by 4 sin²(π/n) gives the stated O(1/n) bound for unit side lengths.

### 4. Lower bound and exact boundary cell

This computation is already indicated in the original question; included for self-containment. Again take circumradius one and write ε=π/n, this time rotating so the boundary edge has endpoints at angles ±ε, with its two next neighboring vertices at ±3ε. The shallow diagonals (−ε,3ε) and (−3ε,ε) intersect at (cos(2ε)/cos ε,0). No diagonal from one edge endpoint enters the triangle between the shallow diagonals and the boundary edge: all other rays at each endpoint are farther inward. No diagonal connecting the other vertices can enter either, since all their endpoints lie in the half-plane y_1≤cos(3ε) and the small triangle lies strictly above that line. The latter follows from cos(2ε)−cos ε cos(3ε)=sin(3ε)sin ε>0 for n≥4. Thus the triangle is a whole noncentral cell, area sin³ ε/cos ε, or tan ε/4 after side normalization. In particular infimum nA_n is at least π/4, but it is not shown here that this lower bound equals the infimum, nor what the supremum actually is.

### 5. Petrov’s explicit inradius question, and the center-touching cells for even n

The same estimates prove the specific numerical inradius bound 10000/√n asked in Petrov’s primary comment, in the unit-side normalization. In fact take K=1000 and let x be the center of any disk contained in a noncentral cell, with the same r and σ in circumradius-one coordinates. If r≤K/n, the disk’s rotation through 2π/n lies in a different cell, so its radius is at most half the center displacement, namely r sin(π/n). On dividing by the side length its radius is at most r/2≤500/n. If σ≤K/n, the radial fixed-family strip width in step 2 is at most 25K/n² (use F≤3K/n and 2π(3K+2π)≤25K); a disk radius is at most half a strip width, then division by the side length at least 4/n gives unit-side radius ≤3125/n. Otherwise M≥1000/√2 and use only the radial p/q=0/1 bracket. The same proof works with this smaller K: h≤δ and the largest α is 9δ≤(7/10)σ, since the stationary angle is zero; E≤9/n≤σ/10. Its width is at most (36+8π)(2π)√(rσ)/n^(3/2). Using rσ≤1 and dividing first by 2 and then by the side length, the radius is less than 50/√n. In all cases it is strictly less than 10000/√n. This is a corollary within the same note, not an independent campaign result.

For even n the cells whose closures contain the origin all have exactly the same area as the boundary triangle. Diameter chords divide the plane at the origin into n sectors of angle 2ε. The n oriented chords at smallest positive distance from the origin have offset sin ε, and normals u(mε) of fixed parity m opposite to n/2, one every 2ε. Their inside half-planes form a regular n-gon of circumradius tan ε. All remaining positive offsets are at least sin(2ε)≥tan ε for n≥4, so no such lines cut its interior. Its intersection with each diameter sector is exactly the origin-touching cell. These sectors are congruent, the small regular n-gon has area n sin² ε tan ε (decompose into n triangles of height sin ε), and the normalized sector area sin² ε tan ε agrees with the boundary triangle's sin³ ε/cos ε. No claim that these are the largest cells is needed.

## Priority

The 2022 MathOverflow primary and its MSE twin display zero answers (not just no accepted answer), and the comments give numerical evidence and an orthogonal-family suggestion, not a uniform upper bound on n times the area. MathWorld cites the same question in its [polygon diagonal arrangement](https://mathworld.wolfram.com/PolygonDiagonalIntersectionGraph.html) background, where Poonen–Rubinstein count intersections but do not address these size bounds. Exact source ID/title and unusual terms in broad web, LeftToSolve and the full private research tree surfaced no prior matching resolution of the boundedness question. The stated numerical radius bound is a corollary, while the stronger suggested boundary-cell asymptotic is not asserted. The exact infimum and supremum are explicitly unresolved in this note.
