# Per Alexandersson MO424601: two-tree noncrossing forests and skew SYT

Status: **complete for the entire posed source bundle**, one shared result. June 13, 2022 primary: https://mathoverflow.net/questions/424601/bijection-between-forests-and-skew-syt-cyclic-sieving . For each n≥1, set m=n+2 and λ=(2n+1,n)/(1). We prove the original equality of the major-index and forest polynomials at **both** all n-th and all m-th roots, give an explicit reversible bijection from the noncrossing 2-component forests on m labeled circular vertices to SYT(λ), and identify one-step forest rotation directly as cyclic motion of m factors of a tableau row-word. The bijection is not an ordering/counting matching and is equivariant for this explicit action.

## Priority

- As of 2026-11-28, the reviewers checked the official live Stack Exchange API: zero exact posted answers, two comments about other cyclic-sieving phenomena for q-Catalan numbers. The direct public question agrees; occasional tag/catalog neighboring answer counts are irrelevant. Exact-title and URL-ID searches, "Left To Solve" with the ID, and distinctive-phrase searches mixing two components, skew tableaux, ternary/binary words and cyclic sieving found no prior answer to the exact map/action or root comparison.
- Old and credited: forest CSP on its own with the different polynomial, Stefan Kluge, https://arxiv.org/abs/1106.0992 (2012 EJC DOI 10.37236/2419), formula (2) and Theorem 1.1. Unlabelled shapes or different Catalan CSPs do not give the map below. Old and credited: order-n skew-tableau CSP on its own, Alexandersson–Pfannerer–Rubey–Uhlin, https://arxiv.org/abs/2004.01140 (Theorem 49 in journal numbering). The paper has an existence action, not the order-(n+2) action here.
- The single-interval tree-to-ternary-tree bijection is known: Apostolakis, https://arxiv.org/abs/1807.11602v2 §2.7; related construction Stanley, Enumerative Combinatorics II, exercise 5.46 solution (credits Simion and Postnikov). We reproduce the appropriate variant; the new bridge here is recutting two ternary words into a cyclically labeled list of binary words using the two starting positions supplied by the cycle lemma.

## 1. Prove the exact root-of-unity conjecture

Set Gaussian binomials to zero when the lower index is negative or exceeds the upper. The stable principal specialization of the skew Schur function gives
\[
Y_n(q)= (q;q)_{3n}s_{\lambda}(1,q,q^2,\ldots)
       ={3n\brack n}_q-{3n\brack n-2}_q.
\]
Indeed the Jacobi–Trudi determinant is \(h_{2n}h_n-h_{2n+2}h_{n-2}\), and \(h_k(1,q,q^2,\dots)=1/(q;q)_k\) for k≥0, with \(h_{-1}=0\). This is the ordinary major index whose letter i is counted when i+1 is in a lower row. The comparator is the exact Kluge polynomial specialized to two components:
\[
F_n(q)=\frac{[n+2]_q}{[2n+2]_q}{3n+1\brack n}_q.
\]
Let \(\xi\) have exact order d.

- d=1: the equality is
\({3n\choose n}-{3n\choose n-2}=\frac{n+2}{2n+2}{3n+1\choose n}\).
It follows from factorials, also directly when n=1.
- d≥2 divides n: write n=da. If d>2, the ratio \([n+2]/[2n+2]\) is 1 at \(\xi\) and q-Lucas sends both first Gaussian factors of interest to \({3a\choose a}\); the second term of Y is zero because lower remainder d−2 is positive while upper remainder is zero. If d=2, the ratio's removable-limit value is \((n+2)/(2n+2)=(a+1)/(2a+1)\) (take the ratio of derivatives of \(1-q^{n+2}\) and \(1-q^{2n+2}\)). The two Y Gaussians give \({3a\choose a}-{3a\choose a-1}\), as desired.
- d>2 divides n+2: write n=da−2. The forest ratio is zero with denominator nonzero, so \(F_n(\xi)=0\). For d≥6, the upper remainder of 3n is d−6 and the lower remainders of n,n−2 are d−2,d−4, so both terms of Y vanish. For d=3, upper remainder is 0 and lower remainders are 1,2 (for n=1 the second term is identically zero). For d=4, the two lower quotients equal a−1 and Gaussian remainder factors are \({2\brack2}_\xi={2\brack0}_\xi=1\). For d=5, lower quotients again agree, and factors are \({4\brack3}_\xi={4\brack1}_\xi\). Thus Y vanishes in every case.

