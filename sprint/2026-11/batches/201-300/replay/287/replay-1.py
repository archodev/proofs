from collections import deque
from itertools import permutations

N = 3**10
place = [3**j for j in range(10)]
steps = [[3*i + p[i] for i in range(3) if p[i] < 3] + [9]
         for p in permutations(range(4))]

dist = [-1] * N
dist[0] = 0
q = deque([0])
while q:
    a = q.popleft()
    for support in steps:
        for delta in (1, 2):
            b = a
            for j in support:
                old = a // place[j] % 3
                b += ((old + delta) % 3 - old) * place[j]
            if dist[b] < 0:
                dist[b] = dist[a] + 1
                q.append(b)
assert min(dist) == 0
assert max(dist) == 6
assert [dist.count(d) for d in range(7)] == [1,48,996,10400,37540,10016,48]
for s, want in enumerate(([1,0,480,2864,13506,2784,48],
                          [0,24,258,3768,12017,3616,0],
                          [0,24,258,3768,12017,3616,0])):
    block = dist[s * place[9] : (s+1) * place[9]]
    assert [block.count(d) for d in range(7)] == want
