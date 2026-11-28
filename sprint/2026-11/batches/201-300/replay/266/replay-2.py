def match(L, R):
    pre = {}
    for j, row in enumerate(R):
        for z in row: pre.setdefault(z, []).append(j)
    adj = [sorted({j for z in row for j in pre.get(z, ())}) for row in L]
    mates = {}
    def aug(i, seen):
        for j in adj[i]:
            if j in seen: continue
            seen.add(j)
            if j not in mates or aug(mates[j], seen):
                mates[j] = i
                return True
        return False
    return sum(aug(i, set()) for i in range(len(L)))
M = [15,23,27,45,46,53,54,57]
F = sorted(M+[x for x in range(64) if x.bit_count() >= 5])
U = [[z for z in F if z&x==x and not
      any(w != z and w&x == x and w&z==w for w in F)]
     for x in range(64)]
v = [match([(a|x,) for x in range(64)], U) for a in range(64)]
assert [max(v[a] for a in range(64) if a.bit_count()==i)
        for i in range(7)] == [15,23,31,31,29,9,1]
assert [sum(x&z==z for x in M) for z in (3,12,48)] == [3,3,3]

Q = [0,1,2,3,5,8]
M = [27,29,30,45,46,51,53,54]
F = sorted(M+[x for x in range(64) if x.bit_count() >= 5])
U = [[z for z in F if z&x==x and not
      any(w != z and w&x==x and w&z==w for w in F)]
     for x in range(64)]
v = [match([(a|x,) for x in range(64)], U) for a in range(64)]
assert [max(v[a] for a in range(64) if a.bit_count()==i)
        for i in range(7)] == [15,23,31,31,29,9,1]
def lifted(order, t):
    masks = [sum(1<<j for k,j in enumerate(order) if x>>k&1)
             for x in range(64)]
    ans = []
    for x in range(1<<t):
        local = sum(1<<k for k,j in enumerate(order) if x>>j&1)
        ans.append(tuple(masks[z] | (x & ~masks[63]) for z in U[local]))
    return ans
pairdata = []
for delta in range(1,7):
    R = [(x+delta)%13 for x in Q]
    Y = sorted(set(Q+R))
    a,b = ([Y.index(x) for x in Z] for Z in (Q,R))
    pairdata.append((len(Y),match(lifted(a,len(Y)),lifted(b,len(Y)))))
assert pairdata == [(9,212),(9,240),(9,225),(11,597),(9,250),(10,426)]
