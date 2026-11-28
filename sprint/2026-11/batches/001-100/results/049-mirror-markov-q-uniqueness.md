# Recovering a mirror Markov node from its q-polynomial

**Primary source:** [original statement](https://arxiv.org/html/2602.14802#S6).

**Scope:** Conj. 6.3: maximum-degree polynomial distinguishes the source tree nodes; label recovery from degree and a 3-adic valuation.

**Replay:** [049-proof-block-1.py](../replay/049-proof-block-1.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**Complete proof.** [Bittmann–Jouteur–Kantarcı Oğuz–Molander–Yıldırım, A mirror deformation of Markov numbers, arXiv:2602.14802, §6, Conjecture 6.3](https://arxiv.org/html/2602.14802#S6) states that two distinct triples in the source's mirror Markov tree cannot have the same maximum-degree polynomial. For a non-root maximum polynomial p, we recover its Farey-vector label (a,b) as
    a=deg(p)+1,   b=1+v₃(p(0)·lc(p)).
This is stronger than comparing the whole polynomials. It also proves the corresponding injectivity for the largest symmetric Laurent polynomial of the source's squared tree.

## 1. The source tree and degree

Use the canonical source initial segment in Fig. 7: the first two triples are (1,1,1), (1,1,1+q), followed by the binary subtree whose seed is (1,1+q,1+2q+2q²), specializing to (1,2,5). We count these as distinct triples, not as arbitrary permutations of entries or alternative choices of their mirror forms.

In the binary subtree assign the vector labels (1,0), (2,1), (3,1) to the seed entries in order. At a node with labels (U,V,W=U+V), its left child retains U,W and assigns U+W to its new maximum, and its right child retains V,W and assigns V+W. This is just an auxiliary labeling of the two genuine source mutations; it needs no classical numerical Markov uniqueness hypothesis.

For any source polynomial p write D_p=deg p, C_p=p(0), L_p=lc(p), H_p=C_pL_p, and P=p(q)p(q⁻¹). Then whenever C_p,L_p>0, P has exponents from −D_p to D_p with coefficient H_p at both extremes. For a mutation from a source triple, let c be its largest entry, u the other retained one, and v the mutated entry. Source Definitions 4.1–4.2 give
    new · tilde(v) = q^{D_c}(P_c+q^σ P_u),   σ∈{+1,−1},
where tilde(v)=q^{D_v}v(q⁻¹). The polynomialness of the quotient is source Theorem 4.4. We only need positivity of the extreme coefficients, not prior conjecture 6.2.

Inductively the polynomial at (a,b) has degree a−1 and positive constant and leading coefficients. The seed is immediate. At the inductive step, D_c=D_u+D_v+1 because the largest vector is a sum of the other two, so D_c−D_u=D_v+1≥1. Consequently both extremes of q^σ P_u lie within those of P_c. Either the latter strictly supplies the coefficient or a positive term is added at a tie; there is no cancellation. After multiplying by q^{D_c}, the numerator has minimum exponent 0 and degree 2D_c with positive extreme coefficients. Dividing by tilde(v), whose extremes are L_v,C_v, gives positive extremes and degree 2D_c−D_v. The new vector is 2W−V_v, where V_v is the mutated label, and its first coordinate is therefore 2(D_c+1)−(D_v+1). This proves the degree formula and that the new entry strictly has the largest degree at every child.

## 2. The 3-adic coordinate

The same calculation gives exactly
    H_new = H_c²/H_v                         if D_v≥1,
    H_new = H_c(H_c+H_u)/H_v                 if D_v=0.
Indeed the former has strict domination of the perturbation at both ends. In the latter, D_c−D_u=1, so q^σ P_u ties exactly one of the two extreme positions, regardless of the sign, and adds H_u to just that coefficient.

There is only one degree-zero label in the subtree, (1,0), with polynomial 1. It can survive only along the successive left edges from the seed. Their maximum labels are (a,1) for all a≥3 and the preceding entries are (a−1,1). On this spine the extreme products are
    H_{(a,1)}=2^{a−2}       (a≥2).
The a=2 and a=3 values are 1 and 2 from the seed; subsequent steps use the strict formula with the adjacent preceding value, which gives the stated geometric progression. Thus every tie beyond the seed is a right move off the spine. It mutates (1,0) and retains (a,1),(a−1,1). Its extreme product is
    2^{a−2}(2^{a−2}+2^{a−3})=3·2^{2a−5},
and its new label has second coordinate 2, so v₃(H_new)=2−1.

All other moves are strict, and if the second coordinates of the maximal and mutated labels are b_c,b_v respectively, the new one is b_new=2b_c−b_v. For every label with b≥1 we now inductively have
    v₃(H_new)=2v₃(H_c)−v₃(H_v)
             =2(b_c−1)−(b_v−1)=b_new−1.
The seed entries with b=1 have products 1,2 and hence start the induction. The degree-zero entry is used only in the tie case, which was handled separately. This proves the formula.

## 3. Why the label identifies the actual node

The seed's two smaller vectors span different rays. At each node its largest vector is the sum of two bounding rays and lies strictly in the interior of the corresponding angular cone. The two children replace the cone by the two subcones on either side of this intermediate ray. Their interiors are disjoint, and the parent maximum ray is on their boundaries. Thus if two paths first diverge, their maximum rays differ; if one path is an ancestor of the other, its maximum ray is on a boundary and cannot be the descendant's interior ray. This proves that a maximal label identifies the node. Equivalently the label is recovered by ordinary mediant descent in this cone; no statement about classical uniqueness of equal numerical specializations is used.

The initial all-one triple has maximum polynomial of degree zero, and the (1,1,2) triple has maximum of degree one, both distinct from the binary subtree whose maximum degrees are at least two. Therefore the proof covers the full tree. Further, the largest P_c in the squared tree has highest exponent D_c and leading coefficient H_c, giving the same recovery from the symmetric Laurent coefficient alone.

## Independent replay and source status

The dependency-free code below performs exact polynomial convolution and long division using the full signed source rule; it does not use the extremal recurrence to construct any polynomials. It checks the decoding at all tested descendants. Running with argument 9 gives 1,023 genuine mirror nodes and maximum degree 232, with every check passing. This audit is supplementary to the all-depth proof.

At the time of checking, [the exact MathDB record 373162](https://mathdb.com/p/373162/q-deformed-uniqueness-conjecture-for-mirror-markov-triples) showed **Solutions 0** and “No solutions have been posted yet.” Direct searches for the exact conjecture and for an extreme-coefficient/valuation proof found the source and mirrors, not an exact prior resolution. [Labbé–Lapointe–Steiner, *A q-analog of the Markoff injectivity conjecture holds*](https://doi.org/10.5802/alco.322) is a related but different deformation, namely their q-matrix products on Christoffel words; it does not settle this mirror-polynomial statement. This is a focused screening, not a novelty guarantee.

```python
#!/usr/bin/env python3
"""Exact mirror-tree replay independent of the extremal recurrence."""
from sys import argv
depth=int(argv[1]) if len(argv)>1 else 8
def conv(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
def quotient(a,b):
    a=a.copy(); c=[0]*(len(a)-len(b)+1)
    for k in range(len(c)-1,-1,-1):
        c[k],r=divmod(a[k+len(b)-1],b[-1])
        assert r==0
        for i,u in enumerate(b):a[k+i]-=c[k]*u
    assert not any(a)
    return tuple(c)
def exchange(retained,old_max,mutated,sign):
    N=conv(old_max,old_max[::-1])
    shift=len(old_max)-len(retained)+sign
    for i,c in enumerate(conv(retained,retained[::-1])):N[shift+i]+=c
    return quotient(N,mutated[::-1])
def plus(u,v):return tuple(a+b for a,b in zip(u,v))
def val3(h):
    assert h>0
    n=0
    while h%3==0:h//=3;n+=1
    return n
def check(poly,w):
    assert (len(poly),val3(poly[0]*poly[-1])+1)==w,(poly,w)
seen=set();maxdeg=0
def main(U,V,W,u,v,w,sd,d):
    global maxdeg
    check(w,W);assert W not in seen
    seen.add(W);maxdeg=max(maxdeg,len(w)-1)
    if d:
        main(U,W,plus(U,W),u,w,exchange(u,w,v,sd),sd,d-1)
        main(V,W,plus(V,W),v,w,exchange(v,w,u,-sd),-sd,d-1)
main((1,0),(2,1),(3,1),(1,),(1,1),(1,2,2),1,depth)
print(len(seen),'exact mirror nodes; maximum degree',maxdeg)

```