## 2. The explicit labeled forest–tableau bijection

**The two components are circular intervals.** If there were alternating boundary points A,B,A,B from the two components, join the two A points and the two B points by the corresponding simple tree paths. They cannot be disjoint: a simple path joining opposite-class endpoints across the disk separates the other two between the alternate boundary arcs. For rigor, if a path passes through additional boundary points, perturb its intermediate vertices and boundary edges slightly into the open disk, keeping the paths disjoint (the original paths are disjoint compact sets and hence positively separated); then use the separation by a proper arc. Without this alternation each of the two components occurs in exactly one cyclic run. In each run put the vertices in the order from immediately after the other run. This starting point is intrinsic and does not depend on choice of the global label 1.

**The known tree-to-ternary-word map.** For completeness: for a noncrossing tree on the linearized interval [r], output a single leaf L if r=1. Otherwise let j be the last neighbor of vertex 1, delete the edge (1,j), and write [1,s] for the component of 1. To see it is of this form, no vertex >j can reach 1 after deletion: the first step crossing from >j to a vertex strictly between 1 and j would cross the deleted edge, and an edge from >j to 1 is excluded by maximality. The two components after deletion are intervals by the preceding argument, and the first cannot wrap because it misses the last vertex r (also when j=r). Hence it is [1,s], with s<j. The other component [s+1,r] is the union of two trees on [s+1,j] and [j,r], meeting just at j: no edge can jump from strictly below to strictly above j without crossing (1,j). The encoding is I followed by the encodings of these three ordered trees, in the order [1,s], [s+1,j], [j,r]. Conversely, the three child sizes determine these intervals uniquely (j is the sum of the first two sizes); join at j and restore edge (1,j). Thus the code is a full ordered ternary preorder word, with \(a=r-1\) internals I and \(2a+1\) leaves L. The letter I contributes +2, L contributes −1; a ternary tree word is characterized by nonnegative sums on all proper prefixes and final sum −1, as seen by visiting vertices in preorder with one initial open child slot.

**Recut one interval tree into one binary word per vertex.** Re-evaluate the same letters by assigning I weight +1, L weight −1. The final sum on a ternary tree word with a internals is \(-a-1\); each proper-prefix binary sum is its ternary sum minus the number of I in that prefix, hence ≥−a. Split at first hits to −1,−2,…,−(a+1). The new factors are binary preorder tree words (same open-slot criterion, now one I creates two slots and fills one), and the last factor ends precisely at the original word end. Assign these a+1 words to the a+1 interval vertices in their order. Apply this to both components, giving one ordered full binary tree word \(B_i\) per polygon vertex i, with n internals in all.

**Inverse binary-list to two interval trees.** Concatenate all \(B_i\) in increasing label order in a circle. Give letters ternary weights (+2,−1). Their sum is −2: there are n I and \(2n+2\) L. The cycle lemma says that exactly two indexed starting positions have all proper prefix sums greater than −2, so admit a split into two full ternary preorder words, using the first hit to −1. Here is a short proof avoiding any issue with periodic words. Extend the sums \(S_i\) to a bi-infinite stream of period length N with \(S_{i+N}=S_i-2\), so \(S_i\to+\infty\) as \(i\to-\infty\). An indexed start i is good iff \(S_{i+N}<S_{i+t}\) for all \(0≤t<N\), or equivalently \(i+N\) is a strict running minimum among all past indices (older positions have larger sums by periodic drift). The running minimum drops by 2 each period, and every strict drop is 1, since the steps are +2 or −1. Thus there are exactly two such indices per period. In a good rotation, its two ternary factors can be swapped and still give a valid preorder forest, so the two good cuts are precisely the two ternary boundaries. In addition, re-cutting both ternary factors by the preceding binary procedure gives m binary trees. They have to be the original cyclic list: for binary weights the same running-minimum argument with periodic drift −m gives exactly m good starts, and the m starts of the original \(B_i\) are all good (cyclic permutations of a valid binary forest are valid). The m starts of the re-cut binary factors are also all good. Therefore both sets of cuts coincide. In particular both ternary cuts occur at vertex boundaries. Interpret the two ranges of vertices as the interval partitions and decode both ternary trees. This inverts the previous construction without choosing or distinguishing a cut, even for periodic words.

