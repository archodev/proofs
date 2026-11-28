from itertools import combinations, product
from collections import defaultdict

GRID = (
 "OOOOOOORHH",
 "OOOOOOOVRH",
 "OOOORHHXXH",
 "OOOOVRHXXH",
 "OORHXXHXXH",
 "OOVRXJRXJR",
 "OOVVVRXXHX",
 "RHXXXXXXHX",
 "VRXXXJVVRX",
 "VVVVVRXXXX",
)
EDGES = {
    'O': frozenset(),
    'H': frozenset('WE'),
    'V': frozenset('SN'),
    'R': frozenset('SE'),
    'J': frozenset('WN'),
    'X': frozenset('NSWE'),
}
def valid(G):
    n=len(G)
    assert all(len(r)==n for r in G)
    E=lambda i,j,e:e in EDGES[G[i][j]]
    for i,j in product(range(n),repeat=2):
        assert E(i,j,'N') == (i>0 and E(i-1,j,'S'))
        assert E(i,j,'W') == (j>0 and E(i,j-1,'E'))
        if i==n-1: assert E(i,j,'S')
        if j==n-1: assert E(i,j,'E')
def trace(G):
    n=len(G); visits=defaultdict(list); sink=[]
    for p in range(n):
        i,j,k=n-1,p,'S'
        while 0<=i<n and 0<=j<n:
            tile=G[i][j]
            assert k in EDGES[tile]
            if tile=='X':
                visits[i+1,j+1].append(p+1)
                out='N' if k=='S' else 'E'
            else:
                out=next(iter(EDGES[tile]-{k}))
                assert out in 'NE'
            if out=='N': i,k=i-1,'S'
            else: j,k=j+1,'W'
        assert j==n and 0<=i<n
        sink.append(i+1)
    assert sorted(sink)==list(range(1,n+1))
    crossings=defaultdict(list)
    for pos,labels in sorted(visits.items()):
        assert len(labels)==2 and len(set(labels))==2
        crossings[tuple(sorted(labels))].append(pos)
    assert len(visits)==sum(r.count('X') for r in G)
    return sink,crossings

# No reliance on the flip list or the discovery program. Derive all equal-boundary replacements.
def local_signature(a,b,c,d):
    A,B,C,D=map(EDGES.__getitem__,(a,b,c,d))
    if ('E' in A)!=('W' in B) or ('S' in A)!=('N' in C):return None
    if ('S' in B)!=('N' in D) or ('E' in C)!=('W' in D):return None
    return tuple(e in seg for seg,e in [(A,'N'),(B,'N'),(B,'E'),(D,'E'),
                                         (D,'S'),(C,'S'),(C,'W'),(A,'W')])
groups=defaultdict(list)
for t in product(EDGES,repeat=4):
    k=local_signature(*t)
    if k is not None: groups[k].append(t)
assert sorted(map(len,groups.values())).count(2)==16
assert max(map(len,groups.values()))==2

valid(GRID)
w,crossings=trace(GRID)
assert all(len(x)==1 for x in crossings.values())
print('Original boundary permutation (exit row per source col):',w)
print('Original crossings',len(crossings),'inversions',
      sum(a>b for a,b in combinations(w,2)))
rows=[]
for i,j in product(range(len(GRID)-1),repeat=2):
    cur=(GRID[i][j],GRID[i][j+1],GRID[i+1][j],GRID[i+1][j+1])
    for alt in groups[local_signature(*cur)]:
        if alt==cur:continue
        G=list(map(list,GRID))
        for (x,y),tile in zip([(i,j),(i,j+1),(i+1,j),(i+1,j+1)],alt):
            G[x][y]=tile
        valid(G)
        neww,newcross=trace(G)
        bad=[(pair,places) for pair,places in newcross.items() if len(places)>1]
        assert bad, (i,j,cur,alt)
        rows.append((i+1,j+1))
        print((i+1,j+1),''.join(cur),'->',''.join(alt),neww,'bad',bad)
assert len(rows)==15
