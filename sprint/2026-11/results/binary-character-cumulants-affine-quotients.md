# Joint cumulants of binary characters via cycle spaces and affine quotients

**Primary:** R S, [MO220054, “Joint cumulants of Z₂ⁿ characters”](https://mathoverflow.net/questions/220054/joint-cumulants-of-z-2n-characters), 2015. The question notes that a joint moment is the indicator of zero XOR among its character vectors, and asks for a similarly simple characterization of all joint cumulants. Vectors/arguments may repeat; the positions remain indexed.

**Result.** A nonzero total XOR forces zero cumulant. At zero total XOR, there are two exact compressed characterizations: a Möbius invariant of a rooted cycle-subset poset, computable in time \(4^{d-1}\operatorname{poly}(n,k)\) for nullity \(d=k-\operatorname{rank}(c_i)\), and a root-free affine quotient sum depending only on the simple set of dual evaluation columns. The cumulant is odd precisely for a binary circuit (and then equals 1). Connectedness of the vector matroid does **not** suffice for nonvanishing even at zero total XOR: the ten distinct edge characters of \(K_5\) give a simple connected cancellation. This is the smallest size of a connected, zero-total-XOR cumulant cancellation, using the finite replay for minimality.

**Priority.** Parent live-checked the official Stack Exchange API: zero answers and two comments just discussing reduction of joint moments to one character. Exact public ID/title, Left To Solve, and searches for binary/Walsh/character cumulants, cycle-space Möbius functions and affine quotients found no matching answer. The standard moment–cumulant relation is prior (and proved in one line below), not claimed here. Standard circuit-partition/Martin polynomials distinguish transition systems or decompositions into individual circuits, not blocks that may be arbitrary even subgraphs, nor the dual quotient characterization. This priority screen is bounded.

## 1. Cumulants and the rooted Möbius formula

Write \(c_1,\ldots,c_k\in\mathbb F_2^n\), \(k\ge1\), and \(Y_i=(-1)^{\langle X,c_i\rangle}\) for uniform \(X\in\mathbb F_2^n\). For \(S\subseteq[k]\) put \(m(S)=E\prod_{i\in S}Y_i=1_{\oplus_{i\in S}c_i=0}\), \(m(\varnothing)=1\). Write \(\kappa(S)\) for the joint cumulant of the variables indexed by S when S is nonempty. The coefficient of \(\prod_{i\in S}t_i\) in \(\log E\exp(\sum_i t_iY_i)\), using the log series, is the standard identity
\[
\kappa(S)=\sum_{\pi\vdash S}(-1)^{|\pi|-1}(|\pi|-1)!\prod_{B\in\pi}m(B).
\tag{1}
\]
Indeed a given unordered partition into j blocks occurs j! times in the jth power in the log series, divided by j. Non-squarefree terms of the exponential cannot contribute to the target squarefree monomial. All contributing partitions have total XOR zero. Thus if the total XOR is nonzero the answer is zero; assume henceforth \([k]\) itself has zero XOR.

The cycle code is
\[
{\cal C}=\{\mathbf1_S : \oplus_{i\in S}c_i=0\}\le\mathbb F_2^k,
\]
also written as the collection of its supports S. Its dimension is \(d=k-\operatorname{rank}_{\mathbb F_2}(c_1,\ldots,c_k)\), and it contains \(\mathbf1_{[k]}\). Fix a root index \(i_0\), and let \(Q\) be the poset of cycle supports \(S\in{\cal C}\) **not** containing \(i_0\), ordered by inclusion, with its existing bottom \(\varnothing\). Adjoin a fresh top \(\widehat1\), even if there was already a largest element. The desired cumulant is
\[
\boxed{\ \kappa([k])=-\mu_{Q\cup\{\widehat1\}}(\varnothing,\widehat1)
   =\sum_{S\in Q}\mu_Q(\varnothing,S).\ }\tag{2}
\]

To prove it, the inverse moment–cumulant relation \(m(A)=\sum_{\pi\vdash A}\prod_{B\in\pi}\kappa(B)\) follows by exponentiating the generating series. Group terms by the block B containing \(i_0\). For every cycle A containing \(i_0\),
\[
1=m(A)=\sum_{\substack{B\subseteq A\\i_0\in B}}\kappa(B)m(A\setminus B)
=\sum_{\substack{B\subseteq A\\B\in{\cal C},\ i_0\in B}}\kappa(B).
\]
The final equality holds because A has zero XOR, so the complement is a cycle exactly when B is, and noncycles have zero cumulant. On the poset of cycles containing the root with a fresh bottom \(\widehat0\), the relation is precisely \(\kappa(B)=-\mu(\widehat0,B)\), since the sum of lower Möbius values including \(\mu(\widehat0,\widehat0)=1\) vanishes. Complementation within \([k]\) reverses this poset to \(Q\cup\{\widehat1\}\) and preserves corresponding Möbius values. This proves (2) and independence of root choice.

There are \(2^{d-1}\) elements of Q because exclusion of the root imposes a nonzero linear functional on the code (the full cycle contains it). Find a kernel basis by Gaussian elimination, enumerate this \((d-1)\)-dimensional subcode, sort supports by size, set \(\mu(\varnothing,\varnothing)=1\), and at each other support subtract the sum over all strictly smaller included supports. This is at most \(4^{d-1}\operatorname{poly}(n,k)\) bit operations. For example, bounds on the Möbius value via signed chain counts give polynomial bit lengths: chains are at most k+1 long, each entry of a chain has at most \(2^{d-1}\) possibilities.

## 2. Root-free affine quotient characterization

Choose a basis \(\mathbf1,u_1,\ldots,u_{d-1}\) of the code, and associate to index i the point
\(p_i=(u_1(i),\ldots,u_{d-1}(i))\) of \(V=\mathbb F_2^{d-1}\). Put \(P=\{p_i:i\in[k]\}\) as a set, ignoring multiplicities. Code words are evaluations of all affine binary forms on P. The set P affinely spans \(V\): otherwise a nonzero affine form would vanish on every column, contradicting the basis. Changing the chosen basis (still starting with \(\mathbf1\)) only changes P by an affine automorphism. Translating \(p_{i_0}\) to 0 makes Q the support-poset of linear forms evaluated on P, so (2) also computes directly from this class of hyperplane traces.

For each linear subspace \(L\le V\), let \(\pi_L:V\to V/L\) be the quotient map. The root-free formula is
\[
\boxed{\ \kappa([k])=
 \sum_{\substack{L\le V\\|\pi_L(P)|=\operatorname{codim}L+1}}
        (-1)^{\operatorname{codim}L}(\operatorname{codim}L)!.\ }\tag{3}
\]
In fact, compatible partitions in (1) into j nonempty zero-sum blocks correspond bijectively to these qualifying subspaces of codimension \(j-1\). To see it, choose j−1 blocks and order them, dropping the last. Their indicators are affine forms on V and determine an affine map from V into \(\mathbb F_2^{j-1}\): it sends the drop-block to 0 and the others to distinct coordinate vectors. All j labels occur, so the map is onto and its linear-part kernel L has codimension \(j-1\). Its fibers on P are exactly the blocks; duplicate points always receive the same label. This kernel does not depend on the dropped block, since the sum of all block forms is the constant 1, nor on their order. Conversely, if a quotient of dimension j−1 has exactly j image points of P, those points affinely span by surjectivity of the quotient and are therefore an affine basis. Each singleton indicator on that affine basis extends uniquely to an affine form on the quotient. Thus the j inverse-image blocks are each cycle supports, and the map just constructed from them has kernel L. This recovers L and proves bijectivity and (3).

In particular multiplicities of the *dual points* \(p_i\) can be discarded, while multiplicities of the original vectors \(c_i\) generally cannot. Formula (3) also gives the linear coefficient in the polynomial \(\sum_{L\,\text{qualifying}} (q)_{\downarrow\,\operatorname{codim}L+1}\), counting index colorings by q labeled colors with each nonempty color class of XOR zero. Here \((q)_{\downarrow r}=q(q-1)\cdots(q-r+1)\).

## 3. Immediate consequences and a connected cancellation

From (3), the terms at codimension 0 and 1 are respectively 1 and \(-(2^{d-1}-1)\), since every nonzero functional of the spanning P takes both values. All higher terms have even coefficient, so at zero total XOR
\[
\kappa([k])\equiv 2^{d-1}\pmod2.
\]
The only odd case is \(d=1\), when the full set is a minimal nonempty dependency (a circuit, allowing the one-element loop) and \(\kappa=1\). The exact small-nullity formulas are:

| Nullity d | Possible distinct dual-point count \(|P|\) and cumulant |
|---|---|
| 1 | 1 point: 1 |
| 2 | 2 points: 0 |
| 3 | 3 points: 0; 4 points: −2 |
| 4 | 4 or 5 points: 0; 6 points: −4; 7 or 8 points: −6 |

For d≤3 this follows by the codimension 0 and 1 terms and noting the zero subspace qualifies only for the smallest spanning size. For d=4 the count of codimension-2 qualifying lines can be read from pairs in P with that line's nonzero direction. For 4 points the affine basis has six distinct difference-pair directions; each collapses exactly once and qualifies, and the zero subspace also contributes −6. For 5 points the complement has size 3; for each direction the number of complete P-pairs is \(1+\) the number of complete complement pairs, so exactly its three pair directions give three image points. For 6 points the complement has size 2 and only their difference line qualifies. For 7 or 8 no line can leave only three quotient points. This gives the table.

A disconnected represented matroid at order k≥2 has zero cumulant: one can partition the vectors into blocks with direct-sum spans, so the corresponding character groups are independent under uniform X, and the log of their joint moment-generating function splits. But even with the necessary total XOR zero, connectedness is not sufficient:

* Index \(K_5\)'s ten edges by \(c_{ij}=e_i+e_j\in\mathbb F_2^5\), equivalently use \(Y_{ij}=A_iA_j\) for five independent fair signs \(A_i\). The vectors are distinct and the graphic binary matroid is connected, since adjacent edges are in triangles and adjacency connects all edges. The rank is 4 (the incidence columns span the even-weight subspace; four star-edge columns are independent), hence d=6. All K5 degrees are even, so the total XOR is zero.
* Zero-sum edge blocks are even-degree edge subsets. There are 31 two-block partitions, as each is an unordered pair of complementary nonempty cycles from the \(2^6\) codewords. A partition into 3 blocks has sizes \(3,3,4\) since nonempty even-degree subgraphs in this simple graph require at least 3 edges. The two 3-edge blocks are triangles, and the 4-edge complement is automatically even. Each triangle has 3 edge-disjoint triangles (take the two unused vertices and any one of the original three), so there are \(10\cdot3/2=15\) three-block partitions. Four blocks are impossible. Thus \(\kappa=1-31+2\cdot15=0\).
* A separate elementary repeated-vector witness is \(A,A,B,B,C,C,D,DAB,DAC,DBC\), with four independent fair signs. Partition the four D-containing indexed variables either into one block (then the remaining pairs of duplicates are whole atoms and the four-atom partition counts are \(1,7,6,1\)), or into two D-pairs. There are 3 pairings, 4 ways to assign one copy of each of two required types to each D-pair, and the remaining duplicated type must stay together, either with one block or as a separate block. Thus the complete counts are \(1,31,18,1\), giving zero. Its connectedness follows from the two-circuits of copies and the circuits \(\{D,DAB,A,B\}\), \(\{D,DAC,A,C\}\), and \(\{D,DBC,B,C\}\).

**Minimality of 10 in the connected zero-total-XOR case, with finite computation.** General binary vector matroid components are the components of the graph joining two indices when they share a minimal nonempty cycle. This follows without deeper theory: every nonempty cycle splits into disjoint minimal cycles by peeling; if no circuit crosses a partition the span intersection is zero (a common vector gives a dependency meeting both sides, then its disjoint circuit split shows the two contributions vanish). Conversely an independent span split prevents a crossing circuit. If dual points are repeated, each codeword support is the union of whole fibers of the repeated point. Minimal nonempty supports correspond exactly between the distinct-point model and the indexed model. Every index belongs to a minimal circuit, since the all-ones codeword contains it and can be split into minimal circuits. Thus connectivity is unchanged by discarding duplicate dual points: each fiber is internally connected via a circuit containing it, and circuits across fibers are exactly the same incidence pattern after contraction to one representative.

For \(d\le5\), translate one dual point to 0 and enumerate all spanning subsets containing 0 in \(V=\mathbb F_2^{d-1}\) of dimension at most 4, plus compute both formulas (2), (3). The exact replay below checks 31,330 such configurations (23,868 with connected matroid) and no connected zero. For \(k\le9,d\ge6\), rank is at most 3. A connected matroid of at least two indices has no zero columns (a zero is a singleton loop component). Rank zero likewise cannot be connected at these orders. Enumerate sorted nonzero column multisets in \(\mathbb F_2^r\) for \(1\le r\le k-6\), filter exact rank r and total XOR zero, and run (2) and the circuit connectivity test. There are 548 filtered cases, again with no connected zero. This covers all orders below 10. The K5 witness and both general formulas are analytic and independent of the finite minimality replay.

## 4. Exact replay

```python
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import factorial

def xor_sum(xs):
    ans=0
    for x in xs: ans ^= x
    return ans

def matroid_rank(cols):
    piv={}
    for v in cols:
        while v:
            i=v.bit_length()-1
            if i in piv: v ^= piv[i]
            else:
                piv[i]=v
                break
    return len(piv)

def code(cols):
    z=[0]
    for c in cols: z += [u^c for u in z]
    return tuple(i for i,u in enumerate(z) if u==0)

def mu_kappa(cycles,root=0):
    C0=sorted((m for m in cycles if not(m>>root&1)),key=int.bit_count)
    mu={}
    for b in C0:
        mu[b]=1 if b==0 else -sum(v for a,v in mu.items() if a&b==a)
    return sum(mu.values())

def part_numbers(cycles,n):
    @lru_cache(None)
    def go(m):
        if not m: return Counter({0:1})
        anchor=m&-m
        out=Counter()
        for b in cycles:
            if b&anchor and b&m==b:
                for j,v in go(m^b).items(): out[j+1]+=v
        return out
    return go((1<<n)-1)

def connected(cycles,n):
    minimal=[]
    for u in sorted(cycles,key=int.bit_count):
        if u and not any(v&u==v for v in minimal): minimal.append(u)
    old=0
    reach=1
    while old!=reach:
        old=reach
        for u in minimal:
            if u&reach: reach |= u
    return reach==(1<<n)-1

def dual_cycles(P,r):
    lin=[sum(((a&x).bit_count()%2)<<j for j,x in enumerate(P))
         for a in range(1<<r)]
    if len(lin)!=len(set(lin)): return
    all_bits=(1<<len(P))-1
    return lin+[u^all_bits for u in lin]

def all_spaces(r):
    spaces={frozenset({0})}
    for v in range(1,1<<r):
        spaces |= {S|frozenset(v^u for u in S) for S in spaces}
    return sorted(spaces,key=lambda S:(len(S),tuple(sorted(S))))

def quotient_data(r):
    return [(r-(len(S).bit_length()-1),tuple(min(v^u for u in S)
                 for v in range(1<<r))) for S in all_spaces(r)]

def quotient_kappa(P,data):
    ans=0
    for codim,labels in data:
        if len({labels[p] for p in P})==codim+1:
            ans+=(-1)**codim*factorial(codim)
    return ans

if __name__=='__main__':
    count=cn=0
    for r in range(5):
        data=quotient_data(r)
        local=Counter()
        for bits in range(1<<((1<<r)-1)):
            P=[0]+[i+1 for i in range((1<<r)-1) if bits>>i&1]
            C=dual_cycles(P,r)
            if C is None: continue
            count+=1
            value=mu_kappa(C)
            assert value==quotient_kappa(P,data)
            if connected(C,len(P)):
                assert value!=0
                cn+=1
                local[value]+=1
            if r<=3:
                expected=({1:1},{2:0},{3:0,4:-2},
                          {4:0,5:0,6:-4,7:-6,8:-6})[r][len(P)]
                assert value==expected
        print('affine dimension',r,'connected values',dict(sorted(local.items())))
    print('affine instances:',count,'connected:',cn)
    checked=0
    for k in range(7,10):
        for r in range(1,k-5):
            for cols in combinations_with_replacement(range(1,1<<r),k):
                if xor_sum(cols) or matroid_rank(cols)!=r: continue
                C=code(cols)
                if connected(C,k): assert mu_kappa(C)!=0
                checked+=1
    print('higher-nullity, below ten inputs:',checked)
    for cols,ps in [
        (tuple((1<<i)^(1<<j) for i,j in combinations(range(5),2)),{1:1,2:31,3:15}),
        ((1,1,2,2,4,4,8,11,13,14),{1:1,2:31,3:18,4:1})]:
        C=code(cols)
        assert connected(C,len(cols)) and xor_sum(cols)==0 and mu_kappa(C)==0
        assert part_numbers(C,len(cols))==ps
        print('exact witness block counts:',ps)
```

Replay passed; all numerical counts in §3 are exact.
