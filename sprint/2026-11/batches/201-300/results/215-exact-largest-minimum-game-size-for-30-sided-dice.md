# Exact largest minimum game size for 30-sided dice

**Source:** [Original problem](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/nonstandarddice.pdf).

**Complete, rigorously bounded integer proof.** Gallian and Rusin, [Cyclotomic polynomials and nonstandard dice](https://www.cs.umd.edu/users/gasarch/BLOGPAPERS/nonstandarddice.pdf), Discrete Mathematics 27 (1979), printed p. 256, conjecture that the maximum game-size of a 30-label solution die is 4. The game-size of one die is the *least* n such that it occurs in an n-dice sum-preserving game, not a maximum possible number of dice in a game. The original paper reports at least 44 solution dice and already reports that at least one needs four dice (p. 257); the work here proves the general upper bound and verifies exact minimum game sizes of all types. Targeted searches for the exact source, maximum game-size, and 30 faces found the original conjecture, but no earlier full resolution. Chao et al. [arXiv:2408.10331v2](https://arxiv.org/html/2408.10331v2) §5 settles the two-dice case, not this maximum over arbitrary game sizes. The 105-face conjecture and the p²q original conjecture have different scope.

## 1. Exact candidate reduction and positivity test

Let S_m=1+x+⋯+x^(m−1). For a game of n dice each with 30 faces labeled by positive integers, sum frequencies are preserved exactly when the product of the die polynomials is x^n S_30^n. Each die polynomial must be monic, vanish to order one at zero, and after division by x use only the irreducible cyclotomic factors of S_30. At x=1 the factors Φ_2, Φ_3, Φ_5 have values 2,3,5, respectively, while all mixed factors have value one. Hence the 30-size condition requires the exact form
\[
 xF(x)=x\Phi_2\Phi_3\Phi_5\Phi_6^a\Phi_{10}^b\Phi_{15}^c\Phi_{30}^d,
 \qquad D=\deg F=7+2a+4b+8c+8d.
\]
Here a,b,c,d are nonnegative integers. If F has nonnegative integer coefficients, exactly 30 counting multiplicity, it has at most 30 nonzero terms. For any polynomial with k nonzero terms, a nonzero root cannot have multiplicity k: the k Euler derivatives (x d/dx)^j for j=0,…,k−1 evaluated at that root give a Vandermonde system in the distinct exponents multiplying nonzero coefficients and nonzero powers. Thus a,b,c,d≤29, and D≤7+29(2+4+8+8)=645.

For stronger finite pruning, F is reciprocal, so for any point |ζ|=1, nonnegativity gives |F'(ζ)|≤Σ n[x^n]F = 30D/2. If ζ is a primitive p-th root for one of p∈{2,3,5}, only Φ_p vanishes and it does so simply. At ζ the factor Φ_(pq) has value q(1−ζ)/(1−ζ^q), by the usual cyclotomic quotient; its absolute norm is q^(p−1) because q permutes the conjugates. Every other nonzero derivative factor is a nonzero algebraic integer and has absolute norm at least one. Applying the derivative estimate at all conjugates therefore gives
\[
 \max(3^a 5^b,\ 2^a 5^c,\ 2^b 3^c)\le 15D\le 9675.
\]
Finally [x]F=3−a−b−c+d, so d≥max(0,a+b+c−3).

For the exact test, F is the formal product of (1−x^k)^(e_k) on k=(1,2,3,5,6,10,15,30) with
\[
 e=(a+b+c-d-3,\ 1-a-b+d,\ 1-a-c+d,\ 1-b-c+d,\ a-d,\ b-d,\ c-d,\ d).
\]
The logarithmic derivative gives f_0=1 and
\[
 n f_n=-\sum_k k e_k\sum_{j\ge1,\,jk\le n} f_{n-jk}.
\]
The inner sum is the previous coefficient sum on the residue n mod k, updated in exact integer arithmetic. Since D is odd and F reciprocal, it suffices to check all coefficients to floor(D/2); their sum must be 15. Early rejection with negative coefficient or partial sum exceeding 15 is sound.

## 2. All minimum game sizes and explicit extremizer

For types t=(a,b,c,d), a set of n dice is a game precisely when the vectors sum to (n,n,n,n). Let W_k be the set of k-fold sums of local nonnegative types, W_0={(0,0,0,0)}. Then t occurs in size n exactly when (n,n,n,n)−t∈W_(n−1). Computing W_0 through W_3 is enough; every local survivor is already accounted for among n≤4, so in particular each really does occur in a valid game. The resulting complete table, using four-digit abbreviations in the order (Φ_6,Φ_10,Φ_15,Φ_30), is:

| Least game-size | All types |
| --- | --- |
| 1 (1 type) | 1111 |
| 2 (24 types) | 0010, 0100, 0110, 0111, 0121, 0211, 1000, 1010, 1011, 1021, 1100, 1101, 1121, 1122, 1201, 1211, 1212, 1222, 2011, 2101, 2111, 2112, 2122, 2212 |
| 3 (18 types) | 0000, 0020, 0120, 0200, 0210, 0221, 1020, 1110, 1200, 2000, 2010, 2021, 2100, 2201, 2223, 3011, 3101, 3112 |
| 4 (1 type) | 3000 |

The extremal type 3000 occurs in a four-dice game with partners 1222,0111,0111. Their exponent total is (4,4,4,4). In any game of size less than three, the first exponent of the extremal die already exceeds the required total. In a game of size three the other two dice must both have a=0; all such types in the table have last exponent d≤1, so the total d is at most 2 instead of 3. Thus it genuinely requires four. Its 30 labels are
1, 3, 3, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8, 9, 9, 9, 10, 10, 10, 11, 11, 12, 12, 14.

## 3. Complete portable verification

The [standalone Python script](../replay/215/replay-1.py) reconstructs the preceding table and an explicit witness in each least size. Here is a stand-alone concise version, using only the Python standard library:

~~~python
from itertools import product
from collections import Counter
K=(1,2,3,5,6,10,15,30)
def norm(a,b,c):
    return max(3**a*5**b,2**a*5**c,2**b*3**c)

def valid(a,b,c,d):
    D=7+2*a+4*b+8*c+8*d
    if norm(a,b,c)>15*D: return False
    E=(a+b+c-d-3,1-a-b+d,1-a-c+d,1-b-c+d,a-d,b-d,c-d,d)
    R=[[1]+[0]*(k-1) for k in K]
    h=1
    for n in range(1,D//2+1):
        v=-sum(e*k*r[n%k] for k,e,r in zip(K,E,R))
        f,rem=divmod(v,n)
        assert rem==0
        if f<0: return False
        h+=f
        if h>15: return False
        for k,r in zip(K,R): r[n%k]+=f
    return h==15

T=[]
tests=0
for a,b,c in product(range(30),repeat=3):
    if norm(a,b,c)>9675: continue
    for d in range(max(0,a+b+c-3),30):
        tests+=1
        if valid(a,b,c,d): T.append((a,b,c,d))
assert (tests,len(T))==(4141,44)
W={(0,0,0,0)}
least={}
for n in range(1,5):
    for t in T:
        if tuple(n-i for i in t) in W:
            least.setdefault(t,n)
    W={tuple(a+b for a,b in zip(s,t)) for s in W for t in T}
assert set(T)==set(least)
assert Counter(least.values())=={1:1,2:24,3:18,4:1}
assert [t for t in least if least[t]==4]==[(3,0,0,0)]
~~~

## Independent direct check

A second replay uses direct formal multiplication or geometric summation of individual factors, not the logarithmic derivative, and then expands all surviving polynomials through their full degree. Of 4,141 globally bounded tuples, 2,851 met the actual-degree norm bound, 46 passed the short prefix check, and exactly the same 44 survived full polynomial expansion (also checked for reciprocity and total mass 30). Iterating over all multisets of n types instead of difference sums gave 1, 13, 85, 524 valid games respectively at n=1,2,3,4, and the same least-size histogram. The legacy paper assumes n>1 for games in general but expressly defines the standard die to have game-size 1 (printed p. 246), matching the table.
