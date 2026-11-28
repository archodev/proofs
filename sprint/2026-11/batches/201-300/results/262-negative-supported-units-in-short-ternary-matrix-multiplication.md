# Negative supported units in short ternary matrix-multiplication algorithms

**Source:** [Original problem](https://mathoverflow.net/questions/518171/are-unit-term-drops-from-3%C3%973-matrix-multiplication-schemes-always-one-signed-a).

**Exact scope.** [RakTikoo's MO518171](https://mathoverflow.net/questions/518171/are-unit-term-drops-from-3%C3%973-matrix-multiplication-schemes-always-one-signed-a) reports a one-sided phenomenon for specified databases, then asks whether sign coherence forces it in \(\{0,\pm1\}\) schemes and whether there is any on-support excess drop state. The stated census of its particular databases is not contradicted here. The general sign-coherence suggestion and the existence question are answered by explicit examples of lengths 25 and 26, with no zero term, repeated tensor, or oppositely identical pair. “Length” denotes number of simple tensors and makes no assertion that 25 or 26 is the tensor rank. This construction is independent of [Tomar's separately reported kernel-verified result](https://arxiv.org/abs/2610.11823) that the tensor rank over $\mathbb F_2$ is 23, which rules out integer length 22 by reduction modulo 2 (the characteristic-zero field rank is a different issue). Exact primary page and searches found no posted answer or known signed witness at the time of this check, though the two short identities used below are elementary.

Write \(a_{ij},b_{jk},C_{ik}\) for standard basis vectors in the three tensor factors (the first two encode input linear forms, and the last the output vector). Then \(T=\sum_{i,j,k=1}^3a_{ij}\otimes b_{jk}\otimes C_{ik}\). A negative supported unit \(-E_e\) means deleting it gives \(T+E_e\), hence residual \(T-(T+E_e)=-E_e\) in the MO convention.

## Genuine length-25 construction

Start with the exact 23-term Perminov cn122 representative as printed in [Greg Sidebottom, arXiv:2610.27451, Appendix A](https://arxiv.org/html/2610.27451#A1). Among its basic products, \(M_4=a_{32}b_{22}\) enters only \(C_{32}\), through \(\mathrm{cw24}\) and \(\mathrm{cw25}\); \(M_{22}=a_{22}b_{22}\) enters only \(C_{22}\), through \(\mathrm{cw17}\) and \(\mathrm{cw18}\). Thus two actual different supported positive unit tensors share the middle factor \(b=b_{22}\).

Set \(u=a_{32},x=a_{22},v=C_{32},y=C_{22}\). Remove \(u\otimes b\otimes v\) and \(x\otimes b\otimes y\) and put in their place
\[
 \begin{aligned}
 &(u+x)\otimes b\otimes(v+y)
 +(u-x)\otimes b\otimes(v-y)\\
 &\hspace{25mm}-u\otimes b\otimes v-x\otimes b\otimes y.
 \end{aligned}
\]
Expanding proves equality with the removed two terms. All four added tensors have coefficients in \(\{0,\pm1\}\) in each factor, and each of the last two is a negative unit exactly on the support of \(T\). Dropping either gives a length-24 scheme for \(T+E_e\). The four replacements are nonzero and distinct, and the first two have supports of size four, unlike the last two. The only other possible collisions would come from a retained term with the same middle factor up to sign; no remaining product in Appendix A has middle factor \(\pm b_{22}\). Exact expansion of all 729 coefficients, pairwise inequality of the simple tensors, absence of any opposite pair, and verification of the two negative supported units were independently checked by direct integer enumeration. No pair even has two proportional factors, so no pair is directly mergeable into a simple tensor.

## Length 26, matching the primary census drop length

Use Laderman's 23 products, see [Laderman 1976](https://doi.org/10.1090/S0002-9904-1976-13988-2) and [Heule–Kauers–Seidl SAT 2019 slides pp. 23–26](https://www.cs.cmu.edu/~mheule/talks/SAT19.pdf). In those conventions \(M_6=-a_{11}b_{11}\) has coefficient \(-1\) in \(C_{11}\); its output vector after absorbing the minus in \(M_6\) is
\[
 c=C_{11}+C_{12}+C_{13}-C_{21}-C_{22}-C_{31}-C_{33}.
\]
Also \(M_{19}=a_{12}b_{21}\) enters only \(C_{11}\), positively. Let \(x=a_{11},y=a_{12},z=b_{11},w=b_{21},f=C_{11}\). The two whole tensors \(x\otimes z\otimes c\) and \(y\otimes w\otimes f\) are replaced by five:
\[
 \begin{aligned}
 &x\otimes z\otimes(c-f)
 +(x+y)\otimes(z+w)\otimes f+(x-y)\otimes(z-w)\otimes f\\
 &\hspace{25mm}-x\otimes z\otimes f-y\otimes w\otimes f.
 \end{aligned}
\]
The same identity verifies exact equality. Again all factors are ternary, all 26 tensors are distinct with no opposing pair, and dropping either explicit negative unit gives a 25-term wrong=1 point on the support of \(T\). Direct integer expansion verified all 729 coefficients of both the full decomposition and both drops. Both constructions can therefore be replayed by transcribing the primary seed scheme and making only the displayed replacements. No claim about the existence of a negative supported unit in a 23-term scheme follows from either construction.

## Self-contained replay of length 25

This uses signed two-digit labels for row and column indices and direct integer expansion. It independently verifies the seed and witness, including the absence of directly mergeable pairs (no two factors parallel).

```python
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
```

## Rank-23 audit of a newer, distinct public population

The question audited the Heule–Kauers–Seidl population. The newer [Perminov arXiv:2611.31155](https://arxiv.org/html/2611.31155) dataset is distinct and contains 21,585 ternary representatives. This bounded audit also found no negative supported unit in that population. In fact all 1,573 supported coordinate-unit terms have **exactly one summand covering their coordinate**, so no different signing of the same supports could change their positive sign. Across all three matrix-rank-one factors (not just coordinate units), the contractions have counts `{1:185415, 0:28, 2:5}`. In particular contraction \(-1\) does not occur. The three matrix ranks and the contraction \(\operatorname{tr}(UVW)\) remain unchanged under the cyclic sandwiching \((U,V,W)\mapsto(PUQ^{-1},QVR^{-1},RWP^{-1})\) and under the trace-preserving permutations/transposes of matrix multiplication, so no such transform of these representatives can give a negative supported unit. This is an extra bounded census, not a theorem on all length-23 decompositions.

Replay on the [public archive](https://codeload.github.com/dronperminov/rank23_3x3_dataset/tar.gz/refs/heads/master), our downloaded SHA-256 `9c4f3f5b134fa1a9da87bfcc139456e67f722ea392afbe061ef0d57330b435a9`. In this archive W is stored in the trace convention: the index order for its matrix is \(k,i\), not \(i,k\).

```python
from collections import Counter
from itertools import product
import json, tarfile, sys

def rank_one(A):
    r,c = divmod(next(i for i,x in enumerate(A) if x),3)
    return all(A[3*i+j] == A[3*i+c]*A[3*r+j]*A[3*r+c]
               for i,j in product(range(3),repeat=2))

def cyclic_support(i,j,k):
    return i%3==j//3 and j%3==k//3 and k%3==i//3

rank11, cover, n = Counter(), Counter(), 0
with tarfile.open(sys.argv[1], 'r|gz') as tf:
    for f in tf:
        if not f.name.endswith('_ZT.json'): continue
        d = json.load(tf.extractfile(f))
        S = list(zip(d['u'], d['v'], d['w']))
        n += 1
        for X,Y,Z in S:
            if all(rank_one(A) for A in (X,Y,Z)):
                rank11[sum(X[3*i+j]*Y[3*j+k]*Z[3*k+i]
                           for i,j,k in product(range(3),repeat=3))] += 1
            ix = [tuple(i for i,x in enumerate(A) if x) for A in (X,Y,Z)]
            if all(len(w)==1 for w in ix):
                i,j,k = (w[0] for w in ix)
                if cyclic_support(i,j,k):
                    cover[sum(bool(A[i] and B[j] and C[k]) for A,B,C in S)] += 1
assert n == 21585 and rank11 == {1:185415, 0:28, 2:5} and cover == {1:1573}
```

## A simpler but directly mergeable length-24 witness

The public Perminov dataset above contains the ternary length-23 seed ending in filename 3x3x3_m23_326d703fcd15d9d72a4719ac3b846c4457ded007_ZT.json (plain-text and Maple files have the same stem). In 1-based term 13, absorb equivalent factor signs to write that simple tensor as
\[
 a_{33}\otimes(b_{11}-b_{12}+b_{13}+b_{21}-b_{22}-b_{33})\otimes(-C_{32}).
\]
Let \(v=b_{11}-b_{12}+b_{13}+b_{21}-b_{22}-b_{33}\). Replace this one term by
\[
 a_{33}\otimes(v-b_{32})\otimes(-C_{32})
 \;-\; a_{33}\otimes b_{32}\otimes C_{32}.
\]
They sum to precisely the original term and both are ternary. The last tensor is \(-E_{(33,32,32)}\), on the support. Exact expansion of the 24 tensors against all 729 coefficients and pairwise distinctness/no opposite pairs was checked. The two replacement terms do share two factors and can merge directly; this example uses a splitting, not a clean nonmergeable counterexample like the length-25 construction. No length-23 negative scheme found.
