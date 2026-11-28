# A 316-point counterexample to the strong spatial projection conjecture

**Primary source:** [Original problem](https://arxiv.org/html/2610.38864v1#S2).

**Verified scope:** An affinely full lattice set has an even number of projected points in every line-parallel projection onto a two-dimensional quotient. Not a weak scalar-projection counterexample.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [verify-line-projections.py](../replay/105/verify-line-projections.py)

---

# Exact counterexample to Kalmanovich–Nivasch Conjecture 2.1

**Status: full disproof of the strong 3D line-all-even conjecture.** Proved by finite exact integer certificate, independently verified with two methods. This does **not** refute the weaker Seoane-Sepúlveda Question 1.1 regarding projections **onto** lines (occupied parallel planes). The witness itself occupies nine distinct planes x=−4,…,4, so explicitly satisfies the weaker conjecture's desired odd count.

Original precise conjecture: https://arxiv.org/html/2610.38864#S2 (Kalmanovich–Nivasch, arXiv:2610.38864v1, 28 October 2026). Every finite S affinely spanning R^3 supposedly has a direction d for which the number of affine lines parallel to d and incident with S is odd. Targeted web searches for the exact conjecture, authors, arXiv identifier and later proofs reported the same source and summaries, no prior disproof located. Section 8 only excludes candidates with a projection covered by ≤6 parallel lines in the planar height-rigidity formulation, and Section 9 explicitly leaves ≥8 open.

## Coordinates

Let G act by all six coordinate permutations and multiplication by any of the four sign vectors of product +1. Take S to be the union of G-orbits of these 18 integer seeds, with duplicates removed:
```
(-4,-4, 3) (-4,-4,-1) (-4,-3,-2) (-4,-3, 2) (-4,-3, 0)
(-4,-2,-1) (-4,-2, 1) (-4,-1, 0) (-3,-3, 3) (-3,-3, 2)
(-3,-3,-1) (-3,-3, 0) (-3,-2,-1) (-3,-1, 1) (-3,-1, 0)
(-2,-2,-1) (-2,-1, 1) (-2,-1, 0)
```
All 316 points are in the integer box [-4,4]^3. The four points (-4,-4,3), (-4,-4,-1), (-4,-3,-2), (-3,-4,-2) are in S. The determinant of the last three differences from the first is +4, hence the set spans R^3.

## Exhaustive exact verification

A direction not parallel to the difference of a pair of S has one occupied line per point, so has 316 occupied lines. It is enough to check every secant direction. Normalize each nonzero integer difference by its positive gcd and flip the sign so its first nonzero coordinate is positive. This lists each projective direction exactly once. For a fixed nonzero vector d, p and q are on the same affine line parallel to d iff p×d=q×d; thus the number of occupied lines is exactly the cardinality of the set of integer vectors {p×d:p∈S}. There are 1597 secant directions and all their occupied-line counts are even. No floating point operation occurs.

Independent replay: Python cross-product keys and separately JavaScript disjoint-set union merging endpoints for each direction's complete list of secant pairs agreed on both the histogram and parity. There are 37 different occupied-line counts among the 1597 directions; smallest is 80. Reproducible standalone Python verifier (does not use solver):
```python
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd

seeds = [
    (-4,-4,3), (-4,-4,-1), (-4,-3,-2), (-4,-3,2), (-4,-3,0),
    (-4,-2,-1), (-4,-2,1), (-4,-1,0), (-3,-3,3), (-3,-3,2),
    (-3,-3,-1), (-3,-3,0), (-3,-2,-1), (-3,-1,1), (-3,-1,0),
    (-2,-2,-1), (-2,-1,1), (-2,-1,0),
]
signs = [s for s in product((-1, 1), repeat=3) if s[0]*s[1]*s[2] == 1]
S = {tuple(s[i]*u[i] for i in range(3))
     for v in seeds for u in permutations(v) for s in signs}
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def direction(v):
    g = gcd(*v)
    if next(x for x in v if x != 0) < 0:
        g = -g
    return tuple(x//g for x in v)
p0,p1,p2,p3 = (-4,-4,3),(-4,-4,-1),(-4,-3,-2),(-3,-4,-2)
assert {p0,p1,p2,p3} <= S
assert dot(sub(p1,p0), cross(sub(p2,p0),sub(p3,p0))) == 4
D = {direction(sub(a,b)) for a,b in combinations(S,2)}
h = Counter(len({cross(a,d) for a in S}) for d in D)
assert len(S) == 316 and len(D) == 1597
assert not any(i % 2 for i in h)
assert set(a[0] for a in S) == set(range(-4,5))
print(sorted(h.items()))
```

Exact histogram (occupied lines: directions):
```
80:3 102:6 166:4 184:12 190:12 196:12 220:12 222:12 232:24 240:12
244:12 248:24 254:12 256:12 260:36 262:24 266:12 268:24 270:12 272:48
274:24 280:72 282:36 288:12 290:60 292:144 294:12 296:72 298:84
300:120 302:72 304:84 306:96 308:120 310:72 312:108 314:84
```

### Explicit planar non-height-rigid configuration (same resolution, not a second count)

Let M=256, and project p=(x,y,z) to (x+Mz,y+M^2z). The kernel is span((-M,−M^2,1)). The map is injective on our box since nonzero integer differences have each coordinate at most 8 in magnitude. No two nonparallel secants can become parallel: their difference-vector cross product c is a nonzero integer vector with |c_i|≤128, and c·(-M,−M^2,1)≠0 by leading-term dominance (M>128, M^2>128M+128). Thus all parallelism and affine line partitions in secant directions are retained, so the image is all-even in the paper's planar sense. Its original z values define a nonaffine admissible height function: parallel lifted chords preserve their ratios, and an affine z function of the planar image would force the affine dimension of S to be ≤2. This is the same counterexample via Theorem 3.3.

### Discovery method

A SAT variable for each of 55 signed-permutation orbits of lattice points in [-4,4]^3 controls membership of that orbit. For each of the 2017 projective lattice secant directions, form its affine-line fibers L. Require even total size and XOR over all already occupied fibers (OR of the distinct orbit variables with sites in L) to be false. Computationally used the equivalent XOR of (OR over each fiber) XOR (parity of sites in the fiber), taking advantage of the fact that singleton fibers contribute zero and two-site fibers contribute an AND. Exact Z3 through local shared library generated satisfying membership. The proof is the explicit coordinates and verifier above, not trusting solver correctness.


## Smaller exhaustive certificate for parity

For projective directions, the symmetry G plus the harmless choice of sign of d makes the direction representatives exactly the vectors d=(a,b,c) with 0≤a≤b≤c, c>0, gcd(a,b,c)=1. Indeed, if the sign changes to make d nonnegative have odd product then multiply all three by −1 as well; that vector determines the same projective direction. A primitive secant has c≤8 because coordinate differences of S have absolute value at most 8. There are just 118 candidate directions in this sorted nonnegative list, and 95 are secant types (their counts below are <316). The number of distinct (c x−a z,c y−b z) over p=(x,y,z)∈S is the quotient count; equality of both coordinates is exactly equality modulo the line of d since c>0. It yields these small replayable row lists. Within a row c, visit b=0,...,c and then a=0,...,b, omitting triples of gcd different from 1.
```
c=1: 80 102 166
c=2: 184 190 222
c=3: 196 220 248 232 254 260 256
c=4: 244 240 260 266 262 280 272 282 290
c=5: 248 270 268 272 292 268 282 274 296 292 280 290 290 300 298 294 300 296
c=6: 292 272 292 280 298 298 302 304 296 306 300 308 306 306 312
c=7: 292 288 292 292 292 292 296 300 300 300 300 304 302 308 304 306 302 310 308 312 308 304 312 308 312 310 316 314 310 314 310 316 314
c=8: 316 292 316 316 298 316 304 316 316 316 306 316 308 316 312 316 316 316 316 312 316 314 316 314 316 316 316 316 316 316
```
The 18 orbit sizes in displayed order are 12, 12, 24, 24, 24, 24, 24, 24, 4, 12, 12, 12, 24, 12, 24, 12, 12, 24, confirming cardinality 316 since their sorted absolute/sign descriptors differ. A simple visualization can render the nine integer z-slices; each slice of height z from −4 to 4 contains respectively 32,38,32,38,36,38,32,38,32 points. Projection along an axis collapses these to 80 points in the orthogonal plane. Projection onto an axis gives 9 levels; projection onto the body diagonal (1,1,1) gives 19 scalar levels, both odd, making the distinction between the conjectures concrete.

## Related obstruction, not needed for the disproof

The successful planar one-point-modification mechanism of source Sect. 6.2 cannot produce a spatial witness. Let B centrally symmetric about zero, A=(B\{q})∪{p} with p∉B, q∈B, and assume A even. Then B even, so zero is not in B. For distant points, a central reflection pairs all occupied lines except the possible one through 0. Let R be the radial directions of points of B, D_q the directions from q to points of B\{q}, and D_p the directions from p to points of B\{q}. The all-even condition would require D_p=R△D_q, since removal or addition toggles parity iff this direction has no other point on that line. If B spans R^3, choose a plane Π through 0,p,q and restrict to projective directions outside Π, writing each with last coordinate +1. From each antipodal pair off Π the radial projection contributes a center r and the other sets contribute r±tq or r±tp with t>0. If p,q are not parallel, a planar linear functional f annihilating p and positive on q gives max f(D_q)>max f(R)=max f(D_p), contradiction. If p=cq, likewise maxima give a strict inequality between max f(D_p) and max f(D_q) unless |c|=1, since all t>0 and both maxima are ≥max f(R), with the larger displacement becoming strictly larger. But p=±q is in B. If B does not span 3D yet A does, B lies in a plane and p is the unique point off that plane, so every secant from p to any other point has a unique direction, itself an odd-line certificate. Thus an even centrally symmetric B cannot be modified by replacing one point to produce a full spatial line-all-even witness.


## Exact rank of the explicit planar lift

This witness has exactly one nonaffine height degree of freedom, not just at least one. Form the integer matrix of parallelism constraints with one reference chord per direction. Write any pair's oriented difference as g·d for canonical primitive d and signed integer g. A reference (i0,j0,g0) and another pair (i,j,g) give the row with coefficients −g0 at i, +g0 at j, +g at i0, −g at j0 (sum coefficients where indices coincide). This matrix is the planar rigidity matrix up to row scaling and removing redundant chord-pair comparisons, since the projection above preserves parallelism and ratios exactly. Its kernel on spatial data contains 1,x,y,z, independent by the affine basis, so rank ≤312. Modular Gaussian elimination over the field with 1009 elements already found 312 pivots after reading 1137 rows (directions tried in decreasing number of chord pairs). The modular rank lower-bounds the rational and real rank, proving equality. Verifier extension from the Python above:
```python
from collections import defaultdict
A = sorted(S)
bydir = defaultdict(list)
for i,j in combinations(range(len(A)),2):
    diff = sub(A[j],A[i])
    d = direction(diff)
    k = next(t for t in range(3) if d[t])
    bydir[d].append((i,j,diff[k]//d[k]))
prime, piv = 1009, {}
for pairs in sorted(bydir.values(),key=len,reverse=True):
    i0,j0,g0 = pairs[0]
    for i,j,g in pairs[1:]:
        v = [0]*len(A)
        v[i] -= g0
        v[j] += g0
        v[i0] += g
        v[j0] -= g
        for t in range(len(A)):
            x = v[t] % prime
            if x == 0:
                continue
            if t not in piv:
                inv = pow(x,-1,prime)
                piv[t] = [(y*inv) % prime for y in v]
                break
            w = piv[t]
            for u in range(t,len(A)):
                v[u] = (v[u]-x*w[u]) % prime
        if len(piv)==312: break
    if len(piv)==312: break
assert len(piv)==312
```