**Binary list to skew tableaux.** Take \(B_1B_2\cdots B_m\), reverse it, replace L by U and I by D. The resulting path V begins with UU and has strictly positive height on every nonempty prefix: the binary sum on the whole word is −m, and all proper prefixes before reversal have sum >−m, so reversed prefixes with the signs switched have height >0. In particular U is forced for both first steps. Remove these first two U's to get a length-3n word w with 2n U's, n D's, and every prefix with number of U's minus number of D's ≥−1. Put i in the skew tableau's first row if w_i=U and second row otherwise, each row in increasing order. Because its upper row begins in column 2 and its lower row in column 1, column inequalities are exactly that prefix condition (each j-th bottom letter, j≥2, must be preceded by at least j−1 top letters). Conversely prepend UU to a tableau row-word, reverse, put L for U and I for D, and split at successive new negative levels of binary weight to recover the unique list of m binary trees. This proves the explicit bijection.

## 3. What rotation does, directly on tableaux

Given a tableau, prepend UU to its row-word. Factor the resulting strictly positive path uniquely as the product of \(m\) factors \(UD_1,UD_2,\ldots,UD_m\), where D_i is a possibly empty Dyck word. This factorization is the reversal/sign change of the binary-word factorization above: each individual reversed binary tree word is strictly positive, ends at height 1 relative to its start, and dividing off its first U leaves a Dyck word. The decomposition can also be found cutting just before the last up-step from each height 0 through m−1 to the next height. Rotate the factor list one position to the left, delete the first two U's of the new concatenation, and rebuild the skew tableau. Every such reordered concatenation again has all nonempty prefix heights strictly positive. This is the exact action corresponding to positive polygon rotation i↦i+1 because the labeled binary list changes from \((B_1,\ldots,B_m)\) to \((B_m,B_1,\ldots,B_{m-1})\) and reversing the whole word reverses the list. Its order is m, as seen using any list with all n≥1 internal vertices at just one root vertex.

As a cross-check, a rotation of order d leaves the binary list fixed only if it repeats a block d times, so d must divide both n and m; only d=1,2 are possible. At d=2, \(a=n/2\), the fixed count equals the number of lists of a+1 binary trees with a internal vertices in total: via the same reversal/delete-first-U argument, this is the usual ballot number \({3a\choose a}-{3a\choose a-1}\). At d=1 all tableaux are fixed. Thus the order-m CSP follows directly from the bijection and the evaluations, as well as by transfer from the prior Kluge result.

## 4. Exact finite replay (not a premise of proof)

Python 3 with SymPy. Directly enumerate all edge subsets of size n on n+2 vertices for n=1,…,6; test crossings and acyclicity independently, then check pairwise distinct images, exact inverse, rotation intertwining, valid tableau row-prefixes, and all rotation fixed counts. Result: 18,573 forests, counts 3,14,75,429,2548,15504 and half-turn counts respectively 2,9,48 at n=2,4,6. The major-index distribution computed on each resulting list equals the independently computed Jacobi–Trudi Gaussian expression. Also 107 exact cyclotomic remainders compared for n=1,…,20 and every divisor of n or n+2; no floating roots used.

