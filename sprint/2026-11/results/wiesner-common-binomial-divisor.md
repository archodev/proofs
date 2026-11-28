# Fabius Wiesner MO437111: common divisors of binomial coefficients

**Complete proof** of the main unconditional conjecture, strengthened to a precise large-prime characterization plus the leading growth and an exact factorization formula. Source: Fabius Wiesner, December 23, 2022, https://mathoverflow.net/questions/437111/greatest-common-divisors-of-some-binomial-coefficients . Let \(N=n(n-1)/2+3\), \(L=\lfloor(n-1)/2\rfloor+1=\lceil n/2\rceil\), \(U=L+n-1\). Wiesner asked if \(b_n=\gcd_{0\le k<n}{N+k\choose L+k}>1\) for every integer n≥2, and asked what can be said about the values of \(b_n\). We show \(b_n>1\) always, \(\log b_n=\tfrac12n\log n+O(n)\), and give its prime-by-prime exact factorization without forming the original binomials. For every n other than 2,4, a prime >U is present.

**Priority (2026-11-28).** Direct MO source and independent official live Stack Exchange API report zero answers and comments. The source expressly links companion https://math.stackexchange.com/questions/4603130/greatest-common-divisor-of-some-binomial-coefficients (December 21, 2022). Its sole answer, David Clyde, requires an actual prime in \([N-L+1,N]\) with p>U, a short-interval hypothesis related to Legendre, and reports numerical checks through n=10,000. It does not use large prime *divisors* of intervening composite integers. Dietrich Burde's comment reports b_10=2162 and informally suggests the b_n may be squarefree; we give a small counterexample below, not a second tally. Searches for exact source title, author with the distinctive formula, MO/MSE numeric IDs plus relevant text, and Left To Solve returned no exact earlier unconditional solution.

## 1. Fix the binomial row

Write \(a_k={N+k\choose N-L}\). Pascal's recurrence gives
\[
\Delta^j a_0={N\choose N-L-j}={N\choose L+j},\qquad 0\le j<n.
\]
Forward differences are integer linear combinations of the a_k; conversely \(a_k=\sum_{j=0}^k {k\choose j}\Delta^j a_0\). Therefore
\[
b_n=\gcd_{L\le j\le U}{N\choose j}.
\]
In fact a large prime divisor below can also be seen directly in every original numerator \(\prod_{i=N-L+1}^{N+k}i\), with denominator \((L+k)!\) prime to it.

## 2. Large prime divisors and unconditional positivity

Let \(P\) be the part of \(A=\prod_{i=N-L+1}^N i\) supported on primes p>U. For each j in the fixed row interval, \(\prod_{i=N-j+1}^N i\) contains A as a divisor, and \(j!\) has no prime factor >U. Thus \(P\mid b_n\). At j=L, the part of \({N\choose L}=A/L!\) supported on p>U is exactly P, so P is the exact large-prime part of \(b_n\): equivalently p>U divides \(b_n\) iff \(N\bmod p<L\), with the same multiplicity as its occurrence in A. In fact \(p^2>N\) for p>U: n≥3 has \(U\ge n\) and \(N<n^2\), while n=2 has N=4, U=2. Also U≥L, so no such prime occurs twice within the L consecutive terms. Hence P is squarefree.

For each prime p≤U, choose a term of A with maximal p-adic valuation. After its removal from the p-adic counting, the count of remaining terms divisible by \(p^e\) is at most \(\lfloor(L-1)/p^e\rfloor\): if such multiples exist, the selected term is one of them, and at most \(1+\lfloor(L-1)/p^e\rfloor\) points of a consecutive interval of length L are multiples. Consequently the p-power contributed by the remaining terms divides \((L-1)!\). The selected term contributes a p-power at most N. Multiplying over primes gives
\[
A/P\le (L-1)! N^{\pi(U)}.
\]
Since n is either 2L−1 or 2L, for L≥3 one has \(L^2\le N-L+1\le N\le 2L^2\) and \(U<3L\). The Rosser–Schoenfeld bound \(\pi(x)<1.25506\,x/\log x < (4/3)x/\log x\) for x>1 is Corollary 1, equation (3.6), of https://doi.org/10.1215/ijm/1255631807 (1962), printed p. 69. Therefore
\[
\log(A/P)
\le\log((L-1)!)+\pi(3L)\log(2L^2)
< L\log L + 4L\frac{2\log L+\log2}{\log(3L)}
< L\log L+8L.
\]
Since \(\log A\ge 2L\log L\), this yields
\[
\log P>L\log L-8L.
\]
If L≥4096 then \(L\log L\ge 12L\log 2>8L\), using \(\log2 > 2/3\) (e.g. the first term \(2/3\) and positive tail of the arctanh series). Thus \(P>1\) for all n≥8191. The direct and short integer replay in section 4 checks every remaining n=2,…,8190 in less than one second for the required large prime divisor. Only n=2 and 4 lack one; their original gcds are respectively \(\gcd(4,10)=2\) and \(\gcd(36,120,330,792)=6\). This finishes all n≥2 without any prime-gap hypothesis.

