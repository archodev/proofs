# Eight convex faces of equal area and perimeter, all incongruent

**Source:** [Original problem](https://mathoverflow.net/questions/395013/convex-polyhedra-with-non-congruent-faces).

**Full yes to the precise 2021 question [MO395013](https://mathoverflow.net/questions/395013/convex-polyhedra-with-non-congruent-faces).** There is a strict convex, simple 3-polytope with the incidence structure of a hexagonal prism. Its two hexagonal and six quadrilateral facets have exactly equal area and exactly equal perimeter, but no two are congruent. The proof specifies an exact algebraic polytope by an isolated root of a small system and rigorously certifies the root by integer interval arithmetic. The displayed decimals are rational centers of the root box, not claims of exact equality for the center polytope itself. No minimal face count is claimed.

## Why triangles are the wrong starting point

Every two adjacent triangular facets in a polyhedron have a side of the same length a. If they share area A and semiperimeter s, Heron's formula fixes the product of s−b and s−c as A²/[s(s−a)], while their sum equals a; hence the unordered pair {b,c} is fixed and the triangles are congruent by SSS. This was published as Observation 3 in [Kupavskii–Pach–Tardos, Tilings with noncongruent triangles](https://cims.nyu.edu/~pach/publications/TriangularTilings040818.pdf), with a different elementary explanation. In particular, the desired polytope cannot be all-triangular or even contain adjacent triangular facets. Pak's source answer suggesting a perturbation from twelve equilateral triangles is heuristic only and cannot work if it retains the all-triangular facet structure. General perturbation could change facet side counts, so the obstruction does not refute every conceivable use of his starting shape.

## Construction and analytical certificate

Index eight supporting planes by 0 to 7, with plane i given by p_i·x=1 and inward halfspace p_i·x≤1. Planes 0 and 1 are the two hexagonal caps. For each cap j=0,1 and i=0,...,5 (side index modulo 6), define vertex v_(6j+i) as the intersection of planes j, 2+(i−1 mod 6), and 2+i. If their normals are a,b,c, the vertex is (b×c+c×a+a×b)/[a·(b×c)]. The specified facet cycles are [0,1,2,3,4,5], [6,7,8,9,10,11] and [i,i+1,i+1+6,i+6] with i+1 reduced modulo 6 before adding 6. For a listed cyclic polygon w_1,...,w_k, use perimeter Σ|w_(i+1)−w_i| and area (1/2)|Σ w_i×w_(i+1)|.

Let F in R^14 consist of seven differences of perimeter from facet 0, followed by seven differences of area from facet 0. Fix the ten inactive entries of the 24-dimensional plane coefficient array exactly to the rational center values below. Write c for the remaining 14 rational central entries in row-major index order, and let B be the closed infinity-norm ball of radius r=10^−15 around c. All determinants and square-root arguments in F stay nonzero and positive, respectively, on B, as verified by the interval routine (so F is continuously differentiable on a neighborhood of B).

Let M be the exact rational inverse of the matrix whose entries are the midpoints of the central interval Jacobian F′(c). Integer-arithmetic certification gives throughout B

    ||I−M F′(x)||_∞ < 10^−9,      ||M F(c)||_∞ < 10^−22.

Thus x ↦ x−MF(x) contracts B into itself: its deviation from c is at most 10^−22+10^−9 r<r. Banach's theorem gives a unique fixed point x* in B, and M invertible implies F(x*)=0. This exactly defines the witness. It is algebraic since equations and inequalities defining B and the positive square roots are semialgebraic over Q with a unique solution (real-closed-field quantifier elimination).

**Actual maximal facets.** The verifier proves p_j·v_i<2/3 for every nonincident pair and strict planar turns with a consistent sign around every listed face. The 12 candidate vertices are distinct, since their incident triples differ and all nonincident inequalities are strict. They are exposed vertices of their convex hull: three independent supporting equations have their unique joint solution there. This hull is full-dimensional since one cap has three noncollinear vertices and every opposite-cap vertex is off its plane. Each of the eight supporting plane sections is exactly its prescribed polygon: consecutive vertices share exactly one additional plane, yielding their supporting edge, and the nonincident bounds leave no other listed vertex on that line. Each prescribed edge is incident to two prescribed facets. Since the facet adjacency graph of a convex 3-polytope is connected, there is no additional facet: a path from a listed to an unlisted facet would use a second neighbor across an edge already having its two facets. Therefore these are all maximal facets, not subdivisions.

**Noncongruence.** The shortest-edge lengths in facet-number order, approximated, are 0.5575482, 0.5152264 (hexagon pair), and 0.5152264, 0.6955149, 0.6423758, 0.5768255, 0.6722864, 0.5575482 (six quadrilaterals). Their interval enclosures are disjoint within each side count; equal numbers across counts are shared edges and are immaterial. The common area is between 1.28149206419566 and 1.28149206419576; the common perimeter is between 4.84002039058966 and 4.84002039058983 (display rounding only, equality is F=0).

## Replay

Put the following blocks in witness.json and certify.py in the same directory and run python certify.py without optimization flags. Standard library only. All endpoints are integer multiples of 2^−140 with exact lower/upper rounding under operations. The array called M encloses the exact rational inverse produced by exact Fraction Gaussian elimination. The actual tested row-sum and center-shift bounds have numerical displays 3.997e−10 and 3.509e−24. Nonincident dot upper display is 0.654688.

```json
{
  "planes": [
    "-0.253948468176106796985995",
    "0.330368633707300312963640",
    "-1.08535614410042544964021",
    "0.309213000000000000000000",
    "-0.417417000000000000000000",
    "1.38109200000000000000000",
    "0.162223000000000000000000",
    "-2.35404100000000000000000",
    "-0.267277699001858838306136",
    "1.31283569644297513553232",
    "-1.08711700000000000000000",
    "-0.0407020000000000000000000",
    "0.556254365051030954603913",
    "1.98983000000000000000000",
    "0.0641170000000000000000000",
    "-0.161361180247231379926217",
    "2.31614763381268654961643",
    "0.246595565002427121028107",
    "-1.10040829121658341526439",
    "0.913251000000000000000000",
    "0.00269332548841905797753497",
    "-0.513494353755383367222649",
    "-1.90777003552305878338104",
    "-0.00891581896200375164949075"
  ],
  "active": [
    0,
    1,
    2,
    8,
    9,
    12,
    15,
    16,
    17,
    18,
    20,
    21,
    22,
    23
  ]
}
```

```python
#!/usr/bin/env python3
"""Exact 8-face existence certificate; standard Python only."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json
S=1<<140
def ceil(a,b): return -((-a)//b)
class IV:
    # endpoints are integers in units of 2**-140.
    def __init__(self,a,b): self.a,self.b=a,b
    @staticmethod
    def box(a,b):
        a,b=Q(a)*S,Q(b)*S
        return IV(a.numerator//a.denominator,ceil(b.numerator,b.denominator))
    @staticmethod
    def exact(a): return a if isinstance(a,IV) else IV.box(a,a)
    def __neg__(self): return IV(-self.b,-self.a)
    def __add__(self,z):
        z=IV.exact(z); return IV(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __sub__(self,z): return self+-IV.exact(z)
    def __rsub__(self,z): return -self+z
    def __mul__(self,z):
        z=IV.exact(z); q=[a*b for a in (self.a,self.b) for b in (z.a,z.b)]
        return IV(min(q)//S,ceil(max(q),S))
    __rmul__=__mul__
    def recip(self):
        assert self.a*self.b>0
        return IV(S*S//self.b,ceil(S*S,self.a))
    def __truediv__(self,z): return self*IV.exact(z).recip()
    def __pow__(self,p):
        assert p==2
        return IV((min(self.a*self.a,self.b*self.b) if self.a*self.b>0 else 0)//S,
                  ceil(max(self.a*self.a,self.b*self.b),S))
    def sqrt(self):
        assert self.a>=0
        a,b=isqrt(self.a*S),isqrt(self.b*S)
        return IV(a,b+(b*b<self.b*S))
    def mag(self): return Q(max(-self.a,self.b),S)
    def mid(self): return Q(self.a+self.b,2*S)
    def info(self): return float(Q(self.a,S)),float(Q(self.b,S))
data=json.loads(Path(__file__).with_name('witness.json').read_text())
C=[Q(x) for x in data['planes']]
J=data['active']
N=len(J)
r=Q(1,10**15)
Z=IV.exact(0); O=IV.exact(1)
class AD:
    def __init__(self,v,d=None):
        self.v=IV.exact(v); self.d=[Z]*N if d is None else d
    @staticmethod
    def of(x): return x if isinstance(x,AD) else AD(x)
    def __neg__(self): return AD(-self.v,[-x for x in self.d])
    def __add__(self,z):
        z=AD.of(z); return AD(self.v+z.v,[a+b for a,b in zip(self.d,z.d)])
    __radd__=__add__
    def __sub__(self,z): return self+-AD.of(z)
    def __rsub__(self,z): return -self+z
    def __mul__(self,z):
        z=AD.of(z); return AD(self.v*z.v,[a*z.v+self.v*b for a,b in zip(self.d,z.d)])
    __rmul__=__mul__
    def __truediv__(self,z):
        z=AD.of(z); q=z.v.recip(); v=self.v*q
        return AD(v,[(a-v*b)*q for a,b in zip(self.d,z.d)])
    def __pow__(self,p):
        assert p==2
        return AD(self.v**2,[2*self.v*d for d in self.d])
    def sqrt(self):
        v=self.v.sqrt(); return AD(v,[d/(2*v) for d in self.d])
def cross(a,b):
    return [a[(k+1)%3]*b[(k+2)%3]-a[(k+2)%3]*b[(k+1)%3] for k in range(3)]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sub(a,b): return [x-y for x,y in zip(a,b)]
n=6
F=[list(range(n)),list(range(n,2*n))]+[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]
I=[[j,2+(i-1)%n,2+i] for j in range(2) for i in range(n)]
def calc(g):
    P=[g[i:i+3] for i in range(0,len(g),3)]
    V=[]
    for i in I:
        a,b,c=[P[k] for k in i]
        X,Y,Z=cross(b,c),cross(c,a),cross(a,b)
        det=dot(a,X)
        V.append([(x+y+z)/det for x,y,z in zip(X,Y,Z)])
    L=[]; A=[]
    for f in F:
        W=[V[i] for i in f]
        T=list(zip(W,W[1:]+W[:1]))
        L.append([sum((x-y)**2 for x,y in zip(a,b)).sqrt() for a,b in T])
        A.append(sum(sum(c)**2 for c in zip(*(cross(a,b) for a,b in T))).sqrt()/2)
    E=list(map(sum,L))
    return [e-E[0] for e in E[1:]]+[a-A[0] for a in A[1:]],P,V,L,A,E
def inverse(a):
    a=[list(row)+[Q(i==j) for j in range(N)] for i,row in enumerate(a)]
    for i in range(N):
        k=max(range(i,N),key=lambda k:abs(a[k][i]))
        a[i],a[k]=a[k],a[i]
        q=a[i][i]; assert q
        a[i]=[v/q for v in a[i]]
        for j in range(N):
            if j!=i:
                q=a[j][i]; a[j]=[b-q*c for b,c in zip(a[j],a[i])]
    return [row[N:] for row in a]
def X(r):
    g=[AD(q) for q in C]
    for k,i in enumerate(J):
        g[i]=AD(IV.box(C[i]-r,C[i]+r),[O if j==k else Z for j in range(N)])
    return g
f0,*_=calc(X(0))
f,P,V,L,A,E=calc(X(r))
M=[[IV.exact(q) for q in row]
   for row in inverse([[q.mid() for q in h.d] for h in f0])]
# M encloses the exact inverse of the midpoint Jacobian.
l1=max(sum((IV.exact(i==j)-sum(M[i][k]*f[k].d[j] for k in range(N))).mag()
           for j in range(N)) for i in range(N))
l0=max(sum(M[i][k]*f0[k].v for k in range(N)).mag() for i in range(N))
assert l1<Q(1,10**9)
assert l0<Q(1,10**22)
assert l0+l1*r<r
print("contraction norm <",float(l1),"center shift <",float(l0))
# nonincident halfplanes strictly exclude equality; each listed vertex is
# intersection of three nonparallel planes, otherwise AD division failed.
mx=max(dot(x,p).v.b for i,x in enumerate(V) for j,p in enumerate(P) if j not in I[i])
assert mx*3<2*S
print("maximum nonincident p.v <",float(Q(mx,S)))
for k,f in enumerate(F):
    W=[V[i] for i in f]
    turns=[dot(cross(sub(b,a),sub(c,b)),P[k]).v for a,b,c in zip(W,W[1:]+W[:1],W[2:]+W[:2])]
    assert all(t.a>0 for t in turns) or all(t.b<0 for t in turns)
mins=[IV(min(l.v.a for l in ls),min(l.v.b for l in ls)) for ls in L]
for i,f in enumerate(F):
    for j in range(i):
        if len(f)==len(F[j]):
            assert (mins[i]-mins[j]).a>0 or (mins[i]-mins[j]).b<0
print("common area",A[0].v.info(),"common perimeter",E[0].v.info())
print("shortest sides",*[q.info() for q in mins])
print("PASS")

```

## Method and priority (28 November 2026)

The starting model was a right prism of height 2 above an equilateral convex hexagon of side length 1 and area 2, so all eight areas are 2 and all eight perimeters are 6. One such hexagon has opposite edge vectors from the ordered first half (1,0), (3/5,4/5), (u,v), where u=(−3−2√11)/10 and v=(3+2u)/4; area is the sum of their three ordered determinants. Numerical least squares from nearby skew plane sets discovered a candidate with separated face shapes. QR column pivoting selected the 14 varying plane coordinates, then high-precision Newton iteration found its rationally rounded center. That discovery procedure is not relied on in the proof.

Exact-wording, synonym and linked discussion searches found no earlier 3-dimensional solution. MO395013 still has only Pak's conjectural answer. [MO484946](https://mathoverflow.net/questions/484946/are-there-convex-polyhedrons-with-isosceles-triangular-faces-that-are-also-mutua/484947) treats isosceles/incongruent triangular faces without the simultaneous equations, and [MO466689](https://mathoverflow.net/questions/466689/polyhedrons-with-mutually-non-congruent-faces-all-of-equal-area) concerns equal area with conjunction cited back to this problem. Frettlöh–Richter prove fair partitions of the entire Euclidean plane into noncongruent polygons, not a convex polyhedral surface with true maximal faces. Distinguish the elementary known triangular obstruction from the new positive existence construction. Nothing was published or sent outside.
