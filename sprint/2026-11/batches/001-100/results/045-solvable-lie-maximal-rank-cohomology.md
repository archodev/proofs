# A maximal-rank solvable Lie algebra with unexpectedly small second cohomology

**Primary source:** [original statement](https://arxiv.org/html/2602.09200#S5).

**Scope:** Conj. 5.8: explicit 134-dimensional maximal-rank solvable example has dim H²=21 versus either intended lower bound 35 or 29 for the ambiguous sign.

**Replay:** [045-verify-cohomology.py](../replay/045-verify-cohomology.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Full counterexample, valid for both possible signs of “difference between.”** Source: [Cohomological rigidity of solvable Lie algebras of maximal rank, arXiv:2602.09200v1, §5](https://arxiv.org/html/2602.09200#S5). The paper's standing hypotheses (i)–(ii) are in §2. In particular rank equals number of generators, weight spaces are one-dimensional, and whenever two distinct weights have a weight as sum, their bracket must be nonzero. The construction below meets all of these, without relying on a zero bracket for any resonant pair or on higher weight multiplicity.

## 1. The explicit nilradical and maximal solvable extension

Let I={0,1,2,3,4,5,6}. The nilradical N has basis e_A for every nonempty subset A of I (127 elements), and `u_A=Σ_{i∈A} u_i`, with the u_i the standard integral weight vectors. Choose the skew bilinear form Ω on Z⁷ by assigning, in lexicographic order of pairs i<j, the values Ω(u_i,u_j)=2^0,2^1,…,2^20; skewness gives the reverse entries. Set
```
[e_A,e_B] = Ω(u_A,u_B) e_(A∪B), if A∩B=∅,
          = 0, otherwise.
```
For pairwise disjoint A,B,C, write X=Ω(u_A,u_B), Y=Ω(u_B,u_C), Z=Ω(u_C,u_A). The cyclic Jacobi coefficients are X(Y−Z), Y(Z−X), Z(X−Y), with sum zero. If some sets intersect, all three iterated brackets are zero: for each term either its inner pair intersects or their union intersects the third set. Thus this is a Lie algebra over Q and hence over C. Brackets increase total weight length, so N is nilpotent.

For disjoint nonempty A,B, the coefficient Ω(u_A,u_B) is a nonempty signed sum of distinct powers of 2. Its largest power exceeds the sum of all smaller powers, so this coefficient never vanishes. Consequently every nonsingleton root is generated inductively by brackets from the singletons, and [N,N] is precisely the span of nonsingletons. The seven singletons give a 7-dimensional abelianization.

Let T=C⁷ act diagonally by [t,e_A]=u_A(t)e_A. Additivity of weights makes this a torus of derivations, and its distinct weight spaces all have dimension one. Every torus of a nilpotent N injects into its action on N/[N,N]: a derivation acting trivially there raises the lower central series filtration, hence is nilpotent; if it is also semisimple, it is zero. Simultaneous diagonalization on the seven-dimensional abelianization then gives torus rank≤7. Our T attains this, so N is of maximal rank. In R=N⋊T the nilradical is exactly N: if an element has a nonzero T component then its adjoint action on N is triangular in total weight length with a nonzero singleton-weight diagonal entry, so cannot be nilpotent. Every element of a nilpotent ideal of R acts nilpotently on R (its adjoint maps R into the ideal and is nilpotent there), hence such an ideal lies in N. Therefore R is exactly the paper's maximal solvable extension, of dimension 134. In particular all source conditions (i)–(ii) hold. There is never a doubled weight 2u_A in this root system.

## 2. The two possible values of p

If |A|=k, unordered resonant distinct pairs of positive weights summing to u_A correspond to set partitions of A into 2 nonempty blocks, and triples correspond to partitions into 3 blocks. The possible readings of the source “difference between” give:
```
k                        1   2   3   4   5   6    7
number of pairs         0   1   3   7  15  31   63
number of triples       0   0   1   6  25  90  301
```
Hence pairs minus triples >1 for exactly the size-3 weights: p=C(7,3)=35. Triples minus pairs >1 for exactly size 5, 6 and 7: p=C(7,5)+C(7,6)+C(7,7)=29. With unsigned difference p=64. The published conjecture does not restrict to central weights. All three interpretations are contradicted by the exact dimension 21 proved below. The cohomologically natural interpretation is pairs minus triples (the former are scalar cochain parameters; the latter are equations), and this construction directly disproves that interpretation.

## 3. Why only the invariant nilradical complex remains

The [Hochschild–Serre factorization used in the paper, §2](https://arxiv.org/html/2602.09200#S2) gives
```
H²(R,R) ≅ ⊕_{i+j=2} Λ^i T* ⊗ H^j(N,R)^T.
```
One can also see this directly: nonzero T-weight subcomplexes of the full Chevalley–Eilenberg complex are contractible by Cartan's homotopy dι_t+ι_t d=L_t for a t on which the weight is nonzero. The weight-zero complex decomposes into Λ^i T* times the T-invariant nilradical complex; the horizontal terms vanish by T-equivariance and commutativity of T, leaving just the internal nilradical differential.

The invariant H⁰(N,R) is zero: an invariant degree-zero element belongs to T and commutes with all singleton root vectors only if it is zero. An invariant 1-cochain has the form g(e_A)=x_A e_A. For disjoint A,B its differential is
```
(d₁g)(e_A,e_B)=Ω(u_A,u_B)(x_A+x_B−x_(A∪B)) e_(A∪B).
```
All these Ω are nonzero, so the kernel consists exactly of x_A=Σ_{i∈A}x_{ {i} }; these are the restrictions of adjoint operators from T, hence are degree-zero coboundaries. Therefore invariant H¹(N,R)=0, d₁ has rank 127−7=120, and no i>0 contribution survives in degree 2. For cochain degrees ≥1, all invariant outputs are in N because every nonempty sum of positive input weights is positive.

Thus H²(R,R) is the invariant nilradical H². Its C² has a basis indexed by disjoint unordered pairs (A,B), A<B under binary-mask order (966 columns); C³ has a basis indexed by disjoint unordered triples A<B<C (1701 rows). For a pair cochain f, the scalar of the d₂ row attached to A,B,C is
```
 Ω(A,B∪C) f(B,C) − Ω(B,A∪C) f(A,C) + Ω(C,A∪B) f(A,B)
 − Ω(A,B) f(A∪B,C) + Ω(A,C) f(A∪C,B) − Ω(B,C) f(B∪C,A).
```
Here Ω(A,B) means Ω(u_A,u_B) and reordering pair inputs changes sign. The exact modular replay below gives rank(d₂) modulo the prime 1,000,003 equal to 825. Since a minor which is nonzero over this field is also nonzero over C, rank_C(d₂)≥825. Therefore
```
dim H²(R,R) ≤ 966−825−120=21.
```
This upper bound alone already refutes all readings of Conjecture 5.8.

## 4. Matching lower bound: the dimension is exactly 21

Varying the 21 independent coefficients of Ω gives 21 infinitesimal cocycles (any skew bilinear Ω in the formula gives Jacobi). Another cocycle is the vector with coordinate Ω(A,B)^3. To see this without a separate cocycle computation, over formal series give e_A,e_B the product exp(t Ω(A,B)) e_(A∪B) for disjoint A,B and zero otherwise. Its associativity follows from bilinearity, and from all products of three being zero if some sets intersect. The scaled commutator is the Lie bracket sinh(t Ω(A,B))/t; it has constant term Ω(A,B) and coefficient at t² equal to Ω(A,B)^3/6. The coefficient of t² in Jacobi is precisely the cocycle condition for this cubic direction.

The matrix formed by the 127 columns of d₁ and these 22 cocycle columns has modular rank 141 (the submatrix with only linear Ω variations has modular rank 140). Thus their combined span in Z² has dimension at least 141 over C, and dim H²≥141−120=21. We obtain **dim_C H²(R,R)=21**.

## 5. Exact arithmetic replay, Python 3, no dependencies

```python
from itertools import combinations
from math import isqrt
P = 1_000_003
assert all(P % d for d in range(2, isqrt(P)+1))
r = 7
points = range(1, 1 << r)
coordinates = list(combinations(range(r), 2))
components = {a: [i for i in range(r) if (a >> i) & 1] for a in points}
table = {(i,j): (-1 if i > j else 1) * (1 << k)
         for k,(a,b) in enumerate(coordinates) for i,j in ((a,b),(b,a))}
pairs = [(a,b) for a,b in combinations(points,2) if not (a & b)]
triples = [(a,b,c) for a,b,c in combinations(points,3)
           if not ((a & b) | (a & c) | (b & c))]
counts = {a: [0, 0] for a in points}
for a,b in pairs:
    counts[a | b][0] += 1
for a,b,c in triples:
    counts[a | b | c][1] += 1
assert len(pairs) == 966 and len(triples) == 1701
assert sum(a-b>1 for a,b in counts.values()) == 35
assert sum(b-a>1 for a,b in counts.values()) == 29
assert sum(abs(a-b)>1 for a,b in counts.values()) == 64
index = {pair:j for j,pair in enumerate(pairs)}
def omega(a,b):
    return sum(table[i,j] for i in components[a] for j in components[b])
def rank(rows):
    pivots = {}
    for values in rows:
        row = [v % P for v in values]
        for j, v in enumerate(row):
            if not v: continue
            if j in pivots:
                ref = pivots[j]
                for k in range(j,len(row)):
                    row[k] = (row[k] - v*ref[k]) % P
            else:
                u = pow(v,-1,P)
                pivots[j] = [x*u % P for x in row]
                break
    return len(pivots)
def d2_rows():
    for a,b,c in triples:
        row = [0]*len(pairs)
        def add(x,y,v):
            if x>y: x,y,v=y,x,-v
            row[index[x,y]] += v
        add(b,c,omega(a,b|c))
        add(a,c,-omega(b,a|c))
        add(a,b,omega(c,a|b))
        add(a|b,c,-omega(a,b))
        add(a|c,b,omega(a,c))
        add(b|c,a,-omega(b,c))
        yield row
def aug_rows():
    for a,b in pairs:
        v = omega(a,b)
        assert v
        row = [0]*len(points)
        row[a-1] = row[b-1] = v
        row[(a|b)-1] = -v
        for i,j in coordinates:
            row.append(((a>>i)&1)*((b>>j)&1) - ((b>>i)&1)*((a>>j)&1))
        row.append(v**3)
        yield row
assert rank(d2_rows()) == 825
assert rank(row[:127] for row in aug_rows()) == 120
assert rank(row[:-1] for row in aug_rows()) == 140
assert rank(aug_rows()) == 141
print('invariant H2 dimension 21; both possible p counts 35 and 29 exceed it')
```

## 6. Scope and alternatives

An independent short counterexample to the literal triple-minus-pair direction (even if one adds a central-weight restriction) is the upper triangular Borel in sl₆. The nilradical has interval weights, independent primitive simple intervals, and each resonant pair brackets nontrivially. For the central highest root E₁₆, there are four pairs of subintervals and six triples, so p≥1 in the triple-first direction. A weight-invariant cocycle has coefficients c_ijk on pairs E_ij,E_jk, and from the adjacent triple E_ij,E_jk,E_kl the equation c_jkl−c_ikl+c_ijl−c_ijk=0. Set x_1j=0 and x_ij=c_1ij for i>1; then c_ijk=x_ij+x_jk−x_ik for all triples, so the cocycle is exact. H⁰ and H¹ invariants vanish by the argument in §3, thus H²=0.

If one modifies the published conjecture to count only **central** roots and requires pairs minus triples >1, that is a different statement and indeed follows from a simple count under the standing conditions. For each such λ, the space of cocycles supported only in output λ has dimension at least m₂(λ)−m₃(λ); because e_λ is central, the three action terms vanish and each triple gives at most one equation. To intersect the sum of those spaces with B², a coboundary supported on selected central roots must satisfy x_η=x_α+x_β whenever η=α+β is not selected. In particular all noncentral x_η must be additive sums of primitive coefficients by recursive decomposition (none of their summands can be central, because all resonant pair brackets are nonzero). Any pair summing to a selected central λ also uses noncentral input weights. Its coboundary values are consequently a single multiple of the bracket coefficients for that λ. The intersection has dimension at most one per selected root, giving the claimed modified lower bound. Conjecture 5.8 does **not** include that restriction, and the 134-dimensional counterexample addresses the published statement.

The primary source was checked directly; no exact prior result was found in a targeted search.

Replay verified at both tested primes 1,000,003 and 1,000,033 (substitute P), with identical ranks and exact dimension output.
