from collections import defaultdict, deque
from itertools import combinations
T=[tuple(map(int, row.split())) for row in """0 1 7
44 48 45
11 18 22
33 15 38
26 31 43
1 7 32
20 25 46
14 20 36
9 8 35
48 41 32
27 9 6
16 8 38
5 10 4
25 35 46
0 1 10
38 9 42
19 13 3
2 43 45
12 14 19
42 48 34
22 23 29
35 46 21
23 11 22
32 43 45
6 36 27
38 16 33
47 14 37
11 15 23
3 19 6
14 20 47
31 16 33
42 27 2
39 46 21
29 15 23
42 4 34
41 5 28
31 24 26
12 14 13
4 5 28
41 48 34
44 45 2
25 3 8
14 19 36
44 48 2
36 19 6
15 10 11
17 18 24
21 9 6
47 40 20
7 5 0
21 39 47
20 25 16
43 26 1
15 29 33
29 22 33
35 37 30
40 39 47
16 25 8
10 5 0
27 9 42
43 27 2
46 40 20
43 31 27
21 35 9
3 37 25
33 24 31
39 40 46
42 48 2
5 41 32
6 3 30
20 16 36
24 18 22
12 13 19
21 47 30
38 4 42
28 4 34
4 15 38
35 37 25
37 47 30
24 22 33
31 16 36
30 21 6
30 8 35
37 13 3
10 15 4
26 11 17
36 31 27
8 3 30
43 32 1
18 11 17
32 48 45
13 14 37
34 28 41
26 1 10
26 10 11
38 8 9
5 7 32
17 24 26""".splitlines()]
B=[(0,1,7),(22,23,29),(44,45,2),(17,18,24),(39,40,46),(12,13,19),(34,28,41)]
F={frozenset(t) for t in T}
assert len(F)==len(T)==98 and all(len(q)==3 for q in F)
V=set().union(*F)
assert V==set(range(49))
E=defaultdict(list)
L={v:defaultdict(set) for v in V}
for i,(a,b,c) in enumerate(T):
 for u,v in [(a,b),(b,c),(c,a)]:
  E[tuple(sorted((u,v)))].append((i,u<v))
 for u,v,z in [(a,b,c),(b,c,a),(c,a,b)]:
  L[u][v].add(z)
  L[u][z].add(v)
assert len(E)==147 and all(len(stack)==2 for stack in E.values())
def reach(G,v):
 seen={v}; q=[v]
 for u in q:
  for w in G[u]:
   if w not in seen: seen.add(w); q.append(w)
 return seen
for v,link in L.items():
 assert all(len(M)==2 for M in link.values())
 assert reach(link,next(iter(link)))==set(link)
adj=defaultdict(list)
for (i,s),(j,t) in E.values():
 z=(s==t)  # require orientation-flip bits of same listed edge directions to differ
 adj[i].append((j,z)); adj[j].append((i,z))
ori={0:0}; q=[0]
for i in q:
 for j,z in adj[i]:
  if j in ori: assert ori[j]==(ori[i]^z)
  else: ori[j]=ori[i]^z; q.append(j)
assert len(ori)==98  # connected and orientable
assert len(V)-len(E)+len(T)==0
sumw={v:0 for v in V}; seen=set()
for b in B:
 assert frozenset(b) in F and seen.isdisjoint(b)
 seen.update(b)
 W=[7-len(L[v]) for v in b]
 assert min(W)>=1 and sum(W)==7
 for v,w in zip(b,W): sumw[v]+=w
assert all(len(L[v])+sumw[v]==7 for v in V)
print(len(V),len(E),len(T),len(B),[[7-len(L[v]) for v in b] for b in B])