## 3. Growth, exact values and squarefree observation

The above bound is an asymptotic lower bound, not just positivity. The standard factorial estimate \(L!\ge (L/e)^L\) gives \(b_n\le {N\choose L}\le (2eL)^L\) for L≥3. Hence
\[
\log b_n=L\log L+O(L)=\tfrac12n\log n+O(n).
\]
The portion supported on primes p≤U contributes only O(n) to this logarithm (subtract the lower bound on log P); in particular the proof also shows that no fewer than \(L/2-O(L/\log L)\) distinct primes >U divide \(b_n\), since each is ≤N and each occurs once.

For exact values, for each prime p≤N define
\[
\mathcal C_p=\{L\}\cup
\left\{p^j(\lfloor L/p^j\rfloor+1):\ j\ge0,\ p^j(\lfloor L/p^j\rfloor+1)\le U\right\},
\qquad
B_p(K)=\sum_{\substack{p^e\le N\\ e\ge 1}}
\mathbf1\{K\bmod p^e>N\bmod p^e\}.
\]
Then
\[
b_n=\prod_{p\le N}p^{\min_{K\in\mathcal C_p} B_p(K)}.
\]
Indeed Legendre's factorial formula, or the carry version of Kummer, gives \(v_p{N\choose K}=B_p(K)\). Any \(K>L\) has a highest base-p digit position j at which it differs from L. The digit there is larger than that of L. Set \(K'=p^j(\lfloor L/p^j\rfloor+1)\), so the base-p digits above j are unchanged, position j is the original L digit plus one (no overflow is possible because K had a larger digit), and all lower digits are zero. Thus \(L<K'\le K\le U\). For e≤j the residue of K' is zero; for e≥j+1 the higher digits retained by reduction modulo \(p^e\) agree for K and K', so again \(K'\bmod p^e\le K\bmod p^e\). This lowers every term of the sum weakly. The minimization therefore uses at most \(2+\lfloor\log_p U\rfloor\) candidates rather than all n binomials, and gives every exponent exactly.

Burde's informal squarefree observation is false: \(b_{12}=6164=2^2\cdot23\cdot67\) (direct gcd or the formula). To see non-squarefreeness without any computation, N=69, L=6, U=17; the residues of 69 modulo 32 and 64 both equal 5, so both summands of \(B_2(K)\) are 1 for every allowed K. At K=16 all smaller-power summands vanish, so \(v_2(b_{12})=2\). The exact early values, starting at n=2, are \(2,5,6,143,102,253,899,703,2162,87609,6164\). These verify n=12 is the first non-squarefree value (all n≤11 independently factored in the replay).

## 4. Portable exact replay

The Python replay uses only its standard library. The 8,189 small n values were checked by deterministic trial division, not primality guesses or floating logarithms. It compares the candidate formula to direct original gcds for n=2,…,200. The maximum integer whose primality factors are needed for the completeness step is \(N\) at n=8190. The inner primality check when building the divisor list uses all preceding primes up to its current square root.

```python
from math import gcd,comb,isqrt
from functools import reduce

def data(n): return n*(n-1)//2+3,(n+1)//2,(n+1)//2+n-1
M=(8190*8189//2+3)
root=isqrt(M)
primes=[]
for i in range(2,root+1):
    if all(i%p for p in primes if p*p<=i):
        primes.append(i)

def largest_prime(r):
    d=1
    for p in primes:
        if p*p>r:break
        while r%p==0:
            d=p; r//=p
    return max(d,r)

def witnesses(n):
    N,L,U=data(n)
    for r in range(L):
        p=largest_prime(N-r)
        if p>U:return p,r
    return None

exceptions=[]
for n in range(2,8191):
    w=witnesses(n)
    if w is None:
        B=reduce(gcd,(comb(n*(n-1)//2+3+k,(n+1)//2+k) for k in range(n)))
        exceptions.append((n,B))
        assert B>1
print(8189,'values checked; small large-prime-test exceptions:',exceptions)

def val(N,k,p):
    s,pp=0,p
    while pp<=N:
        s+=k%pp>N%pp
        pp*=p
    return s

def exponent(n,p):
    N,L,U=data(n)
    best=val(N,L,p)
    pp=1
    while pp<=U and best:
        k=(L//pp+1)*pp
        if k<=U:best=min(best,val(N,k,p))
        pp*=p
    return best

first={}
for n in range(2,201):
    N,L,U=data(n)
    B=reduce(gcd,(comb(N+k,L+k) for k in range(n)))
    C=1
    for p in range(2,N+1):
        if any(p%r==0 for r in primes if r*r<=p):continue
        e=exponent(n,p)
        C*=p**e
        if e>1 and p not in first:first[p]=(n,e)
        if n < 12: assert e <= 1
    assert B==C,(n,B,C)
    if n==12: assert B==6164
print('prime square earliest:',first)
```
