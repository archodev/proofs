from math import gcd, isqrt

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def positive_power(n,p):
    if n < p: return False
    while n % p == 0: n //= p
    return n == 1

primes = [p for p in range(2,400) if prime(p)]
for i,p in enumerate(primes):
    for q in primes[i+1:]:
        for a in range(1,36):
            u = p**a
            for d in range(1,36):
                s = q**d
                for eps in (1,-1):
                    A, B = u*s+1+eps*u, u*s+1+eps*s
                    if B%p or A%q: continue
                    g = gcd(A,B)
                    v,t = B//g,A//g
                    if positive_power(v,p) and positive_power(t,q):
                        print(u,v,s,t,eps,u*v*s*t)
