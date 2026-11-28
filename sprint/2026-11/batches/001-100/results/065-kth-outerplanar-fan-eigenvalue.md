# Outerplanar graphs beating the conjectured third adjacency eigenvalue

**Primary source:** [original statement](https://arxiv.org/html/2309.08548).

**Scope:** Conj. 1 (in particular Conj. 3): strict λ3 improvement versus fan radius for connected outerplanar n=3q+1 for all q≥4097; separate exact 70-vertex witness.

**Replay:** [065-proof-block-1.py](../replay/065-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

November 28, 2026. [Original conjecture, arXiv:2309.08548](https://arxiv.org/html/2309.08548): fixed k and sufficiently large n=kq+1, the maximum λ_k among connected outerplanar graphs is the spectral radius r of the q-vertex fan F=K1∨P_(q−1), and every extremizer has a cut vertex whose removal leaves k separate copies of F. A connected outerplanar family below has λ_3 strictly greater than r for every integer q≥4097, disproving the numerical equality itself; an additional exact tie family also invalidates the proposed structure if one assumed the value equality. It has exactly λ_3=r but no such cut vertex. Thus if the maximum equals r, the extremizer clause fails; if the maximum exceeds r, the value clause fails. This argument does not assert which clause, separately, fails unless a strict-improvement follow-up is obtained.

## Graph

Use the 6-cycle in order a,x_ab,b,x_bc,c,x_ca,a. Its three alternating vertices a,b,c are called hubs. At a, attach a fan along the edge a–x_ca: the fan hub is a and its rim path has q−1 vertices, one endpoint x_ca and the remaining q−2 all new. Attach its mirror at b along b–x_bc, with endpoint x_bc and q−2 new rim vertices. At c attach a fan sharing only c, with q−1 fresh rim vertices. This is connected and outerplanar: the original cycle is outerplane, as is each fan, and each chosen shared edge occurs on the exterior face of both incident drawings. Glue across the shared edge on the exterior side, retaining every vertex on the new exterior boundary; a vertex-only attachment also preserves outerplanarity. It has 6+(q−2)+(q−2)+(q−1)=3q+1 vertices.

The main core (6-cycle plus the fans at a,b) is 2-connected: the union of two 2-connected graphs meeting in an edge is 2-connected, since deleting any vertex leaves both pieces connected and still intersecting. The fan at c is 2-connected and meets the core only at c. Hence c is the sole cut vertex and G−c has exactly two nonempty components. In particular it cannot yield three fans for any q≥48.

## Exact spectrum at the claimed threshold

For q≥48, write r=λ_1(K1∨P_(q−1)), so r≥√(q−1)>4+2√2. This follows by comparison with the spanning star inside the fan. Let A_P be the adjacency matrix of the rim path, R=(rI−A_P)^{-1}, α=e^T R 1 for endpoint vector e, and β=e^T R e. The low block after deleting all three hubs is three disjoint paths P_(q−1) and the isolated x_ab. Its spectral radius is at most 2<r. Eliminating the rim variables in the fan's own Perron equation gives 1^T R1=r. Since the endpoint participates as an additional neighbor of c for the fan paths at a and b, while x_ab is a common isolated low neighbor of a and b, the Schur complement of the negative definite low block in A_G−rI is exactly

    [ 1/r   1/r    α  ]
    [ 1/r   1/r    α  ]
    [  α     α    2β  ].

The antisymmetric vector (1,−1,0) is in the kernel. On span{(1,1,0)/√2,(0,0,1)} the matrix is [[2/r,√2 α],[√2 α,2β]]. From the nonnegative Neumann resolvent series and maximum path degree 2, α≤(r−2)^{-1} and β≥1/r. Thus α²≤1/(r−2)^2<2/r²≤2β/r; the symmetric block is positive definite. Sylvester inertia under Schur elimination gives exactly two eigenvalues of A_G greater than r, exactly one equal to r, and all others below r. Therefore λ_3(G)=r exactly, not merely asymptotically.

The argument gives arbitrarily large q for a fixed k=3 and refutes the original jointly stated conjecture, and also its explicitly stated k=3 specialization Conjecture 3. [MathDB](https://mathdb.com/p/359959/extremal-k-th-eigenvalue-conjecture-for-connected-outerplana) lists the exact target without posted solutions, and checked source/author index searches found the leading asymptotic and k=2 but no full published resolution.

## Strict disproof of the claimed value

Choose odd q≥4097 and use the same vertices and edges as the graph above except partition the q−1 private rim vertices at c into two paths of length s=(q−1)/2 vertices, deleting their middle connecting edge. Add an edge between one endpoint of the first half and x_ca, and one between an endpoint of the second half and x_bc. These are the only changes. In the new graph G′, each c half is a fan glued onto its respective outer edge c–x_ca or c–x_bc of the original six-cycle. The other two fans are glued along the distinct edges a–x_ca and b–x_bc. Sequential outer-plane edge gluing proves outerplanarity; the other unused cycle edges remain exterior after each gluing. The union is 2-connected and still has 3q+1 vertices. It is invariant under interchanging a,b and x_ca,x_bc and reflecting the corresponding paired rims.

The hub-incidence matrix B is unchanged: the modifications affect only low vertices. Let A and A′ be the old and new induced low adjacency matrices before/after the three changes. In A′ the nontrivial components are two paths P_(q−1+s), each the rim at a/b extended by the corresponding c half, and x_ab isolated. In particular A and A′ both have max degree at most 2. Their resolvents at r are R0=(rI−A)^−1 and R′=(rI−A′)^−1. Write M=B R0 Bᵀ−rI and M′=B R′ Bᵀ−rI.

For x=(1,−1,0), Bᵀx is +1 on the original a rim and −1 on the original b rim and zero elsewhere. Those two supports are in disjoint path components of both low blocks. In each extended path, the scalar quadratic form of the nonnegative resolvent on the indicator of the original rim increases strictly: the old walks remain, and a new length-two walk from the old endpoint to the new neighbor and back increases its diagonal resolvent term by at least r^−3. Deleting the middle c-only edge had no effect on the old quadratic form on these supports. Thus xᵀ M′ x > xᵀ M x=0. By swap symmetry this proves strict positivity on the one-dimensional antisymmetric subspace.

On the two-dimensional symmetric subspace the base matrix has diagonal entries at least 2/r (β≥1/r) and off-diagonal of absolute value at most √2/(r−2). Its least eigenvalue is at least [2−√2 r/(r−2)]/r. Resolvent identity gives R′−R0=R′(A′−A)R0. Both R0 Bᵀ and R′ Bᵀ are entrywise bounded between 0 and 1/(r−2) by the nonnegative walk expansion (each hub incidence vector has entries at most 1). A′−A has six oriented nonzero terms, two for each of three altered undirected edges, so each entry of M′−M has absolute value at most 6/(r−2)^2. Its 3×3 operator norm is therefore at most 18/(r−2)^2. For r≥64, use r/(r−2)≤32/31 and √2<3/2 to bound the base margin below by (14/31)/r and the perturbation above by (288/961)/r; the latter is smaller because 14/31=434/961. The symmetric block of M′ is strictly positive definite. Combined with antisymmetry, M′ is positive definite. The bottom block A′−rI is negative definite, so Schur inertia gives exactly three eigenvalues greater than r. In particular λ_3(G′)>λ_1(F) for every odd q≥4097 (r≥√(q−1)≥64), proving the exact threshold claim fails for infinitely many n=3q+1.

For direct small replay or improved thresholds, put l=q−1, s=l/2 and let R_j=(rI−A(P_j))^−1. Let α_j=eᵀR_j1, β_j=eᵀR_j e, γ_j=1ᵀR_j1. Define D=1−β_lβ_s. At the claimed threshold γ_l=r, the exact 3×3 Schur matrix for G′ has first two diagonals X+1/r, their off diagonal 1/r, both c-cross entries Y, and third diagonal Z, with
    X=β_s α_l²/D,
    Y=α_l(1+α_s)/D,
    Z=2γ_s−r+2β_l(1+α_s)²/D.
This follows by a two-endpoint inverse update joining the two paths, or by solving the two endpoint linear equations. Also r−2γ_s=2 α_s²/(1−β_s) by forming P_l from two P_s paths. The rigorous argument above does not require these optional formulas or any numerical evidence.

### Every large q, quantitative gap, and a 70-vertex exact example

For even q, split the q−1 private c vertices into two equal paths with s=(q−2)/2 vertices each and one isolated low vertex (still joined to c). Compared with the old straight c rim, cut the two edges bordering the middle isolated vertex and add the two same endpoint links as above. The low blocks again have maximum degree 2 and the graph is outerplanar (the extra single leaf attaches only at c). The anti proof is identical and proves its eigenvalue ≥r^−3, because the two new length-two walks give increase ≥2r^−3 on the norm-√2 vector. The symmetric perturbation bound is now 24/(r−2)^2 ≤(384/961)/r, still less than the old (434/961)/r margin. Thus this construction works for every integer q≥4097. The new symmetry margin is at least (50/961)/r, larger than r^−3 when r≥64; therefore M′(r) has least eigenvalue at least r^−3 for either parity.

For λ≥r, M′(λ)=B(λI−A′)^−1Bᵀ−λI has derivative with operator norm ≤1+‖B‖²/(r−2)^2. The maximum row sum of B Bᵀ is q+3 (hub degrees q,q,q+1 and pairwise intersections each one), so ‖B‖²≤q+3≤r²+4. For r≥64 the derivative norm is <3. In particular M′(r+1/(4r³)) remains positive definite, so λ_3(G′)>r+1/(4r³). This quantitative separation does not rely on numerical rounding.

For an explicit small witness take q=23, n=70, s=11. Compare at the rational threshold t=23/4. The calculations below are exact. In the old fan, t−1ᵀR_22(t)1=55058228485/2279482472097676>0, so its spectral radius is below t by the fan Schur complement. For the new graph the anti eigenvalue, symmetric c diagonal, and symmetric determinant are respectively greater than 885577/10^8, 43437821/10^8, and 308297/10^8. Consequently λ_3(G′)>23/4>λ_1(F_23). The 70-vertex construction can be specified with 6 cycle vertices, 21 private vertices each at a and b, and two 11-vertex c rim tails following x_ca and x_bc. For reproducibility:

```python
from fractions import Fraction as F
t = F(23,4)
l, s = 22, 11

def solve_path(n, rhs):
    d, p = [t], [F(rhs(0))]
    for j in range(1,n):
        d.append(t - 1/d[-1])
        p.append(rhs(j) + p[-1]/d[-2])
    z = [F(0)]*n
    z[-1] = p[-1]/d[-1]
    for j in range(n-2,-1,-1):
        z[j] = (p[j] + z[j+1]) / d[j]
    return z

old = t - sum(solve_path(l, lambda j: 1))
assert old == F(55058228485,2279482472097676)
U = solve_path(l+s, lambda j: int(j < l))
V = solve_path(l+s, lambda j: int(j >= l-1))
X = sum(U[:l]) - t
Y = sum(V[:l])
Z = 2*sum(V[l-1:]) - t
D = (X + 2/t)*Z - 2*Y*Y
assert X > F(885577,10**8)
assert Z > F(43437821,10**8)
assert D > F(308297,10**8)
```
