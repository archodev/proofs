# A finite-state test for nonzero Fibonacci-sum determinants

**Source:** [Original problem](https://mathoverflow.net/questions/513340/is-the-determinant-of-this-fibonacci-sum-indicator-matrix-always-1-0-or/513804).

**Complete characterization of the second request in Philip Weiss, MO 513340.** Given n≥1, write its canonical Zeckendorf expansion using weights q_0=1, q_1=2, q_{j+2}=q_{j+1}+q_j. Feed its digits, biggest weight first, to the 28-state automaton below. Then det M_n is nonzero exactly when the ending state is accepting. Each digit takes one table lookup. This is an exact all-n classification, not a finite determinant computation. A standalone finite-state regeneration/check follows the proof.

Source and scope: [MO 513340, Philip Weiss](https://mathoverflow.net/questions/513340/is-the-determinant-of-this-fibonacci-sum-indicator-matrix-always-1-0-or/513804), with the support posed as remark 2; [TheoremDB P1](https://theoremdb.org/statements/P1/) records exactly this separate target as open, distinct from the determinant-range problem P2. [Weiss's accepted proof](https://mathoverflow.net/questions/513340/is-the-determinant-of-this-fibonacci-sum-indicator-matrix-always-1-0-or/513804) and [Lean check](https://theoremdb.org/statements/fib-problem-determinant-range/#lean-verification) already give det M_n∈{−1,0,1}. David Speyer's answer on the same thread already gives the ternary edge expansion of the infinite bipartite Fibonacci graph; I use and verify that expansion, then derive and minimize a new Zeckendorf parity automaton. Wolfgang's answer contains numerical support and conjectural block/gap patterns, not a classification. The linked OEIS A276885 applies to Speyer's embedding labels, not this determinant support. Exact phrase, ID, and sequence-prefix searches did not find a full prior characterization beyond these records.

## The 28-state test

Start in state 0. Next state on reading 0 or 1 is in the indicated column. End states 0,1,6 reject, and every other state accepts. Leading zeros and consecutive ones enter the dead state as appropriate (input is the positive canonical expansion, and the language excludes noncanonical inputs). For instance 10001 (9) ends in state 8 and is accepted; 10000 (8) ends in state 6 and is rejected.

| State | 0 | 1 | Accept? |
|---:|---:|---:|:---:|
|0|1|2|no|
|1|1|1|no|
|2|3|1|yes|
|3|4|1|yes|
|4|5|1|yes|
|5|6|7|yes|
|6|1|8|no|
|7|9|1|yes|
|8|10|1|yes|
|9|4|11|yes|
|10|12|1|yes|
|11|13|1|yes|
|12|14|1|yes|
|13|15|16|yes|
|14|17|7|yes|
|15|18|19|yes|
|16|20|1|yes|
|17|17|2|yes|
|18|12|21|yes|
|19|22|1|yes|
|20|23|16|yes|
|21|24|1|yes|
|22|1|21|yes|
|23|22|19|yes|
|24|25|1|yes|
|25|18|26|yes|
|26|27|1|yes|
|27|1|11|yes|

## Proof: each Fibonacci edge owns a recursive two-terminal network

Use vertices r_x,c_y for positive x,y, with an edge of type k between them if x+y=q_k, k≥1. We will retain only vertices of label ≤n. Modulo 2 the determinant equals the parity of the number of perfect matchings, since all signs in the Leibniz expansion agree over F_2. By the previously proved integer determinant range, this parity is 1 if and only if the integer determinant is nonzero.

The infinite graph has a two-ended path as backbone. It starts at the central edge c_1–r_1; moving outward on either side the labels are q_0,q_1,q_2,… with alternating colors. The two copies of any given q_j on opposite sides have opposite colors. Edges on the backbone are the central edge of type 1, and for each k≥2 the two edges with endpoint labels q_{k−2}, q_{k−1}, in its two color orders.

For any edge of type k, endpoints r_x,c_y, attach an ear with new vertices r_{x'},c_{y'}, where x'=x+q_{k+1}, y'=y+q_{k+1}. The three edges of the ear path are r_x–c_{y'}–r_{x'}–c_y, of types k+2,k+3,k+2. Recurse on all three edges, retaining the original edge.

To verify coverage and uniqueness, consider any edge of type k≥2. If x>q_{k−1}, its parent is the edge with labels (x−q_{k−1}, y) of type k−2; if y>q_{k−1} use the reflected rule. These cases cannot overlap, and don't occur for k=2. Otherwise both labels are at least q_{k−2}; if either equals this threshold it is a backbone edge. If both exceed it, the parent has labels (x−q_{k−2},y−q_{k−2}) of type k−3, because q_k−2q_{k−2}=q_{k−3}. This case doesn't occur at k=2 or 3, since positive remaining labels would have sum at most 1. This gives exactly one parent to each nonbackbone edge, decreasing the type, until a backbone edge. Further, a non-Fibonacci label u lies in exactly one open interval (q_{k+1},q_{k+2}) with k≥1. Its parent label of that same color must be u−q_{k+1}, and the other parent label must be q_{k+2}−u. Both are positive. Thus each nonbackbone vertex is added exactly once. The subnetworks of the three children consequently intersect only in their shared path terminals, and different backbone-edge networks intersect only at their common backbone vertices. This follows also by adding ears in increasing order of their parent types: each operation adds two globally new vertices and edges all of whose old endpoints were on its own parent edge.

In a network rooted at an edge whose terminals survive the cutoff, let H be the 2×2 matrix over F_2 whose entry H[a,b] is the parity of the matchings covering all other surviving network vertices, covering the root's row and column terminals exactly when a=1 and b=1 respectively. If both ear vertices are present, let X,Y,Z be the matrices of the child networks on edges (r_x,c_{y'}), (r_{x'},c_{y'}), (r_{x'},c_y), respectively, and J=[[0,1],[1,0]]. Then
\[
C=XJY^\mathsf{T}JZ
\]
counts the path's matchings saturating both intermediate vertices (J forces a shared vertex covered on just one of its two sides). Include the original edge by taking H=C except H[1,1]=C[1,1]+C[0,0]. If neither ear vertex is present, H=I₂, counting empty and root-edge matchings. If only r_{x'} is present, H has sole nonzero entry H[0,1]; if only c_{y'} is present, the sole nonzero entry is H[1,0]. When not both new vertices survive, n<q_{k+2} since every new label is <q_{k+2}, and no deeper ear vertex survives because its added weight is at least q_{k+3}. If a root endpoint is absent at the cutoff, no new internal vertex survives either: a root endpoint is already <q_k<q_{k+1}. This justifies omitting backbone edges outside the finite path consisting of both copies of each q_j≤n.

## Nine-state arithmetic for each type

Let d_j be the digits of n, L its largest digit index, and n_{<k} its lower truncation \(\sum_{j<k}d_jq_j\). For comparing two Zeckendorf words, their most significant differing digit decides the order: the largest nonadjacent sum of weights below q_j is q_j−1, by induction. Since x,y<q_k, their Zeckendorf digits use positions below k. Write s_x=sgn(x−n_{<k}), s_y=sgn(y−n_{<k}), each in {−1,0,1}. We show that for fixed n and type k, the matrix H depends only on this pair; denote it D_k(s_x,s_y).

For an appended more significant digit b versus d, define U(s,b,d)=sgn(b−d) when the digits differ, and s otherwise. We only append higher digits, preserving the previous comparison when equal. The extension from x to x'=x+q_{k+1} appends zero at position k and one at k+1; it is Zeckendorf because there were no digits at k or above. At each coordinate define
\[
s_x^b=U(U(s_x,0,d_k),b,d_{k+1}),\qquad
s_y^b=U(U(s_y,0,d_k),b,d_{k+1}) \quad (b=0,1).
\]
The new row vertex is present iff L≥k+2 or \(s_x^1≤0\), and analogously for the column vertex. For the fully present case, the three child matrices are
\[
X=D_{k+2}(s_x^0,s_y^1),\quad
Y=D_{k+3}\big(U(s_x^1,0,d_{k+2}), U(s_y^1,0,d_{k+2})\big),\quad
Z=D_{k+2}(s_x^1,s_y^0).
\]
The extra zero for Y aligns its comparison to its own type. Thus the previous section computes all nine matrices of D_k from D_{k+2},D_{k+3} and a window of three bits. For k≥L, all matrices are I₂ as no ears survive. Assigning the same formulas to unreachable comparison pairs is harmless. Direct use of these formulas and path multiplication gives O(log n) arithmetic operations, since L=O(log n). This already provides a matrix-free exact classification. It also shows \(D_k(b,a)=D_k(a,b)^\mathsf T\) by symmetry (or substitute and reverse the three child matrices in the recurrence).

## Streaming and exact DFA regeneration

For adjacent backbone labels q_i and q_{i+1}, their edge is type k=i+2. Its matrix E_i along the outward order q_i→q_{i+1} is D_{i+2} using the comparisons s_small and s_big for q_i and q_{i+1}. When that path's first vertex is a column take the transpose of the row-first matrix, which by the symmetry just noted gives the same formula. On reading the digit b=d_i, let b_1=d_{i+1} already read and z denote the OR of the unknown lower suffix d_{i−1}…d_0. The two comparisons to n_{<i+2} are
\[
s_{\rm small}= \begin{cases}-1& b_1=1,\\ U(-z,1,b)&b_1=0,\end{cases}
\qquad
s_{\rm big}=U(-(b\lor z),1,b_1).
\]
Indeed each higher digit decides first, and an exact match at all relevant higher positions compares a zero tail with the remaining digits.

For one outward backbone half the path table is B=E_0JE_1J\cdots JE_{L−1}. Use B=J when L=0; this makes either missing half's final J factor neutral. The two halves are reverses with row/column swapped. With D_c the central-edge table (s_x=s_y=1−d_0 at k=1), the whole graph's parity is the (1,1)-entry (zero-based indices) of \(B^\mathsf TJ D_c J B\). So only the second column v of B matters. Since D_c is symmetric, evaluating this bilinear form over F_2 requires only its diagonal:
\[
\operatorname{accept}=D_c[0,0]v_1+D_c[1,1]v_0.
\]
All operations in these formulas are over F_2.

On scanning high to low, keep the already accumulated column v_z for the two possibilities z=0,1 for whether any remaining digit is 1. Initially both are (1,0), the second column of J. Before processing b=d_i, the previous accumulator for a given new z is \(v_{b\lor z}\). Except at the first digit, replace it by \(E_i Jv_{b\lor z}\); at the first digit there is no q_{L+1} edge and just keep the old column. At the end take z=0. Also keep the three latest D tables, the two latest digits, and how many digits have previously been read clipped to 2 (the condition L≥i+2), so computing the next D table is finite-state. Start with all three D tables equal to the constant I₂ table. On the last digit one computes a dummy D_0 which is not used; use the previous D_1 to form the central table. Check canonical words by rejecting leading zero and successive ones. All this yields a literal deterministic finite automaton, not a template that grows with n.

The exact replay below generates the reachable states by breadth-first search (125), then refines the acceptance partition by the paired successor classes until it stabilizes. The 28 classes are the table above, in first-reachable numbering. Stable refinement is a quotient bisimulation, so the table recognizes the proved language exactly (and the usual DFA refinement also proves minimality for this whole canonical-word language). All implementation arithmetic is integer or F_2. Independently, binary Gaussian rank agreed through n=3000, including the complete old reported prefix; larger direct checks aren't needed for the proof.

## Exact block phenomena

For L≥9 all accepted words of length L+1 begin in one of three prefixes A=100001 (at state 8), B=1000100 (state 4), C=1000101 (state 11). Their exact extrema are:

* A: min q_L+q_{L−5}; max q_L+q_{L−5}+q_{L−8}−1.
* B: min q_L+q_{L−4}+q_{L−9}; max q_L+q_{L−4}+q_{L−7}−1.
* C: min q_L+q_{L−4}+q_{L−6}; max q_L+q_{L−3}−1.

For the minima, A and C allow all-zero suffixes, whereas B takes suffix 001 followed by zeros (the 00 prefix alone is state 6; it cannot take a further 0). For maximal suffixes greedily take the first allowed 1 where possible, after which filling with zeros is always allowed along the greedy route. Specifically after A start with 000 and after B with 0; then the maximal further suffix in A and B is alternating 1010…; after C the maximal further suffix is alternating 0101…. The identity \(q_t+q_{t−2}+\cdots=q_{t+1}-1\) gives the maxima, including the boundary cases claimed. These are Wolfgang's primary gap (between last block of previous level and A), secondary gap (A to B), and tertiary gap (B to C) endpoints, in this q-index convention. Moreover B reaches the exact same state 4 as the shorter prefix 100, so B is precisely q_L plus the entire support in the level [q_{L−4},q_{L−3}), and A's max is q_L plus the previous level's max. This proves the observed four-level replication together with its preceding gap.

The exact mirror between A at level L and C at level L−1 also follows. Write S_a(t) for the values encoded by accepted padded t-bit suffixes from automaton state a. For L≥9, A is its minimum plus S_14(L−8), and the preceding C is its minimum plus S_13(L−8): after A prefix one must read three zeros, while after C prefix one must read one zero. The identity \(S_{14}(t)=q_t-1-S_{13}(t)\) holds for all t≥0. Here is a static recursion certificate: in t≥3 digits the allowable first prefixes 00,010,10 partition [0,q_t−1] into consecutive intervals of lengths \(q_{t−2},q_{t−3},q_{t−2}\). Reflection swaps the low and high and reflects the middle onto itself. So every mirror pair (a,b) requires the three pairs obtained by applying (00,10), (010,010), (10,00) to a,b respectively. From (14,13) the exact closed list is
\[
(14,13),(17,20),(3,22),(9,18),(5,24),(1,1),(13,14),
(10,27),(18,9),(22,3),(20,17),(24,5),(27,10).
\]
Each passes t=0,1,2 by the table (use legal words of those lengths in reversed value order for the second member). This proves the mirror by induction. At the same level B and reflected C instead reduce to comparing states 5 and 14, respectively, on exactly L−7 low digits: both accept an empty suffix and agree whenever the suffix begins with 1 (both transition to state 7) but differ on the leading-zero branch (transitions 6 and 17). This is an exact form of the observed boundary effect; the table specifies every further detail.

## Standalone exact replay

Call main() for the 28-state reproduction and stream/direct-DP consistency tests. The slower independent test direct(n) is ordinary binary integer row rank and was separately called for all 1≤n≤3000.

```python
from itertools import product

# Flattened 2 x 2 matrices in row-major order, over F_2.
I = (1, 0, 0, 1)
J = (0, 1, 1, 0)
S = tuple(product((-1, 0, 1), repeat=2))
def mul(A, B):
    return tuple((A[2*i]*B[j]) ^ (A[2*i+1]*B[2+j])
                 for i in range(2) for j in range(2))
def tr(A):
    return A[0], A[2], A[1], A[3]
def cmp(a,b):
    return (a>b)-(a<b)
def up(c,b,d):
    return cmp(b,d) if b!=d else c

def fib_support(n):
    if n==0:
        return 1
    q=[1,2]
    while q[-1]<=n:
        q.append(q[-1]+q[-2])
    L=len(q)-2
    d=[0]*(L+4)
    z=n
    for k in range(L,-1,-1):
        if q[k]<=z:
            d[k]=1
            z-=q[k]
    assert z==0
    low=[0]*(L+3)
    for k in range(L+2):
        low[k+1]=low[k]+(q[k] if k<=L else 0)*d[k]

    D = [None]*(L+3)
    for k in range(L,L+3):
        D[k]={key:I for key in S}
    for k in range(L-1,0,-1):
        T={}
        for sx,sy in S:
            x0=up(up(sx,0,d[k]),0,d[k+1])
            x1=up(up(sx,0,d[k]),1,d[k+1])
            y0=up(up(sy,0,d[k]),0,d[k+1])
            y1=up(up(sy,0,d[k]),1,d[k+1])
            px=(L>=k+2 or x1<=0)
            py=(L>=k+2 or y1<=0)
            if px and py:
                X=D[k+2][x0,y1]
                Y=D[k+3][up(x1,0,d[k+2]),up(y1,0,d[k+2])]
                Z=D[k+2][x1,y0]
                C=mul(mul(mul(mul(X,J),tr(Y)),J),Z)
                T[sx,sy]=(C[0],C[1],C[2],C[3]^C[0])
            elif px:
                T[sx,sy]=(0,1,0,0)
            elif py:
                T[sx,sy]=(0,0,1,0)
            else:
                T[sx,sy]=I
        D[k]=T
    if D[1] is None:
        D[1]={key:I for key in S}

    # The backbone's left vertices have row-bit j%2 and right vertices
    # have row-bit 1-j%2. Pairs are (Fibonacci index, row-bit).
    path=[(j,j%2) for j in range(L,-1,-1)] + [(j,1-j%2) for j in range(L+1)]
    out=None
    for (j,firstrow),(h,secondrow) in zip(path,path[1:]):
        assert firstrow!=secondrow
        k=1 if j==h==0 else max(j,h)+1
        x,y=(q[j],q[h]) if firstrow else (q[h],q[j])
        block=D[k][cmp(x,low[k]),cmp(y,low[k])]
        if not firstrow:
            block=tr(block)
        out=block if out is None else mul(mul(out,J),block)
    return out[3]

def direct(n):
    f=[1,2]
    while f[-1]<=2*n:
        f.append(sum(f[-2:]))
    basis={}
    for i in range(1,n+1):
        a=sum(1<<(j-i-1) for j in f if 1<=j-i<=n)
        while a:
            k=a.bit_length()
            if k not in basis:
                basis[k]=a
                break
            a^=basis[k]
        if not a:
            return 0
    return 1

from collections import deque
from itertools import product

S=tuple(product((-1,0,1),repeat=2))
UNIF=(I,)*9
def at(D,x,y):
    return D[(x+1)*3+y+1]
def mv(M,v):
    return (M[0]*v[0]^M[1]*v[1], M[2]*v[0]^M[3]*v[1])
def update(D2,D3,b,b1,b2,deep):
    T=[]
    for sx,sy in S:
        x0=up(up(sx,0,b),0,b1)
        x1=up(up(sx,0,b),1,b1)
        y0=up(up(sy,0,b),0,b1)
        y1=up(up(sy,0,b),1,b1)
        px=(deep or x1<=0)
        py=(deep or y1<=0)
        if px and py:
            X=at(D2,x0,y1)
            Y=at(D3,up(x1,0,b2),up(y1,0,b2))
            Z=at(D2,x1,y0)
            C=mul(mul(mul(mul(X,J),tr(Y)),J),Z)
            V=(C[0],C[1],C[2],C[3]^C[0])
        elif px:V=(0,1,0,0)
        elif py:V=(0,0,1,0)
        else:V=I
        T.append(V)
    return tuple(T)
def trans(S,b):
    if S is None:return None
    r,b1,b2,D1,D2,D3,v0,v1=S
    if b and b1 or not b and not r:return None
    nextD=update(D2,D3,b,b1,b2,r>=2)
    V=[]
    for z in (0,1):
        v=(v0,v1)[b or z]
        if r:
            csmall=-1 if b1 else up(-z,1,b)
            cbig=up(-(b or z),1,b1)
            E=at(D2,csmall,cbig)
            v=mv(E,tuple(reversed(v)))
        V.append(v)
    return min(r+1,2),b,b1,nextD,D1,D2,*V
def accept(S):
    if S is None:return 0
    r,b,b1,D0,D1,D2,v0,v1=S
    if not r:return 0
    C=at(D1,1-b,1-b)
    x,y=reversed(v0)
    assert C[1]==C[2]
    return x*C[0]^y*C[3]

START=(0,0,0,UNIF,UNIF,UNIF,(1,0),(1,0))
def zeck(n):
    q=[1,2]
    while q[-1]<=n:q.append(sum(q[-2:]))
    w=''
    for x in q[-2::-1]:
        if x<=n:n-=x;w+='1'
        else:w+='0'
    return w
def try_word(w):
    s=START
    for b in w:s=trans(s,int(b))
    return accept(s)
def main():
    for n in range(1,10001):
        assert try_word(zeck(n))==fib_support(n),(n,zeck(n),try_word(zeck(n)),fib_support(n))
    print('stream matches numeric to 10000',flush=True)
    L=[START];odes={START:0};T=[];A=[]
    for s in L:
        if len(L)>100000:
            print('too many',len(L));return
        to=[]
        for b in (0,1):
            q=trans(s,b)
            if q not in odes:odes[q]=len(L);L.append(q)
            to.append(odes[q])
        T.append(tuple(to));A.append(accept(s))
    print('reachable',len(L))
    Part=A[:]
    while True:
        pd={}
        NewPart=[]
        for i,(x,y) in enumerate(T):
            k=(Part[i],Part[x],Part[y])
            NewPart.append(pd.setdefault(k,len(pd)))
        if NewPart==Part:break
        Part=NewPart
    print('classes',len(pd))
    W={}
    for i,(x,y) in enumerate(T):W[Part[i]]=Part[x],Part[y],bool(A[i])
    for id,(x,y,a) in sorted(W.items()):print(id,x,y,int(a))

if __name__=='__main__':
    main()
```


## Extra reproducible cross-check

The full standalone stream/DP comparison completed for every 1≤n≤10,000, with 125 reachable raw states and 28 quotient classes exactly as in the table. As another internal consistency check, if a_m counts accepted canonical words of length m and x marks one digit, the table gives
\[
\sum_{m\ge 0}a_mx^m
=\frac{x(1-x+x^2-x^3-x^4+2x^5-x^6+x^7-x^9+x^{10})}
{1-2x+2x^2-2x^3+2x^5-2x^6+2x^7-2x^8}.
\]
This is obtained directly by eliminating the dead state, then solving \(G_i=\mathbb 1_{\mathrm{acc}}(i)+x(G_{\delta(i,0)}+G_{\delta(i,1)})\) over the rational-function field (or by the two 27×27 determinant identities from Cramer's rule); no series extrapolation is required. Here G_0 is the displayed generating function; the coefficient for length 0 is zero as required.
