from itertools import product
L = set([0,4,16,20,21,32,36,38,48,52,53,54,55,56,60,61,62,63])
P = set([16,21,32,38,48,53,54,55,56])
level = {x:i for i,S in enumerate([
    (4,), (60,), (61,62), (20,36,63), (0,52), (21,38,56),
    (16,32), (53,54), (55,), (48,)
]) for x in S}
assert set(level) == L and P <= L
E = set(product(L-P,P))
for x,y in product(L,L):
    m,j=x&y,x|y
    assert m in L and j in L
    if x in P and y in P:
        assert m in P or j in P
    if y in P:
        for u,v in [(m,j),(j,m)]:
            if (x in P)==(u in P) and v not in P:
                E.add((x,u))
assert len(E)==120 and sum(x in P for x,y in E)==18
assert all(level[x]<level[y] for x,y in E)
score={x:0 for x in L}
for a,b in [(21,38),(4,56),(55,60)]:
    score[a]+=1; score[b]+=1
    score[a&b]-=1; score[a|b]-=1
assert set(x for x in L if score[x]>0)=={21,38,56}<=P
assert set(x for x in L if score[x]<0)=={0,52,63}<=L-P
assert all(abs(v)<=1 for v in score.values())
