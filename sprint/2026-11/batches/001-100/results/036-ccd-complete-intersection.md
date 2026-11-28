# Four-electron CCD complete intersections through twelve orbitals

**Primary source:** [original statement](https://arxiv.org/html/2602.16580v2#S2.SS3).

**Scope:** Conj. 2.8: exact complete-intersection cutoff n≤12. The new n≤12 proof uses exact 94-orbit and rank-strata certification; n≥13 already known and credited.

**Replay:** [036-verify-orbits.py](../replay/036-verify-orbits.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

Source: [Faulstich–Galgano–Neuhaus–Portakal, arXiv:2602.16580v2, §2.3 Conjecture 2.8](https://arxiv.org/html/2602.16580v2#S2.SS3), November 19, 2026. The conjecture is that the quadrics P_J cut out a complete intersection precisely when n ≤ 12. The v1 abstract claimed this as established, but the current v2 replaces it by numerical evidence and the explicit conjecture. No exact later resolution surfaced in exact-title, conjecture-number, and arXiv-identifier searches. This is an independent proof, not a priority guarantee.

## 1. Exterior equations and a rank-locus criterion

At n=12, W has dimension 8. By the signs in source §3, set the six coefficient arrays on the pairs 12,34,13,24,14,23 equal to X1,Y1,X2,−Y2,X3,Y3 in Λ²W. Their P_J are exactly the 70 coefficients of
```
X1∧Y1 + X2∧Y2 + X3∧Y3 = 0.
```
There are 168 active variables; any unused ambient coordinates add a free factor and do not affect codimension.

For φ in Λ⁴W* let Bφ be the symmetric bilinear form on Λ²W given by Bφ(a,b)=φ(a∧b). For 0≤r≤28 let D_r={φ: rank Bφ≤r}. I claim dim D_r≤3r.

Assuming this claim, consider the closed incidence I={(X,φ): Bφ(X_i,−)=0 for i=1,2,3}. Over φ of rank r its fiber dimension is 3(28−r). Hence dim I≤max_r(3r+3(28−r))=84. For a given triple X, let L_X:(Λ²W)^3→Λ⁴W be the linear map Y↦ΣX_i∧Y_i. On the stratum of triples X where rank L_X=t, the incidence fiber has dimension 70−t. It follows that the dimension of this stratum is at most 14+t. The zero locus of the 70 quadrics over that same stratum has fiber dimension 84−t, so has total dimension at most 98. Krull's height theorem gives dimension at least 168−70=98; thus its codimension is 70 as required.

## 2. Rank locus bound via the SL8 quotient

Use the standard θ-representation of SL8 on Λ⁴ℂ⁸ from the decomposition of E7. Explicit source for the needed results: [Antonyan, translated and supplemented by Oeding, arXiv:2205.09741](https://arxiv.org/abs/2205.09741), §§1–3 and Table 10 in the Appendix. The representation on Λ⁴W* is the same with W* used as the eight-dimensional defining space. The result supplies the following:

- The categorical invariant quotient π:Λ⁴W*→Λ⁴W*//SL8 has a seven-dimensional Cartan subspace c on which quotient fibers are a finite Weyl-group identification.
- The null fiber N=π⁻¹(π(0)) is the nilpotent cone, with the 94 nonzero SL8 orbit representatives in Table 10.
- Every orbit closure contains its semisimple part, conjugate into c, and all invariants agree on the original point and this semisimple limit. Equivalently, for the grading-compatible Jordan decomposition s+n, the homogeneous Jacobson–Morozov triple in the semisimple centralizer provides a one-parameter degeneration from s+n to s. Therefore π(D_r)=π(D_r∩c), since D_r is closed and invariant.

Write d_r=dim(D_r∩N), q_r=dim π(D_r). Then dim D_r≤d_r+q_r. Indeed, each irreducible component Z of D_r is a cone and contains 0: the connected scalar multiplicative group fixes every such component. The fiber-dimension theorem at the nonempty null fiber of Z→closure(π(Z)) gives dim(Z∩N)≥dim Z−dim closure(π(Z)), which proves the inequality. Dimensions are affine, including the null origin.

The exact finite certificate below evaluates Bφ on all 94 representatives using signed complementary pairs and independently checks every listed orbit dimension by the differential of the SL8 action. It gives these d_r, beginning with r=0:
```
r= 0.. 9:  0, 0, 0, 0, 0, 0,17,17,17,17
r=10..19: 26,26,33,33,42,42,42,42,48,48
r=20..28: 54,54,56,57,60,61,63,63,63
```
At r=14, the unique 42-dimensional nullcone orbit is table row 16, represented by φ0=e1246+e1357+e1238+e1458+e1678.

## 3. Small rank on the Cartan subspace

Use the seven ordered Cartan generators from Antonyan (3.1) and §3.1, each the sum of the two ordered wedge terms indicated in the code. In the standard Λ² basis, their matrices are simultaneously diagonalizable in seven disjoint blocks of size four. Each block is supported on three generator indices; these triples are the seven lines of a Fano plane on the generator indices. The eigenvalues in the block are the four linear forms ±a±b±c with one prescribed sign-product. The certificate below derives this block and sign data directly from the seven matrices. In particular none of the 28 eigenforms is identically zero.

For a Cartan vector with support S in its seven coordinates, a line that meets S in 0,1,2,3 points contributes respectively at least 0,4,2,3 to rank. With two nonzero coefficients it contributes 2 precisely when their squares agree, and 4 otherwise. With all three nonzero at most one eigenvalue vanishes: if two vanished, their sign triples differ in exactly two positions, and adding their equations forces the third coefficient to vanish.

The 128 support subsets are elementary to check (included in the script). A singleton always gives rank 12. Every other nonempty support has total rank ≥18, except the four-point complement of a Fano line. For that exceptional support, the six occupied lines meet it in its six distinct pairs. Its rank is 12 plus twice the number of pairs with unequal squared coefficients. If the squared coefficients are not all equal, there are at least three such pairs. Thus ranks at most 17 occur only on finitely many lines (singleton coordinates, or the four-point cases with all squares equal), and nonzero rank is always at least 12. For ranks below 28 the locus is contained in the union of the 28 eigenvalue hyperplanes. Consequently:
```
q_r ≤ 0 for r<12; ≤1 for 12≤r≤17; ≤6 for 18≤r≤27; ≤7 for r=28.
```
Combining with d_r proves dim D_r≤3r except possibly r=14, where the bound so far is 43.

## 4. Closing rank 14 by a single tangent-space check

Let K=ker Bφ0. At a form of rank exactly 14, a nonsingular 14×14 block exhibits the rank≤14 condition locally as vanishing of its Schur complement. Its differential at φ0 says that every tangent direction η satisfies Bη|_{K×K}=0. Accordingly the tangent space to D_14 at φ0 has dimension at most 70−dim span{u∧v:u,v∈K}. The certificate finds dim K=14 and exactly 28 independent wedges, giving tangent dimension ≤42. This bound also holds at each point of the orbit by equivariance.

If a component Z of D_14 had dimension at least 43, the invariant image has dimension at most one, so Z∩N has dimension at least 42. Since there are finitely many nilpotent orbits and only row 16 of dimension that large on D_14, Z must meet its orbit. (The other finitely many orbits have dimensions ≤41.) The tangent-space bound at that point forbids a component of dimension 43. This proves the remaining d-rank inequality and thus the complete intersection at n=12.

The source's downward argument applies: for smaller W, its quadrics are a subset of the n=12 homogeneous regular sequence in the larger polynomial ring. A subsequence is regular and these quadrics involve only the smaller space's variables, so forgetting free variables preserves their height. For n≥13, the source's subspace X=0 has codimension 3·binom(n−4,2), strictly smaller than binom(n−4,4), giving non-complete-intersection. This proves the full stated cutoff, and the naive homogenization formulation follows from source Proposition 2.4.

## Exact replay (Python 3 + SymPy)

No floating-point or randomized operations are used. The data are a compact transcription of the exterior monomial supports and dimensions from Antonyan/Oeding Table 10, with independent Lie-algebra dimension checks.

```python
from itertools import combinations, permutations, product
from sympy import Matrix, eye
from sympy.polys.matrices import DomainMatrix

# Table 10, Antonyan/Oeding: terms e_J with coefficient +1, followed by
# the dimension of the corresponding SL8 orbit, in the source's row order.
T = """1234 : 17
1234 1256 : 26
1234 1256 1278 : 27
1234 1256 3456 : 27
1235 1246 1347 : 32
1235 1246 1347 2348 : 33
1345 1236 1247 1258 : 35
1245 1346 2356 1237 : 35
1234 1567 : 33
1245 1367 1238 : 38
2345 1236 1457 : 38
1345 2346 1256 1237 1248 : 38
1246 1357 1238 1458 : 41
1245 1346 1357 2367 : 41
2345 1246 1357 1238 : 41
1246 1357 1238 1458 1678 : 42
1234 1256 1357 2367 4567 : 42
2345 1246 1357 1238 1458 : 42
1245 1346 1357 2367 1238 : 42
1256 1347 2348 : 42
2345 1347 1567 1268 : 50
2456 2347 1357 1348 1268 : 54
3456 1347 1257 2348 1268 : 51
1356 2456 1347 2348 1278 : 51
2456 2347 1457 1367 1358 1268 : 57
2456 2357 1457 1367 2348 1358 1268 : 59
1345 2346 1257 1268 : 42
2345 1347 1267 1258 1368 : 49
2346 1356 1347 2457 1258 : 49
3456 1247 1357 2358 1268 1368 2368 : 56
1346 2357 1267 1458 2458 1268 1278 : 56
2356 2347 1457 1367 1248 1358 : 53
1356 2456 1347 1257 2348 1268 : 50
1256 3456 1347 2348 : 43
1256 1347 2348 1278 : 43
1256 2347 1357 1348 : 46
2345 1357 1467 1348 1268 : 52
2356 2347 1357 1467 1248 : 52
2456 2347 1357 1467 1348 1268 : 55
2356 1456 2347 1357 1348 1278 : 54
3456 2347 1357 1267 1348 1258 : 54
1456 2347 1267 1358 2358 1268 : 55
2345 1356 1347 1267 1248 : 45
1246 1357 2348 2358 : 47
2345 1456 1347 1267 1258 1368 : 50
2346 1356 1347 2457 1267 1258 : 50
2345 1347 1267 1258 1368 2378 : 50
1236 1456 1347 2457 1258 3458 : 50
2356 1456 2347 1357 1267 1348 1258 : 52
1256 1357 1467 2348 : 48
2456 1357 1467 2348 1268 : 56
3456 2357 1457 1367 2348 1268 : 59
2456 1457 1367 2348 1358 1278 : 59
1356 2457 1267 1348 2348 1258 : 54
2356 1456 2347 1367 1258 1368 : 54
1356 2457 1267 3467 1348 2348 : 54
2346 1257 1367 1358 1468 1478 : 54
2356 1456 1257 1367 2348 : 51
1356 1457 1267 2348 1258 : 51
2356 1456 1357 1267 2348 1258 : 53
1356 2457 1267 1348 2348 : 53
1456 2347 1367 1258 1368 : 53
2356 1457 1367 2348 1358 1268 : 57
2456 2357 1457 1367 2348 1258 : 57
3456 1357 2467 1348 2348 1258 1268 : 60
2356 2347 1457 1458 1368 1468 1278 : 60
2456 2357 1457 1367 2348 1358 1278 : 60
3456 2357 1457 1367 2348 1358 1268 : 60
2456 2357 1467 2348 1358 1268 : 60
2456 1457 1367 2348 1258 1358 : 57
2356 1457 1367 2348 1268 1278 : 57
2346 1456 1357 1267 1248 1258 : 49
2346 1456 1257 1348 1358 : 48
1346 2357 1267 1248 1258 : 48
2456 2357 1457 1367 2348 1258 1358 : 58
2356 1457 1367 2348 1358 1268 1278 : 58
2456 1357 1267 2348 1458 1368 1468 : 58
2356 1457 1367 2467 2348 1268 1278 : 58
2456 2347 1567 1348 1358 1268 : 59
2456 2347 1367 1348 1258 1358 : 55
2346 2357 1457 1358 1268 1278 : 55
2456 2347 1457 1367 1348 1258 1358 : 56
2456 2357 1467 2348 1358 1368 1278 : 62
3456 2357 1467 2348 1358 1458 1268 : 62
2346 2357 1457 1367 1358 1268 1278 : 56
2356 2457 1367 2348 1458 1268 1278 : 61
2456 2357 1467 2348 1358 1268 1368 : 61
3456 2457 2367 1467 2348 1358 1268 : 63
2456 2357 1467 2348 1458 1368 1278 : 63
1356 2456 2347 1257 1248 : 47
2346 1356 1257 1348 1268 : 47
1256 2347 1357 1467 1348 : 47
2345 1356 1457 1267 1348 1258 : 48
2356 1456 2347 1257 1367 1238 : 48"""
rows=[]
for line in T.splitlines():
    lhs,rhs=line.split(":")
    rows.append((lhs.split(),int(rhs)))
assert len(rows)==94

I=list(combinations(range(1,9),2))
J=list(combinations(range(1,9),4))
ind={j:i for i,j in enumerate(J)}
def sign(a):
    return (-1)**sum(x>y for i,x in enumerate(a) for y in a[i+1:])
def coeffkey(a):
    return "".join(map(str,sorted(a)))
def wedgecoords(i,j):
    return None if set(i)&set(j) else (ind[tuple(sorted(i+j))],sign(i+j))
wc=[[wedgecoords(i,j) for j in I] for i in I]
keys=[coeffkey(j) for j in J]
def mat(coeff):
    return Matrix([[0 if t is None else t[1]*coeff.get(keys[t[0]],0)
                    for t in row] for row in wc])
def rank(a):
    return DomainMatrix.from_Matrix(Matrix(a)).rank()
def orbitrows(terms):
    # The action of E_{ij}, i != j, and E_{ii}-E_{88}, on a four-vector.
    ts=[tuple(map(int,s)) for s in terms]
    out=[]
    for i,j in permutations(range(1,9),2):
        a=[0]*70
        for t in ts:
            if j in t and i not in t:
                u=tuple(i if z==j else z for z in t)
                a[ind[tuple(sorted(u))]]+=sign(u)
        out.append(a)
    for i in range(1,8):
        a=[0]*70
        for t in ts:
            a[ind[t]]+=int(i in t)-int(8 in t)
        out.append(a)
    return out
orb=[]
for terms,d in rows:
    assert rank(orbitrows(terms)) == d
    orb.append((rank(mat(dict.fromkeys(terms,1))),d))
d=[max([0]+[d for t,d in orb if t<=r]) for r in range(29)]
assert d==[0,0,0,0,0,0,17,17,17,17,26,26,33,33,42,42,42,42,
           48,48,54,54,56,57,60,61,63,63,63]
assert [i for i,(r,t) in enumerate(orb,1) if r<=14 and t==42]==[16]

# Check the exceptional tangent dimension, using all kernel-basis wedges.
B=mat(dict.fromkeys(rows[15][0],1))
K=B.nullspace()
assert len(K)==14
KK=[]
for i,v in enumerate(K):
    for w in K[i:]:
        a=[0]*70
        for k,row in enumerate(wc):
            if v[k]==0: continue
            for l,t in enumerate(row):
                if t is not None and w[l]!=0:
                    a[t[0]]+=t[1]*v[k]*w[l]
        KK.append(a)
assert rank(KK)==28

# Antonyan's seven ordered Cartan basis forms. Direct simultaneous
# diagonalization in seven blocks of size four, all exact.
ps=[("1234","5678"),("1357","6824"),("1562","8437"),
    ("1683","4752"),("1845","7263"),("1476","2385"),("1728","3546")]
b=[mat({coeffkey(tuple(map(int,t))):sign(t) for t in p}) for p in ps]
assert all(u*v==v*u for u in b for v in b)
seen=set()
lines=[]
for i in range(28):
    if i in seen:continue
    idx=sorted({i}|{j for j in range(28) if any(t[i,j] for t in b)})
    assert len(idx)==4 and not (seen & set(idx))
    assert all(t[j,k]==0 for t in b for j in idx for k in range(28) if k not in idx)
    seen.update(idx)
    bs=[t.extract(idx,idx) for t in b]
    act=[j for j,x in enumerate(bs) if not x.is_zero_matrix]
    assert len(act)==3
    lines.append(frozenset(act))
    vs=[]; e=[]
    for x,y in product((-1,1),repeat=2):
        u=(eye(4)+x*bs[act[0]])*(eye(4)+y*bs[act[1]])*Matrix([1,0,0,0])
        assert u[0]==1
        z=[(M*u)[0] for M in bs]
        assert all(M*u==w*u for M,w in zip(bs,z))
        assert set(z[j] for j in act)<= {-1,1}
        vs.append(u)
        e.append(tuple(z[j] for j in act))
    assert Matrix.hstack(*vs).rank()==4 and len(set(e))==4
    assert len({x*y*z for x,y,z in e})==1
assert len(lines)==7
assert set().union(*(set(combinations(sorted(E),2)) for E in lines)) == set(combinations(range(7),2))
for k in range(1,8):
    for idx in combinations(range(7),k):
        S=set(idx)
        m=sum([0,4,2,3][len(S&L)] for L in lines)
        if k==1:
            assert m==12
        elif k==4 and frozenset(set(range(7))-S) in lines:
            E=[L&S for L in lines if L&S]
            assert set(map(frozenset,E))==set(map(frozenset,combinations(idx,2)))
        else:
            assert m>=18
q=[0 if r<12 else 1 if r<=17 else 6 if r<=27 else 7 for r in range(29)]
assert [r for r in range(29) if d[r]+q[r] > 3*r]==[14]
print("94 exact orbit checks, Cartan bounds, and rank-14 tangent check passed")
```

Replay output: `94 exact orbit checks, Cartan bounds, and rank-14 tangent check passed`.
