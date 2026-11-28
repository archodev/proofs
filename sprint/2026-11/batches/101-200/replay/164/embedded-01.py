from itertools import combinations
n = 6
lam = (11,9,7,5,3,1)
mu = (7,7,7,5,5,5)
delta = tuple(range(n-1,-1,-1))
base = tuple(a+b for a,b in zip(lam,delta))
goal = tuple(a+b for a,b in zip(mu,delta))
roots = list(combinations(range(n),2))
even = odd = 0
for es in combinations(roots,11):
    alpha = list(base)
    for i,j in es:
        alpha[i] -= 1
        alpha[j] += 1
    if tuple(sorted(alpha,reverse=True)) != goal:
        continue
    p = sum(alpha[i] < alpha[j] for i,j in roots) % 2
    even += p == 0
    odd += p == 1
assert (even,odd) == (26,27)