```python
from itertools import combinations
from collections import Counter
from math import comb
import sympy as s

def enc(V,E):
    if len(V)==1:
        assert not E
        return (0,)
    u=V[0]
    j=next(v for v in V[:0:-1] if frozenset((u,v)) in E)
    F=E-{frozenset((u,j))}
    A={u}
    while True:
        X=A | {v for e in F if e&A for v in e}
        if X==A: break
        A=X
    h=len(A)
    assert set(V[:h])==A
    k=V.index(j)
    parts=V[:h],V[h:k+1],V[k:]
    return (1,)+sum((enc(P,{e for e in E if e<=set(P)}) for P in parts),())

def cuts(W,arity):
    h=0
    for i,v in enumerate(W):
        h+=arity*v-1
        if h<0: yield i+1
        # use one open slot, reset after completion
        if h<0: h=0
    assert h==0

def parse(W,V):
    if len(W)==1:
        assert W==(0,) and len(V)==1
        return set()
    assert W[0]
    a,b,c=cuts(W[1:],3)
    J=(0,a,b,c)
    ts=[W[1+J[i]:1+J[i+1]] for i in range(3)]
    k1,k2,k3=[sum(w)+1 for w in ts]
    u,v=V[0],V[k1+k2-1]
    sub=[V[:k1],V[k1:k1+k2],V[k1+k2-1:]]
    return {frozenset((u,v))}.union(*(parse(w,z) for w,z in zip(ts,sub)))

def good_cuts(W):
    for i in range(len(W)):
        P=W[i:]+W[:i]
        h=0
        for v in P[:-1]:
            h+=3*v-1
            if h<=-2: break
        else: yield i

def forward(E,m):
    T=[]
    Tsets=[]
    for i in range(m):
        A={i}
        while True:
            X=A | {v for e in E if e&A for v in e}
            if X==A: break
            A=X
        if A not in Tsets: Tsets.append(A)
    assert len(Tsets)==2
    B=[None]*m
    for A in Tsets:
        (k,)= [i for i in A if (i-1)%m not in A]
        V=[(k+j)%m for j in range(len(A))]
        assert set(V)==A
        W=enc(V,{e for e in E if e<=A})
        J=[0]+list(cuts(W,2))
        for a,b,v in zip(J,J[1:],V):
            B[v]=W[a:b]
    assert all(B)
    return sum(B,())[::-1][2:]

def backward(C):
    W=(0,0)+C
    W=W[::-1]
    m=len(W)-2*sum(W)
    B=[0]+list(cuts(W,2))
    a,b=good_cuts(W)
    aa,bb=B.index(a),B.index(b)
    return parse(W[a:b],list(range(aa,bb)))|parse(W[b:]+W[:a],list(range(bb,m))+list(range(aa)))

def forest(E,m):
    P=list(range(m))
    def rt(x):
        while P[x]!=x: x=P[x]
        return x
    for a,b in E:
        a,b=rt(a),rt(b)
        if a==b:return False
        P[a]=b
    return True

def cross(e,f):
    a,b=e; c,d=f
    return a<c<b<d or c<a<d<b

def step(C):
    V=(0,0)+C
    W=V[::-1]
    B=[0]+list(cuts(W,2))
    last=W[B[-2]:][::-1]
    assert V[:len(last)]==last
    return (V[len(last):]+last)[2:]

def brute(n):
    m=n+2
    Es=list(combinations(range(m),2))
    out=set()
    maj=Counter()
    fixed=[0]*m
    for E in combinations(Es,n):
        if any(cross(e,f) for e,f in combinations(E,2)) or not forest(E,m): continue
        G={frozenset(e) for e in E}
        C=forward(G,m)
        assert C not in out and len(C)==3*n and sum(C)==n
        out.add(C)
        assert backward(C)==G
        assert forward({frozenset((j+1)%m for j in e) for e in E},m)==step(C)
        assert min(sum(1-2*x for x in C[:i]) for i in range(len(C)+1))>=-1
        maj[sum(i for i in range(1,len(C)) if C[i-1:i+1]==(0,1))]+=1
        for t in range(m): fixed[t]+={frozenset((j+t)%m for j in e) for e in E}==G
    ordinary=comb(3*n,n)-(comb(3*n,n-2) if n>=2 else 0)
    assert len(out)==ordinary
    assert all(f==0 for j,f in enumerate(fixed) if j not in (0,m//2))
    if m%2==0:
        a=n//2
        expect=comb(3*a,a)-comb(3*a,a-1)
        assert fixed[m//2]==expect
    else:
        assert all(f==0 for f in fixed[1:])
    return len(out),fixed,maj

q=s.Symbol('q')
from functools import cache
@cache
def gb(n,k):
    if k<0 or k>n: return s.Poly(0,q)
    if k==0 or k==n:return s.Poly(1,q)
    return gb(n-1,k-1)+s.Poly(q**k,q)*gb(n-1,k)

tot=0
for n in range(1,7):
    count,fixed,maj=brute(n)
    assert s.Poly.from_dict(dict(maj),q)==gb(3*n,n)-gb(3*n,n-2)
    print(n,count,fixed,flush=True)
    tot+=count
checks=0
for n in range(1,21):
    Y=gb(3*n,n)-gb(3*n,n-2)
    N,r=divmod(s.Poly(1-q**(n+2),q)*gb(3*n+1,n),s.Poly(1-q**(2*n+2),q))
    assert r.is_zero
    for d in range(1,n+3):
        if n%d==0 or (n+2)%d==0:
            assert ((Y-N)%s.Poly(s.cyclotomic_poly(d,q),q)).is_zero
            checks+=1
print('exact forests',tot,'cyclotomic remainder checks',checks)
```
