# Distinct-bigram words: exact 4^n-time count and ratio-one asymptotic

**Primary:** [MO181224](https://mathoverflow.net/questions/181224/computing-exact-or-asymptotics-for-number-of-strings-over-an-alphabet-of-size-n), September 2014. For an alphabet of size n, let A(n) count words including the empty word in which no substring of length >1 repeats. The question asks for either a reasonably tractable exact summation or a ratio-one asymptotic.

**Both requests resolved.** As n → ∞,
\[
A(n)\sim 2n(n!)^n.
\]
Moreover, for a uniformly chosen valid nonempty word W,
\[
\Pr\!\left(\frac{n^2-(|W|-1)}{\sqrt n}\le x\right)\longrightarrow
  1-e^{-x^2/4}\qquad(x\ge0).
\]
A symmetric root-of-unity formula below also computes the exact count by word length in at most \(4^n\operatorname{poly}(n)\) bit operations, as opposed to enumerating an exponentially larger collection of individual words or looping through \(2^{n^2}\) candidate arc sets.

**Priority screen.** Full private project checks for MO181224, A246536, title phrase and related MSE3202509 returned zero earlier notes. The live official Stack Exchange answer API returned zero posted MO answers (independently checked by parent), although the comments contain the key graph reformulation by Kevin Ventullo and correction to the looped directed complete graph by Brendan McKay (#454648). McKay mentions that the longest-trail count is a determinant, explicitly not knowing the shorter case. [OEIS A246536's internal record](https://oeis.org/A246536/internal) lists n≤5 and the questioner's bound \(A(n)>2(n!)^n\), not a count formula or the asymptotic. The related [MSE3202509](https://math.stackexchange.com/questions/3202509/number-of-trails-in-a-complete-digraph-with-loops) answer gives the full-length de Bruijn count \((n!)^n\) and explicitly withdraws a naive upper bound by trail extension. Searches by exact title, MO ID, OEIS ID, asymptotic, random trails, and Left To Solve found no exact prior formula or asymptotic. BEST/last exits, the directed matrix-tree theorem, Cayley, a configuration model and occupancy estimates are standard ingredients; the combination and the resulting asymptotic are the findings here, not a claim of exhaustive literature priority.

## 1. From words to trails, and the exact graph contribution

It suffices to forbid any repeat of a length-two factor: a repeated longer factor repeats its first two letters. Associate a nonempty word to the trail formed by its consecutive ordered pairs in the complete directed graph on [n] with every loop. There is no rotation/origin quotient. A letter by itself is a zero-arc trail (n choices). Let \(T_{n,k}\) count trails of length \(n^2-k\), \(0\le k\le n^2\), so \(A(n)=1+\sum_kT_{n,k}\).

Suppose an arc set H is to be traversed from s to t. Let d_i be its outdegree and let S be its active vertex set, including t and all vertices incident to arcs. Restrict to \(d_i\ge1\) for all \(i\in S-\{t\}\), as is necessary for a trail. The necessary balance is
\[
d_i-\operatorname{indeg}_H(i)=\mathbf1_{i=s}-\mathbf1_{i=t}.
\]
Then the exact count of tours from s to t using H is
\[
\tau_t(H)d_t!\prod_{i\in S-\{t\}}(d_i-1)! . \tag{1}
\]
Here \(\tau_t(H)\) counts directed spanning trees on S oriented toward t; loops may occur in the trail but never in such a tree. A singleton has tree count 1, including the zero-arc word. The formula returns zero if disconnected and all other conditions hold.

For completeness, order each vertex's out-arcs by their order of use. The final exits at vertices other than t form an in-tree: they cannot form a cycle, since after each final exit toward another vertex in the cycle that vertex must still depart, giving a strictly increasing cycle of final exit times. Conversely prescribe a tree and require its arcs last in the corresponding outgoing lists. Start at s and always use the next unused out-arc. If stuck at a vertex, the balance of the used path versus H forces it to be t. If any arcs then remain, their unused digraph is balanced. Any vertex with an unused arc has its tree exit unused (except t, which is stuck), so the head of that exit also has unused outdegree by balance. Following tree arcs reaches t, a contradiction. Thus exactly the listed factorial choices work. This is the last-exit proof of the appropriate BEST count. In particular \(\tau_t\) is the cofactor of the out-Laplacian \(L\), whose nonloop arc i→j adds \(e_i-e_j\) to row i; the diagonal-loop contribution cancels. For the full graph, \(\tau_t=n^{n-2}\) by Cayley for n≥2, giving \(T_{n,0}=(n!)^n\) after summing over t, as already known.

## 2. Exact exponentially compressed counting

Let \(m=|S|\ge1\), fix a distinguished root \(t\in S\), set \(x_t=1\), and work in Laurent variables \(x_i\) for \(i\ne t\). Include a length-marking variable z and put \(a_{ij}=zx_i/x_j\). A root loop has \(a_{tt}=z\). Use row vectors in \(m-1\) dimensions with \(e_t=0\).

Define the scalar and row polynomials
\[
\begin{aligned}
R_t&=\sum_{U\subseteq S}|U|!\prod_{j\in U}a_{tj},\\
B_i&=\sum_{\varnothing\ne U\subseteq S}(|U|-1)!\left(\prod_{j\in U}a_{ij}\right)
          \sum_{j\in U\setminus\{i\}}(e_i-e_j)\quad(i\ne t),\\
P_m(z,x)&=R_t\det\big[B_i\big]_{i\ne t}.
\end{aligned}
\]
The determinant of size zero is 1. Each row chooses exactly the arcs of H with that tail, so by determinant multilinearity its monomial records (1) and the balance \(x_i^{d_i-\operatorname{indeg}_H(i)}\), with arc-count in z. A nonroot vertex has positive outdegree by design. If root has outdegree zero, the required balance makes it active for an open walk; for a closed walk it would be isolated and have zero cofactor unless m=1. Thus no unused vertices lead to overcount. Setting the root variable to 1 loses no conditions because the sum of all balances is zero. Hence
\[
1+\sum_{m=1}^n\binom nm m \left([x^0]P_m(z,x)+
   \sum_{s\ne t}[x_s]P_m(z,x)\right)
\tag{2}
\]
has coefficient of \(z^\ell\) equal to the number of nonempty valid words of arc-length \(\ell\), except for the extra empty word in the constant coefficient. In particular z=1 gives \(A(n)\). The notation \([x_s]\) requires exponent 1 at s and exponent 0 at every other nonroot vertex.

To evaluate the coefficient expression, let \(Q=m+1\), \(\zeta\) be a primitive Qth root of unity, and take independent \(x_i\) in the set of its powers. A balance exponent is between \(-(m-1)\) and \(m-1\) (loops cancel), so none of the unwanted exponents aliases 0 or 1 modulo Q. The desired coefficient expression is exactly the average of
\[
P_m(z,x)\left(1+\sum_{i\ne t}x_i^{-1}\right).
\]
The polynomial and the sum are invariant under relabeling the nonroot vertices: the matrix minor's rows and columns are simultaneously permuted. Consequently sum just over multisets of \(m-1\) powers selected among Q possible powers, weighting each by its multinomial multiplicity. There are \(\binom{2m-1}{m-1}<4^m\) evaluations.

Each evaluation requires polynomial time. If \(y_j=x_j^{-1}\), \(u_i=zx_i\), then
\[
R_t=\sum_{\ell=0}^{m}\ell!u_t^\ell e_\ell(y_S),\qquad
B_i=\sum_{j\ne i} u_i y_j
 \left(\sum_{\ell=0}^{m-1}\ell!u_i^\ell e_\ell(y_{S-\{j\}})\right)(e_i-e_j).
\]
The \(e_\ell\) are the elementary symmetric polynomials, computed by multiplying linear factors, with an omitted factor obtained by recurrence. Exact algebraic evaluations can be done over \(\mathbb{Z}[\zeta]\) with the indeterminate z. For a transparent bit-complexity justification, represent every power of \(\zeta\) as \(X^k\), \(0\le k<Q\), construct the polynomial entries with these powers, and compute the determinant over the integers in X and z by evaluation/interpolation on polynomial-size integer grids (both degrees polynomial in m). Intermediate entry and determinant bit lengths are polynomial in m, by degree, factorial coefficient bounds and the determinant expansion bound. Then reduce X modulo \(\Phi_Q\), sum and divide by \(Q^{m-1}\). All those operations have polynomial bit complexity per evaluation. This gives the stated \(4^n\operatorname{poly}(n)\) bound even for the entire polynomial. Alternately CRT over primes 1 mod Q is convenient for small exact replay; the formal ring argument does not need any prime-generation estimate.

## 3. Deficit scaling: fixed \(k/\sqrt n\)

Write \(N_n=(n!)^n\). In the omitted arc set \(D=K_n^{\to,\mathrm{loop}}-H\), write r for outdegrees and c for indegrees; both sum to k. The condition is \(c=r\) for a closed trail or \(c=r+e_s-e_t\) for an open trail from s to t. In the open case \(s\ne t\) and \(r_t\ge1\). When \(k\le n/2\), all n vertices have positive outdegree in H. Dividing (1) by \(N_n\) gives the exact contribution for given H and endpoints:
\[
\frac{\tau_t(H)}{\prod_{i\ne t}(n-r_i)}
 \prod_{i=1}^n\frac1{(n)_{r_i}}. \tag{3}
\]
Here \((n)_r=n(n-1)\cdots(n-r+1)\). The factor in front of the product is \((1+o(1))/n\) uniformly over all omissions and t when \(k=O(\sqrt n)\). In fact, \(\tau_t(H)\le n^{n-2}\), and a uniformly chosen Cayley tree oriented toward t uses any specified directed nonloop arc with probability at most 2/n (its undirected edge appears with probability 2/n by symmetry; loops cannot appear). A union bound yields \(\tau_t(H)\ge n^{n-2}(1-2k/n)\). Also
\[
1\le \frac{n^{n-1}}{\prod_{i\ne t}(n-r_i)}\le e^{2k/n}\quad(k\le n/2)
\]
by \(-\log(1-u)\le2u\) for \(0\le u\le 1/2\).

For \(k>0\), the number of loop-allowed simple directed graphs D with margins r,c is
\[
\frac{k!}{\prod_i r_i!c_i!}\Pr(\text{simple in the configuration pairing}), \tag{4}
\]
because each simple adjacency matrix admits exactly \(\prod_i r_i!c_i!\) labeled stub matchings. Pairing is a uniform bijection between the k labeled source stubs and k labeled destination stubs. Repeated copies of a loop are disallowed just like any other repeated ordered arc. For \(k\ge2\) the probability of a multiple arc is at most
\[
\frac{2\left(\sum_i\binom{r_i}{2}\right)
          \left(\sum_i\binom{c_i}{2}\right)}{k(k-1)}
\]
by a union bound over two source and two destination stubs and their two bijections.

Introduce ordinary independent uniform occupancy: throw k balls into n boxes and let \(R=(R_i)\) be box counts. Its mass at r equals \(k!/(n^k\prod r_i!)\). Combining the basic c=r part of (4) with the product of (3) gives the occupancy mass times
\[
W(r)=\prod_i\frac{n^{r_i}}{r_i!(n)_{r_i}}.
\]
Set W=0 if some \(r_i>n\) (not realizable). For open s,t multiply by \(r_t/(r_s+1)\), and by the appropriate simplicity probability from (4). Closed trails have n possible roots, with no extra factorial multiplier.

Suppose \(k/\sqrt n\to x\in(0,\infty)\). There are no triple occupancies with probability \(1-O(k^3/n^2)=1-o(1)\), using the expected number of co-box triples. The number B of doubly occupied boxes tends to \(\operatorname{Pois}(x^2/2)\): the exact probability of B=b and no triples is
\[
\frac{(n)_{k-b} k!}{n^k 2^b b!(k-2b)!},
\]
which tends to \(e^{-x^2/2}(x^2/2)^b/b!\) for each b by expanding the falling factorial; tightness also follows from bounded expected number of co-box pairs. On no triples and B≤M for fixed M, \(W(r)=(n/(2(n-1)))^B=(1+o(1))2^{-B}\). The simplicity probability is \(1-O_M(k^{-2})\) uniformly over valid open or closed endpoint choices, because the two sums of binomial terms in the previous display are at most \(M\) and \(M+2\), respectively: increasing one box from ≤2 to ≤3 adds at most 2, and decreasing another does not increase the sum. The open endpoint multiplier summed over all ordered pairs satisfies
\[
k(n-k-1)\le \sum_{s\ne t}\frac{r_t}{r_s+1}\le nk.
\]
Indeed, at most k boxes are nonempty, so in the sum over s for each t there are at least \(n-k-1\) zero boxes with s≠t, each contributing 1 times \(r_t\). This bound does not depend on the magnitude of the degrees.

For the discarded exceptions \(W\le1\), as shown in the next section, and normalized endpoint weights (after division by nk) are bounded by 1 before simplicity. Thus we can use first \(n\to\infty\), then \(M\to\infty\). Substituting (3) and (4), the closed part is \(O(N_n)\), while the open part divided by \(k N_n\) tends to
\[
\mathbb E[2^{-\operatorname{Pois}(x^2/2)}]=e^{-x^2/4}.
\]
Consequently \(T_{n,k}/(kN_n)\to e^{-x^2/4}\) along every such sequence k(n). This implies uniform convergence to the profile on each compact subinterval of \(0<x<\infty\): otherwise pick a sequence of witness lattice points, extract a converging subsequence of their rescaled positions, and contradict the sequential result and continuity.

## 4. Uniform tails and summation

For \(n\ge3\) and \(1\le r\le n\),
\[
r!(n)_r/n^r\ge (9/8)^{r-1}.
\]
For r=1 it is 1, and r=2 gives at least 4/3. For r≥3 the left side is increasing in n at fixed r and at n=r is \(V_r=(r!)^2/r^r\). Here \(V_3=4/3>(9/8)^2\), and \(V_{r+1}/V_r=(r+1)/(1+1/r)^r\ge(r+1)/e>9/8\). Thus writing \(C=k-|\{i:R_i>0\}|\) for the number of repeated balls (all but the first in each occupied box), \(W\le(8/9)^C\).

There are absolute constants \(C_0,c_0>0\) such that
\[
\mathbb E[(8/9)^C]\le C_0\exp\{-c_0\min(k^2/n,k)\}.
\tag{5}
\]
For \(2\le k\le2n\), expose first \(m=\lfloor k/2\rfloor\) balls. If the first part has at least m/2 repeats, the whole factor is at most \((8/9)^{m/2}\). Otherwise there are at least m/2 occupied boxes in it. Given those first balls, each later ball independently falls in their occupied set with probability at least m/(2n), and each such hit guarantees a repeat. The expected factor is therefore at most \((1-m/(18n))^{k-m}\) on that part. The two terms give (5) since \(m\ge k/3\) and \(k-m\ge k/2\). If \(k>2n\), use \(C\ge k-n\ge k/2\); k=0,1 are absorbed into \(C_0\).

For \(k\le n/2\), (3) has tree factor at most \(e/n\). Using the upper bound in (4), summing the n closed roots and at most nk open factorial multiplier, and using (5), gives
\[
T_{n,k}/N_n\le e C_0(1+k)e^{-c_0 k^2/n}.
\]
For all larger k no assumption about active support is needed: choose arbitrary orders of the outgoing arcs of each vertex; for fixed start the orders uniquely specify a trail using H if there is one, so use the upper bound \(\prod_i(n-r_i)!\) in place of (1). This is (3) with tree factor bounded by 1 for each endpoint choice. The same configuration and occupancy proof gives
\[
T_{n,k}/N_n\le n C_0(1+k)e^{-c_0\min(k^2/n,k)}\qquad(k>n/2).
\]
That range is exponentially negligible even summed up to \(n^2\). The dense estimate shows the k≤ε√n part is \(O(\epsilon^2 n+\sqrt n+1)\) after dividing by \(N_n\), and the k≥L√n part through n/2 is \(O(n\int_{L-1}^\infty (x+1)e^{-c_0x^2}\,dx)\) for \(L\ge2\). On the remaining compact interval use the uniform profile and Riemann sums. This proves
\[
\lim_{n\to\infty} \frac{A(n)}{nN_n}
=\int_0^\infty x e^{-x^2/4}\,dx=2.
\]
The same argument restricted to k≤x√n gives the displayed Rayleigh law; at x=0 the full-length proportion tends to zero. The isolated empty word changes neither limit.

## 5. Reproducible exact Python check

The following code performs modular root-of-unity filtering from (2) and CRT; it also independently compares the entire length polynomial for n=1,2,3,4 against prefix extension by arc bit masks. Equality at \(n^2+1\) distinct z-values modulo the chosen prime implies coefficient equality modulo that prime. The coefficients for n≤4 are smaller than this prime since the total sum is less than 3.64 million, so the exact comparison is certified. CRT reconstruction uses the upper bound \(1+n(n^2+1)(n!)^n\): for each start, full local outgoing permutations generate a deterministic trail until stuck, and at most \(n^2+1\) prefixes; every permissible trail is one such prefix by completing its outgoing orders arbitrarily.

```python
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb, factorial, lcm, prod
from sympy import isprime

def determinant(a,p):
    d=1
    for i in range(len(a)):
        pivot=next((k for k in range(i,len(a)) if a[k][i]),None)
        if pivot is None: return 0
        if pivot!=i:
            a[i],a[pivot]=a[pivot],a[i]
            d=-d
        v=a[i][i]; d=d*v%p; w=pow(v,-1,p)
        for k in range(i+1,len(a)):
            c=a[k][i]*w%p
            if c:
                for j in range(i+1,len(a)):
                    a[k][j]=(a[k][j]-c*a[i][j])%p
    return d%p

def at_fixed_t(m,z,p):
    Q=m+1
    root=next(r for g in range(2,p) if (r:=pow(g,(p-1)//Q,p))!=1
              and all(pow(r,d,p)!=1 for d in range(1,Q)))
    roots=[pow(root,e,p) for e in range(Q)]
    fact=[factorial(k) for k in range(m+1)]
    def weighted(E,u):
        s=0
        for k in reversed(range(len(E))):
            s=(s*u+E[k]*fact[k])%p
        return s
    total=0
    for w in combinations_with_replacement(range(Q),m-1):
        xs=[roots[e] for e in w]+[1]
        ys=[roots[(-e)%Q] for e in w]+[1]
        E=[1]+[0]*m
        for k,y in enumerate(ys,1):
            for j in range(k,0,-1):
                E[j]=(E[j]+y*E[j-1])%p
        Ex=[]
        for y in ys:
            V=[1]
            for k in range(1,m):
                V.append((E[k]-y*V[-1])%p)
            Ex.append(V)
        a=[[0]*(m-1) for _ in range(m-1)]
        for i in range(m-1):
            u=z*xs[i]%p
            for j in range(m):
                if i==j: continue
                b=u*ys[j]*weighted(Ex[j],u)%p
                a[i][i]=(a[i][i]+b)%p
                if j<m-1: a[i][j]=(-b)%p
        weight=fact[m-1]//prod(fact[v] for v in Counter(w).values())
        total=(total+weight*weighted(E,z)*determinant(a,p)*sum(ys))%p
    return total*pow(Q**(m-1),-1,p)%p

def count_mod(n,z,p):
    return (1+sum(comb(n,m)*m*at_fixed_t(m,z,p) for m in range(1,n+1)))%p

def dfs(n):
    @lru_cache(None)
    def tail(cur,used):
        a=[1]
        for v in range(n):
            e=1<<(cur*n+v)
            if not used&e:
                b=tail(v,used|e)
                a += [0]*max(0,len(b)+1-len(a))
                for i,x in enumerate(b,1): a[i]+=x
        return tuple(a)
    return [n*x for x in tail(0,0)]

if __name__=='__main__':
    import sys
    N=int(sys.argv[1]) if len(sys.argv)>1 else 8
    p0=1000000007
    for n in range(1,min(N,4)+1):
        shift=lcm(*range(2,n+2))
        p=next(k*shift+1 for k in range(p0//shift,p0//shift+1000) if isprime(k*shift+1))
        cs=dfs(n)
        for z in range(n*n+1):
            assert count_mod(n,z,p)==(1+sum(c*pow(z,k,p) for k,c in enumerate(cs)))%p
        print('profile verified',n,tuple(cs),flush=True)
    shift=lcm(*range(2,N+2))
    M=1; exact=[0]*(N+1)
    for k in range(p0//shift,p0//shift+1000):
        p=k*shift+1
        if not isprime(p): continue
        a=[0]+[at_fixed_t(m,1,p) for m in range(1,N+1)]
        Mi=pow(M,-1,p)
        for n in range(1,N+1):
            x=1+sum(comb(n,m)*m*a[m] for m in range(1,n+1))
            exact[n]+=M*((x-exact[n])*Mi%p)
        M*=p
        print('CRT prime',p,flush=True)
        if M>1+N*(N*N+1)*factorial(N)**N: break
    else: raise AssertionError('not enough primes')
    assert exact[1:min(5,N)+1]==[3,25,1885,3636297,327094648711][:N]
    print(tuple(exact[1:]),flush=True)
```

Exact replay passed in this sprint. The first four length polynomials agree coefficient by coefficient with the independent bitmask routine. CRT primes were 999999001, 1000009081, 1000011601, 1000014121, and 1000019161. The counts for n=1,…,8 are:

```text
3
25
1885
3636297
327094648711
2131886084545954033
1440861149724796088225200545
136691728517573927693495765336686172785
```

Priority limitation: a possibly related Stack Overflow crosspost, question ID 25494500, could not be retrieved through the canonical URL, short URL, official public API (timed out for parent), or exact-index searches. Its answer status remains unverified, so the screen is bounded accordingly.
