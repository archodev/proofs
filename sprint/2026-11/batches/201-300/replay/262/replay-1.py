from itertools import product, combinations
from collections import Counter
seed = """11 12 -13 23 | 21 23 31 32 33 | 11 -12 21
11 12 -13 -21 -22 23 31 | 11 13 -21 | 21 -23 31
11 | 13 33 | 13
32 | 22 | 32
11 | 11 12 31 32 | 12
11 -13 33 | 23 33 | 11 -13 21 -23
11 12 -13 -32 33 | 23 | -33
33 | 31 | 11 -13 21 -23 31 -33
11 12 -13 -21 -22 23 31 32 | 21 | 31
11 -13 23 | 11 -21 -23 -33 | 11 -12 21 -23
33 | 32 | 11 -13 21 -23 32 -33
11 12 -13 | 31 32 33 | -13 -23 -33
23 | 32 | -11 12 -21 22
11 12 -13 -21 -22 23 | 11 13 | -21 -31
21 | 12 | 22
31 | 12 | 32
31 | 13 | -21 23 -31 33
13 -23 | 11 31 | 11 -12
11 12 -13 33 | 23 31 32 33 | -11 13 -21 23 33
11 -13 -21 23 31 | 11 -21 | -21 23
12 | 21 22 23 31 32 33 | 12
22 | 22 | 22
11 12 -13 -22 23 | 11 13 -21 -23 | 23"""
def form(s):
    return {abs(t): (1 if t>0 else -1) for t in map(int,s.split())}
S = [tuple(map(form,l.split("|"))) for l in seed.splitlines()]
T = {(10*i+j,10*j+k,10*i+k):1 for i,j,k in product(range(1,4),repeat=3)}
def expand(scheme):
    a=Counter()
    for u,v,w in scheme:
        a.update({(i,j,k):s*t*z for (i,s),(j,t),(k,z) in product(u.items(),v.items(),w.items())})
    return {e:c for e,c in a.items() if c}
assert expand(S)==T
assert S[3]==({32:1},{22:1},{32:1})
assert S[21]==({22:1},{22:1},{22:1})
S=[t for i,t in enumerate(S) if i not in (3,21)]+[
 ({32:1,22:1},{22:1},{32:1,22:1}),
 ({32:1,22:-1},{22:1},{32:1,22:-1}),
 ({32:1},{22:1},{32:-1}),
 ({22:1},{22:1},{22:-1})]
assert len(S)==25 and expand(S)==T
def parallel(u,v):
    return u==v or u=={i:-x for i,x in v.items()}
assert all(sum(parallel(a,b) for a,b in zip(u,v))<2
           for u,v in combinations(S,2))
assert expand(S[:-2]+S[-1:])==T|{(32,22,32):2}
assert expand(S[:-1])==T|{(22,22,22):2}
