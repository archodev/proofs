# Collapsibility of nonempty ample prism complexes

**Primary source:** [original statement](https://arxiv.org/html/2607.04014v1#S9).

**Scope:** Conj. 15: the source prism complex of every nonempty ample set collapses without subdivision to every prescribed vertex.

**Replay:** [030-proof-block-1.py](../replay/030-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

Source: Victor Chepoi and Matthew Maat, [Ample sets in Cartesian products, arXiv:2607.04014v1 §9](https://arxiv.org/html/2607.04014v1#S9), Conjecture 15; use Theorem 8 on restrictions and Lemma 20 on weak projections. The binary model for the proof is [Chalopin, Chepoi, Moran and Warmuth, Unlabeled sample compression schemes and corner peelings for ample and maximum classes, Proposition 4.12](https://mwarmuth.bitbucket.io/pubs/J71.pdf), which lifts elementary collapses through deletion of a binary coordinate. The key new case here is that the contraction of two symbols within a larger factor permits a unique fiber below a triple fiber. Focused searches did not find the exact generalized proof elsewhere; no priority claim.

**Theorem.** For every nonempty ample set S in a finite Cartesian product U of finite nonempty factors, its specific prism complex in Definition 21 collapses, without subdivision, to any prescribed vertex `v∈S`. This proves the nondegenerate reading of Conjecture 15 and gives a stronger rooted conclusion. The authors phrase collapsibility as reduction to a point, so “ample” must be interpreted as nonempty for their assertion (as also tacitly needed in their contractibility Theorem 14); if the shattering implication admits the empty set vacuously, then it is the sole literal degenerate exception. An empty complex cannot collapse to a point.

## 1. Projection has exactly the necessary cell fibers

A nonempty box is a product of nonempty subsets of all coordinates. The cells of the prism complex K(S) are exactly the boxes included in S; their face relation is coordinatewise inclusion, and their dimensions are the sum of `|B_i|−1`. We use elementary collapses of pairs (P,Q) where P has exactly one proper coface Q currently present (in particular P is a codimension-one face of Q). This implies the free-face formulation in the source.

Choose two distinct symbols a,b of one factor and identify them to a new symbol c, with all other factors and symbols unchanged; let π be the coordinatewise map onto the smaller product U'. Put S'=π(S). This is the weak projection under an elementary minor and is ample by source Lemma 20. Directly, for any coordinatewise partition shattered by S' in U', its pullback is shattered by S in U, and a representative product in S projects to a representative product in S'. Also, by source Theorem 8, for every box V⊂U the restriction S∩V is ample in V.

Every cell of K(S) projects to a nonempty box of K(S'), and cell projection is order preserving. For a box Q in K(S'), describe all cells with projected box exactly Q.

* If Q does not use c in the altered coordinate, there is a single possible preimage box Q₀; it lies in S, since all Q vertices have unique preimages.
* If Q uses c, let V=π^(−1)(Q), itself a box. Its coordinatewise partition which merges a,b and otherwise uses singleton blocks is shattered by S∩V, because each vertex of Q has an S-preimage in V. By ampleness of the restriction, a copy of that quotient lies in S∩V. It chooses uniformly either a or b for c; all other symbols are forced. Thus at least one of the two single-symbol lifts Q_a or Q_b is a cell. If both are cells, their union Q_ab is a box and also a cell, giving precisely three lifts. If only one is a cell, it is the unique lift. There are no other preimages because only the altered coordinate has a nonsingleton fiber.

The single-symbol lifts have dimension dim(Q). When it exists, Q_ab has dimension dim(Q)+1 and both single-symbol lifts as facets. This applies even if the altered coordinate contains unmerged symbols in addition to c: in that event the two facets need not be disjoint.

## 2. Every quotient elementary collapse lifts

Let L' be any current subcomplex of K(S') and L its full *cell* preimage in K(S). This is a subcomplex because projection is order preserving. Suppose (P,Q) is an elementary collapse in L', i.e. Q is the unique proper coface of P there. In particular Q has no proper coface, and every coface in L of any lift of P must project to P or Q. Every coface of any lift of Q must project to Q. We will collapse L onto the full preimage of the result of removing P,Q. All the arguments below concern only these two fibers, because the preceding observation excludes any other interfering coface. Subscripts a,b,ab denote the relevant lifts; a unique lift can also be denoted by subscript 0.

1. **One lift over each.** The unique lift of Q has the unique lift of P as a facet, by restricting its representative coordinate choice. Delete `(P₀,Q₀)`.
2. **Three over P, one over Q.** Then both base boxes use c. Say the unique lift of Q is Q_a, containing P_a but not P_b. First delete `(P_b,P_ab)`; P_ab is the only proper coface of P_b. Then delete `(P_a,Q_a)`.
3. **Three over each.** Both base boxes use c. The only proper coface of P_ab is Q_ab. Delete `(P_ab,Q_ab)` first, then `(P_a,Q_a)` and `(P_b,Q_b)`. No cross-label face containment occurs.
4. **One over P, three over Q.** This is the nonbinary case absent in the binary-coordinate-deletion proof. P cannot use c, because both lifts of Q would then restrict to both lifts of P. Thus Q is obtained from P by adding exactly the symbol c in the altered coordinate (P is a facet of Q). The unique P₀ is a common facet of Q_a and Q_b. First delete `(Q_b,Q_ab)`, because Q_b has only that proper coface. Then delete `(P₀,Q_a)`, now that the other two cofaces have been removed.

Each deletion listed removes a free face and its unique proper coface, and these pairs remove precisely the full fibers over P,Q. In particular after each simulated quotient step the complete-preimage invariant holds.

## 3. Induction and the terminal fiber

Induct on the sum of the sizes of the factor sets. If all factors are singletons, nonempty S is a singleton. Otherwise merge any pair a,b in a nonsingleton factor as above. In the smaller product the ample nonempty S' has a prism complex collapsing to π(v) by induction. Apply the lifting rule for every step. Initially all of K(S) is the full cell preimage of K(S'); afterwards only the cell fiber over the vertex π(v) remains. It is either a single vertex (necessarily v) or the two vertices v,v' and their joining edge. In the latter case delete v' paired with the edge to leave v. This completes the proof.

The argument does not assume that an amalgam of collapsible complexes is collapsible, nor does it assume a corner peeling or any triangulation. It directly exhibits elementary cell collapses in the original prism complex.

## Redundant exact replay

The proof above is not computational. The following audit enumerated every nonempty ample set and every designated root in formats (3,3), (3,2,2), and (4,3), using the original shattering definition. It verified every free pair against all remaining cells and rechecked the complete-preimage invariant after each quotient macro move. There were respectively 1,035, 5,736 and 6,396 rooted instances, all passed; the cumulative four macro-case exercise counts are (1,1): 102,868; (1,3): 16,752; (3,3): 35,386; (3,1): 15,181.

```python
from itertools import product
from functools import cache
from collections import Counter
def subs(s):
 return range(1,1<<s)
@cache
def ambient(sizes):
 verts=list(product(*(range(k) for k in sizes)))
 boxes=list(product(*(subs(k) for k in sizes)))
 bm={}
 for b in boxes:
  mask=0
  for j,v in enumerate(verts):
   if all((m>>x)&1 for m,x in zip(b,v)):mask|=1<<j
  bm[b]=mask
 return verts,bm
@cache
def parts(k):
 if k==0:return [()]
 out=[]
 for p in parts(k-1):
  v=1<<(k-1)
  out.append(p+(v,))
  for j,m in enumerate(p):
   out.append(p[:j]+(m|v,)+p[j+1:])
 return out
@cache
def shatterdata(sizes):
 _,bm=ambient(sizes)
 out=[]
 for part in product(*(parts(k) for k in sizes)):
  fs=[bm[x] for x in product(*part)]
  reps=[bm[b] for b in bm if all(all((b[i]&m).bit_count()==1 for m in p) for i,p in enumerate(part))]
  out.append((fs,reps))
 return out
def isample(sizes,S):
 return all(not all(S&f for f in fs) or any(S&r==r for r in rs) for fs,rs in shatterdata(sizes))
def less(a,b):
 return a!=b and all(x&y==x for x,y in zip(a,b))
cov=Counter()
def lift(sizes,S,v):
 vs,bm=ambient(sizes)
 K={b for b,x in bm.items() if S&x==x}
 assert tuple(1<<i for i in v) in K
 if len(K)==1:
  return []
 i=next(i for i,s in enumerate(sizes) if s>=2)
 t=sizes[:i]+(sizes[i]-1,)+sizes[i+1:]
 tv,tbm=ambient(t)
 def pp(v):
  return v[:i]+(max(0,v[i]-1),)+v[i+1:]
 def pb(b):
  return b[:i]+((b[i]>>1)| (b[i]&1),)+b[i+1:]
 S2=0;ind={vv:j for j,vv in enumerate(tv)}
 for j,x in enumerate(vs):
  if (S>>j)&1:S2|=1<<ind[pp(x)]
 moves=lift(t,S2,pp(v))
 P={}
 for b in K:P.setdefault(pb(b),[]).append(b)
 KK={b for b,x in tbm.items() if S2&x==x}
 assert set(P)==KK and all(len(x) in (1,3) for x in P.values())
 ans=[]
 def rm(p,q):
  assert {x for x in K if less(p,x)}=={q}
  assert p in K and q in K
  assert sum(y.bit_count()-x.bit_count() for x,y in zip(p,q))==1
  K.remove(p);K.remove(q);ans.append((p,q))
 def ids(arr):
  return {x[i]&3:x for x in arr}
 for a,b in moves:
  la,lb=P[a],P[b];u=len(la);w=len(lb)
  cov[(u,w)]+=1
  if (u,w)==(1,1):rm(la[0],lb[0])
  elif (u,w)==(3,1):
   A=ids(la);h=lb[0][i]&3
   rm(A[3-h],A[3]);rm(A[h],lb[0])
  elif (u,w)==(3,3):
   A,B=ids(la),ids(lb)
   for h in (3,1,2):rm(A[h],B[h])
  elif (u,w)==(1,3):
   B=ids(lb)
   rm(B[2],B[3]);rm(la[0],B[1])
  KK.remove(a);KK.remove(b)
  assert K=={x for q in KK for x in P[q]}
 goal=tuple(1<<a for a in v)
 if len(K)>1:
  e=next(x for x in K if sum(v.bit_count()-1 for v in x)==1)
  w=next(x for x in K if x not in (e,goal))
  rm(w,e)
 assert K=={goal}
 return ans
for s in [(3,3),(3,2,2),(4,3)]:
 pairs=0
 vv,_=ambient(s)
 for mask in range(1,1<<len(vv)):
  if not isample(s,mask):continue
  for j,v in enumerate(vv):
   if (mask>>j)&1:
    lift(s,mask,v);pairs+=1
 print(s,pairs,dict(cov),flush=True)
```
