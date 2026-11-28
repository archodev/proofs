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
