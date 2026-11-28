from functools import lru_cache

# C6 at 0..5, P7 at 6..12, spider at 13..20, short leaf 20.
C=[(v,(v+1)%6) for v in range(6)]
P=[(v,v+1) for v in range(6,12)]
T=[(13,14),(14,15),(15,16),(13,17),(17,18),(18,19),(13,20)]
E=C+P+T
n=21
N=[{v} for v in range(n)]
for u,v in E:
    N[u].add(v)
    N[v].add(u)
H=tuple(sum(1 << j for j,(u,v) in enumerate(E) if u in Ns or v in Ns)
        for Ns in N)
X=(1<<len(E))-1

@lru_cache(None)
def game(edges, staller_turn):
    if not edges: return 0
    next_edges={edges & ~h for h in H if edges & h}
    values=(game(Y, not staller_turn) for Y in next_edges)
    return 1+(max(values) if staller_turn else min(values))

print('n, D, S:',n,game(X,False),game(X,True))
print('S first moves: ',[1+game(X&~h,False) for h in H])
Z = X & ~H[20]
print('D replies to S20 (vertex, subsequent S value):',
      [(v,game(Z&~h,True)) for v,h in enumerate(H) if Z&h])
print('memo:',game.cache_info())
assert (game(X,False),game(X,True))==(9,10)
assert game(Z,False)==9
