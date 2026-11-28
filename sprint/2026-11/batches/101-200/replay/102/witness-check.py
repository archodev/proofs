S = [v for v in range(64) if (0x02283022a042a00a >> v) & 1]
H = set()
for i in range(6):
    for u in range(64):
        if (u >> i) & 1:
            continue
        h = [0] * 6
        for s in S:
            h[((u ^ s) & ~(1 << i)).bit_count()] += 1
        H.add(tuple(h))
assert len(S) == 15 and len(H) == 192
