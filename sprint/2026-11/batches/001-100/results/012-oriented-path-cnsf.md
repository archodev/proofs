# The chromatic noncommutative symmetric function reconstructs oriented paths

**Primary source:** [original statement](https://arxiv.org/html/2606.03436v3#S4.SS3).

**Scope:** Conj. 2: the word of edge orientations of every oriented path is reconstructed up to reflection; three-part coefficients suffice.

**Replay:** [012-verify-coefficients.py](../replay/012-verify-coefficients.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Status: complete proof.** [Lingxiao Hao and Shenglin Zhu, The chromatic noncommutative symmetric function of oriented trees, arXiv:2606.03436v3, Conjecture 2](https://arxiv.org/html/2606.03436v3#S4.SS3) asserts that nonisomorphic oriented paths have different CNSFs. In fact, **only the coefficients with two or three parts are needed**, once the homogeneous degree (the number of vertices) is given. The proof is elementary and independent of finite testing.

## Definitions and the two-part coefficients

Let the path have \(n\) vertices in left-to-right order and write \(s_i=+1\) if the edge between vertices \(i\) and \(i+1\) goes right, \(s_i=-1\) otherwise, for \(1\le i<n\). Path reflection yields the isomorphic word \(s'_i=-s_{n-i}\); it is not the same operation as reversing all arcs in a fixed labeling.

As in [Definition 2.1](https://arxiv.org/html/2606.03436v3#S2), for any set of retained edges, the component sizes are ordered first by decreasing total degree (the sum of outdegree minus indegree in the **original** digraph), then by decreasing size. On a path the components are consecutive blocks; a cut into \(r\) blocks retains \(n-r\) edges and hence has sign \((-1)^{n-r}\) in the power-sum basis. Thus the CNSF determines the unsigned count \(c(\alpha)\) of cuts that give any particular ordered composition \(\alpha\). In particular, for \(1\le i<n/2\),
\[
c(i,n-i)=\mathbf 1\{s_i=+1\}+\mathbf 1\{s_{n-i}=-1\}
=1+\frac{s_i-s_{n-i}}{2}.
\]
These are the only two physical cuts with these two sizes; the positive-total-degree block comes first.

Group the edge positions as mirror classes \(\{i,n-i\}\). The two-part coefficients either determine both signs of a class (when they are opposite), or say the two signs are equal without telling that sign. Call the latter classes **unknown**, including the central singleton class when \(n\) is even. Reflection preserves the individual signs at all known classes and simultaneously negates the signs of all unknown classes. It remains to determine the relative signs between distinct unknown classes.

## The contributions of a physical three-block cut

For three consecutive physical blocks of sizes \((x,y,z)\), let the two cut signs be \(u=s_x,v=s_{n-z}\). The three original total degrees are \((u,v-u,-v)\). Write \(M=\max(x,z)\) and \(m=\min(x,z)\). Ordering by total degree, then size, gives this table:

| Cut signs \((u,v)\) | Output composition |
| --- | --- |
| \((+,+)\) | \((x,y,z)\) |
| \((-,-)\) | \((z,y,x)\) |
| \((+,-)\) | \((M,m,y)\) |
| \((-,+)\) | \((y,M,m)\) |

For any fixed multiset of three sizes, group its physical orders into reversal pairs \((x,y,z),(z,y,x)\), with a single order when \(x=z\). The pair for distinct endpoints depends only on the two mirror classes of \(x,z\). They are distinct because \(x\ne z\) and \(x+z<n\).

* If both classes are known, the contribution is known.
* If only one class is unknown, the contribution is independent of its unknown sign: reflection exchanges the two physical orders while fixing the known signs and negating the unknown sign. This can also be checked directly in the displayed table.
* If both are unknown, the sign pairs are \((s_x,s_z)\) and \((s_z,s_x)\). When the two signs agree, the contributions are \((x,y,z)\) and \((z,y,x)\), independently of the common sign. When they disagree, the contributions are \((M,m,y)\) and \((y,M,m)\).

A singleton physical order \((x,y,x)\) is also independent of all unknown signs: its signs are \((s_x,s_{n-x})\), and if the class is unknown its equal signs give the same palindrome in either choice. Thus, relative to a **baseline** orientation with the known signs fixed and all unknown signs set to \(+\), the observed three-part counts differ exactly by the changes due to pairs of unknown classes with opposite signs.

## The change vectors are independent

First suppose the three sizes are distinct, \(a<b<c\). For brevity let \(abc\) mean the corresponding composition, and regard the observed counts with this size multiset as the vector in coordinates \((abc,acb,bac,bca,cab,cba)\). For each choice of physical middle, the change upon replacing agreement of the two unknown endpoint signs by disagreement is:

| Physical middle | Change vector |
| --- | --- |
| \(a\) | \((0,1,-1,0,-1,1)\) |
| \(b\) | \((-1,0,0,1,1,-1)\) |
| \(c\) | \((0,-1,1,-1,0,1)\) |

These vectors are linearly independent: inspect first coordinate \(abc\), then \(cab\), then \(bca\). Therefore the observed counts minus the baseline determine the comparison for each choice whose endpoints are two unknown classes. More explicitly, writing \(R\) for the difference vector and \(d_y\) for the 0–1 change at middle \(y\) (0 when the endpoints are not both unknown), one obtains
\[
d_b=-R_{abc},\qquad d_a=d_b-R_{cab},\qquad d_c=d_b-R_{bca}.
\]

If there are exactly two equal sizes, write the multiset as \(\{r,r,t\}\) with \(r\ne t\). The sole reversal pair with distinct endpoints is \((r,r,t),(t,r,r)\). When its two classes are unknown, agreeing signs never contribute \((r,t,r)\), whereas disagreeing signs contribute it once, regardless of which size is larger. The other physical order \((r,t,r)\) is a palindrome with fixed contribution. Thus the residual in coordinate \((r,t,r)\) exactly determines the comparison. All-equal sizes are unnecessary.

## Reconstruction

For any two distinct unknown mirror classes, take their representatives \(i<j\le n/2\). There is a physical split with endpoints \(i,j\) and middle size \(n-i-j>0\). With these sizes the distinct- or repeated-size argument determines whether their signs agree. Consequently every pairwise relation between unknown signs is known. If there are no unknowns, all signs are already fixed. Otherwise set any one unknown to \(+\) and recover all others from their relation to it. The only other choice negates every unknown sign and is exactly reflection of the oriented path. This proves Conjecture 2. For \(n=1,2\) the same conclusion is immediate, or follows from having at most one unknown class.

For an oracle giving the relevant coefficients, it suffices to compare each unknown class to a fixed pivot, so only \(O(n)\) coefficients need be queried: one two-part count per noncentral mirror class, and at most two three-part counts per comparison (each needed baseline coordinate is computed by at most six physical orders).

## Scope, priority, and verification

The latest explicit arXiv revision, v3 dated September 8, 2026, still states this conjecture and reports the finite check through 24 vertices with a different coefficient family. A targeted search by exact title/identifier and conjecture wording located no public proof or disproof; [MathDB’s exact record](https://mathdb.com/p/375071/the-conjecture-that-chromatic-noncommutative-symmetric-funct) has no posted solution. This is not an established priority claim.

The independent standard-library replay below computes the relevant coefficients directly by summing original vertex degrees in each physical block, then applies the reconstruction above. It is supplementary; the proof itself is purely deductive.

Running `python3 check.py` returned: all 32,767 labeled orientations through n=15 reconstructed.

```python
#!/usr/bin/env python3
from collections import Counter
from itertools import combinations, permutations, product
from sys import argv

def profile(s):
    """Direct Definition 2.1, only one or two cut edges."""
    n=len(s)+1
    degrees=(s[0],)+tuple(b-a for a,b in zip(s,s[1:]))+(-s[-1],) if s else (0,)
    p=[0]
    for d in degrees:
        p.append(p[-1]+d)
    C=Counter()
    for number in (1,2):
        for cut in combinations(range(1,n),number):
            cuts=(0,)+cut+(n,)
            ranked=sorted(((p[b]-p[a],b-a) for a,b in zip(cuts,cuts[1:])),reverse=True)
            C[tuple(b for _,b in ranked)]+=1
    return C

def local_baseline(S,level):
    n=len(S)+1
    C=Counter()
    for a,b,c in set(permutations(level)):
        u,v=S[a-1],S[n-c-1]
        C[tuple(sz for _,sz in sorted(((u,a),(v-u,b),(-v,c)),reverse=True))]+=1
    return C

def reconstruct(n,C):
    S=baseline(n,C)
    initial=S.copy()
    U=[i for i in range(1,n//2+1) if 2*i==n or C[i,n-i]==1]
    if not U:
        return tuple(S)
    i=U[0]
    for j in U[1:]:
        k=n-i-j
        triple=(i,j,k)
        base=local_baseline(initial,triple)
        D=lambda a,b,c: C[a,b,c]-base[a,b,c]
        if k in (i,j):
            r=k
            t=j if i==k else i
            d=D(r,t,r)
        else:
            a,b,c=sorted(triple)
            db=-D(a,b,c)
            d={a:db-D(c,a,b),b:db,c:db-D(b,c,a)}[k]
        assert d in (0,1)
        S[j-1]=S[n-j-1]=1-2*d
    return tuple(S)

def baseline(n,C):
    S=[1]*(n-1)
    for i in range(1,(n+1)//2):
        d=C[i,n-i]-1
        if d:
            S[i-1],S[n-i-1]=d,-d
    return S

def main(limit):
    total=0
    for n in range(1,limit+1):
        for s in product((-1,1),repeat=n-1):
            c=profile(s)
            recovered=reconstruct(n,c)
            assert recovered==s or recovered==tuple(-x for x in s[::-1]),(s,recovered)
            total+=1
    print(f'All {total} labeled orientations through n={limit} reconstructed.')

if __name__=='__main__':
    main(int(argv[1]) if len(argv)>1 else 15)
```
