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
