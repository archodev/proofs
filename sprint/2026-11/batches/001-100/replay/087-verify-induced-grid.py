from itertools import combinations
D = ((2,0),(-2,0),(0,2),(0,-2))
def perimeter(a):
    x,y=a
    return ({(0,x+i,y+j) for i in (0,1) for j in (0,2)}
          | {(1,x+i,y+j) for i in (0,2) for j in (0,1)})
def neighboring(H):
    return {(x+u,y+v) for x,y in H for u,v in D} - H
def expected(H):
    return {frozenset((a,b)) for a,b in combinations(H,2)
            if (a[0]-b[0],a[1]-b[1]) in D}
def candidate_anchors(E):
    A=set()
    for d,x,y in E:
        if d==0:
            for a in ((x,y),(x-1,y),(x,y-2),(x-1,y-2)):
                if perimeter(a)<=E:
                    A.add(a)
    return A
def verify(H,F,special=()):
    E=set().union(*(perimeter(a) for a in H|F))
    assert not (H&F)
    A=candidate_anchors(E)
    assert A==H|F
    C={e:set() for e in E}
    for a in A:
        for e in perimeter(a):
            C[e].add(a)
    assert all(C.values())
    forced={next(iter(c)) for c in C.values() if len(c)==1}
    assert forced==F
    R={frozenset(c) for c in C.values() if not c&forced}
    assert R==expected(H)|set(special)
def arms(ds,L=12):
    return {(0,0)}|{(i*u,i*v) for u,v in ds for i in range(1,L+1)}
for ds,shifts in [
    ([(2,0),(-2,0)],[]),
    ([(2,0)],[]),
    ([(2,0),(0,2)],[2]),
    ([(2,0),(-2,0),(0,2)],[2,-2])
]:
    H=arms(ds); F=neighboring(H)
    for x in shifts:
        F-={(x,4),(x,6)}
        F|={(x,3),(x,5),(x,7)}
    verify(H,F)
H={(-2*i,0) for i in range(13)}|{(1+2*i,0) for i in range(13)}
F=neighboring(H)-{(x,y) for x in (0,1) for y in (2,-2)}
verify(H,F,[frozenset(((0,0),(1,0)))])

def perimeter_vertices(a):
    x,y=a
    return {(x+i,y+j) for i in range(3) for j in range(3)
            if (i,j)!=(1,1)}

def verify_induced(ds,shifts=(),odd=False):
    H=arms(ds,L=24)
    if odd:
        H.add((1,0))
    S=H|neighboring(H)
    for x in shifts:
        S-={(x,4),(x,6)}
        S|={(x,3),(x,5),(x,7)}
        sign=x//2
        S|={(sign*t,y) for t,y in [(3,8),(3,2),(4,3),(3,7)]}
    V=set().union(*(perimeter_vertices(a) for a in S))
    if odd:
        V|={(-1,3),(5,-1)}
        V-={(1,-2),(1,-1),(2,-2),(3,3)}
    E={(d,x,y) for x,y in V for d in (0,1)
       if (x+(d==0),y+(d==1)) in V}
    A=candidate_anchors(E)
    assert H<=A
    C={e:set() for e in E}
    for a in A:
        for e in perimeter(a):
            C[e].add(a)
    assert all(C.values())
    F0={next(iter(c)) for c in C.values() if len(c)==1}
    assert not(F0&H)
    R={frozenset(c) for c in C.values() if not c&F0}
    T=expected(H)
    if odd:
        T.remove(frozenset(((0,0),(2,0))))
        T|={frozenset(((0,0),(1,0))),frozenset(((1,0),(2,0)))}
    assert R==T
    # The test for R==T also proves any unrelated unforced blocks are irrelevant.
    return len(H),len(E),len(A),len(F0),len(R)
assert verify_induced([(2,0),(-2,0)]) == (49,704,149,100,48)
assert verify_induced([(2,0)]) == (25,368,77,52,24)
assert verify_induced([(2,0),(0,2)],[2]) == (49,727,154,105,48)
assert verify_induced([(2,0),(-2,0),(0,2)],[2,-2]) == (73,1086,231,158,72)
assert verify_induced([(2,0),(-2,0)],odd=True) == (50,732,158,106,49)
