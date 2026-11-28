from itertools import permutations
from math import prod

def witness(lengths, h):
    n = len(lengths)
    rotations = [(10000-x*x,200*x,10000+x*x) for x in h]
    scale = prod(r[2] for r in rotations)
    result = []
    for L in permutations(range(n)):
        if L[0] > L[-1]:      # exactly one simultaneous-reversal representative
            continue
        for A in permutations(range(n-1)):
            x = y = 0
            u, v, den = 1, 0, 1
            for t, k in enumerate(L):
                fac = lengths[k] * (scale//den)
                x, y = x+fac*u, y+fac*v
                if t < n-1:
                    a,b,c = rotations[A[t]]
                    u,v,den = u*a-v*b, u*b+v*a, den*c
            result.append((x*x+y*y, L, A))
    result.sort(reverse=True)
    val, L, A = result[0]
    return (''.join(map(str,L)), ''.join(map(str,A)), val-result[1][0], len(result))
