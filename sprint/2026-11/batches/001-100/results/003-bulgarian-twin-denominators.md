# Common denominators for twin Bulgarian solitaire necklaces

**Primary source:** [original statement](https://ajc.maths.uq.edu.au/pdf/93/ajc_v93_p224.pdf).

**Scope:** Conj. 1.1: a common denominator of degree p for every primitive necklace and dual when p≥3; literal p=1,2 exceptions. Only this assertion, not Pham's reduced-denominator degree conjecture.

**Replay:** [003-bulgarian-seam.py](../replay/003-bulgarian-seam.py). Code blocks below are kept with their original proofs; see the proof for dependencies and arguments.

**The degree-|P| common-denominator assertion holds for every primitive necklace of length p≥3.** On its unrestricted literal wording, Harris–Nguyen Conjecture 1.1 has exceptions at p=1 and p=2, already visible in the generating functions printed on the same page. The proof is independent of Pham's numerator/denominator degree bound. No novelty or publication claim.

Primary sources: [Harris–Nguyen, *Bulgarian Solitaire: A new representation for depth generating functions*, Conjecture 1.1, p. 227](https://ajc.maths.uq.edu.au/pdf/93/ajc_v93_p224.pdf); [Pham, *Limiting behavior in growth of Bulgarian solitaire orbits*, §1, §4, §5](https://arxiv.org/html/2208.14496); [Davis, prior length-10 reduced-degree counterexample and direct fixed-prefix derivation](https://itsdavis.com/solved-conjectures/results/pham-denominator-degree/formal_proof/). Davis's result for two particular words does not refute common-denominator duality. The all-periods argument below uses unique renewal levels and reflection of pairs of finite walks.

### 1. Exact unrolled-level description and its relation to H

Write the necklace P as a periodic two-sided sequence of bits b_j (j∈Z), with b_{j+p}=b_j. A cycle phase t for the finite repeat P^k, of length L=pk, has decreasing old piles
[
lambda_i=L-1-i+b_{t+i}quad(0le i<L),
]
omitting zero, and has length L−1+b_{t−1}. This is the recurrent-cycle representation with staircase plus word in Pham's §4–6. For k≥2 the p phases give distinct partitions since their first p positive entries identify their distinct cyclic rotations. Define the fixed unrolled levels
[
u_j=b_j-jquad(jinmathbb Z).
]
They are ordered nonincreasingly as j grows, with successive drops in {0,1,2}, and u_{j+p}=u_j−p. At phase t start from the multiset of levels indexed by j≥t, with previous level u_{t−1}. The rule is: choose any distinct available value v with v≥previous−2, remove one copy of v, and set previous to v. Multiplicity of available values matters, but equal choices themselves are not distinguished.

Here is a direct finite check of that model. In a partition of length M a reverse move chooses a distinct pile size V≥M−1, deletes one such pile, increments all retained piles, and adds V−M+1 ones; the new length is exactly V. Every such move reverses Bulgarian solitaire, and every preimage arises from selecting the size of the new pile made by the forward move. After d reverse moves, a still-present original pile at level u_j has actual size L−1+t+u_j+d. At d=0 the threshold M−1=L−2+b_{t−1} is exactly the level inequality u_j≥u_{t−1}−2. At d≥1, if the last selected original level was w, the current length is its size when selected, namely L−1+t+w+(d−1), so the current inequality again is u_j≥w−2. For exact agreement up to depth r, take L>2r+2. At depth d<r the length is at least L−1−d, falling by at most one per legal reverse move, while created piles have size at most d and all the fictitious original entries at i≥L or the omitted zero would likewise have size at most d. Such piles are strictly below the current threshold L−2−d, so they cannot be chosen and cannot interfere with eligible pile-value identifications. Induction proves exact agreement between the finite and unrolled path counts through depth r.

Let G_t(x) count all finite reverse paths from phase t by length, including empty paths and allowing the reverse cycle edge. At each finite depth, summing reverse path counts over the cycle phases counts partitions which enter the cycle in at most that many moves: forward dynamics are deterministic, so each such partition has exactly one forward path of this prescribed length and exactly one target phase. Taking the difference with the preceding cumulative count gives first-entry levels. By exact fixed-depth agreement above and taking k→∞,
[
H_P(x)=(1-x)sum_{t=0}^{p-1}G_t(x).
]
Formal power series suffice throughout.

### 2. A separating level and the exact factorization

Call e a seam when it occurs once in the two-sided level multiset and when at least one of e−1 and e+1 is absent. A seam exists for primitive p≥3: the word is mixed and not alternating, so it contains cyclic 100 or 110. In 100 use the first zero, at index j and level e=−j; the previous level is e+2 and the next is e−1. In 110 use the second one, at index j and level e=1−j; the previous level is e+1 and the next is e−2. Monotonicity proves uniqueness and the indicated missing neighboring level. Every e−ap for integer a is also a seam.

Two properties follow directly from the step bound. (i) A finite sequence starting above any seam value c cannot first reach a value below c without selecting c, since every available high-to-low jump omitting c would drop by at least three. This statement also holds if the first high value is the previous-level bound rather than selected in the sequence, provided it is an actual level in the two-sided multiset. (ii) Once c is selected, any path that uses some still-available high values (>c) and some low values (<c) must place all low choices before all high choices: a descent from high to low without c is impossible, and c has been consumed. Conversely any legal low-only path with previous c can be followed by any high-only path on the remaining high multiset whose first value is unrestricted; crossing from c or a final low value to any high value is always legal because it is upward. Thus there is a bijection with a Cartesian product of low-tail paths and high-cleanup paths, including the possibility that one or both subsequences are empty. This handles all mixed moves across a seam.

Let G be the path series starting immediately after seam e has been consumed, with previous level e and precisely the multiset of all levels strictly below it. By periodicity, the corresponding low-tail series after consuming e−p is also G. The multiset M of values strictly between e−p and e contains exactly p−1 occurrences, as both endpoints are unique and are at indices a distance p apart. Paths counted by G that never select e−p stay in M by (i), so contribute a polynomial A. Every other path, split first at the unique consumption of e−p, consists of:
- a word U of values drawn from M and counted with multiplicity bounds, such that the concatenation (e, U, e−p) obeys the condition next ≥ previous−2;
- the selection of e−p;
- a low-tail path with starting previous e−p;
- a word V of leftover values from M, obeying the same condition internally, with no bound on its first value.

By (ii), this is an exact and unique split. Define
[
B_P(x)=sum_{(U,V)} x^{,|U|+|V|+1},
]
where (U,V) satisfy just the conditions above, including that their combined use of any value is bounded by its multiplicity in M. Then
[
G=A+B_PG,qquad G=A/(1-B_P).
]
Pairs here count words of values, not labelled uses of equal values, matching the reverse operation. Every term has degree ≤p; equality is attained by taking U to be all the p−1 occurrences in weakly descending order and V empty, since every successive drop in the full sequence, including both seam boundaries, is at most two. Hence B_P(0)=0 and deg B_P=p.

For any original phase t, choose the first seam level c=e−ap that occurs in the unrolled tail indexed j≥t. Before the first choice the previous level u_{t−1} must be >c by monotonicity and uniqueness. A path avoiding c stays strictly above c, in a finite multiset, so contributes a polynomial A_t. Otherwise, cut at its unique consumption of c; only finitely many options exist for the prefix and for a cleanup word strictly above c on the leftover multiset. By (ii) there is once again an arbitrary low-tail path, whose series is G because c is a period translate of e. Thus G_t=A_t+B_tG for polynomials A_t,B_t. In particular (1−B_P)G_t is a polynomial for all phases, and so (1−B_P)H_P is a polynomial by §1.

### 3. Duality, by an exact finite bijection

A representative of the reverse-complement dual necklace is b*_j=1−b_{−j}; this is cyclically equivalent to the conventional reversed bit word with colors swapped. Its levels satisfy u*_j=1−u_{−j}. Accordingly e*=1−e is a seam for P*, and the bijection of multisets from M into its dual interval (e*−p,e*) is reflection followed by period translation:
[
r(v)=1-p-v.
]
It exchanges the seam boundaries: r(e)=e*−p and r(e−p)=e*. If (U,V) is a contributing pair for B_P, reverse the order and apply r to each of U and V separately, obtaining (U*,V*). For any consecutive levels a,b with b≥a−2, the transformed successive ordered pair is r(b),r(a), and r(a)≥r(b)−2 is equivalent to the same original inequality. Boundary relations for U are preserved because the two boundary levels are reflected and their order reversed; V has no boundary relations. The shared multiplicity constraint and total length are preserved, and the operation is involutive. Hence B_P=B_{P*} coefficientwise. Section 2 now gives the common denominator 1−B_P of exact degree p for P and P*, proving the intended p≥3 statement. The degree here is the degree of that particular common denominator, not necessarily the reduced degree of either rational function.

### 4. Small-length exceptions and exact rational-function scope

Conjecture 1.1 in the journal uses words to the effect that the assertion is for all primitive necklaces, without writing p≥3 in the conjecture itself. However, just above it the paper confines Pham's general degree bound to p≥3 and separately prints the p=1 and p=2 exceptional generating functions. Thus distinguish the intended context from the literal wording:
- W is primitive of length 1, and H_W=(1−x)^2/(1−3x+x²); its denominator is reduced since 1−3+1=−1, and has degree 2. No polynomial alternative of degree 1 exists.
- BW is primitive of length 2 and self-dual as a necklace. The printed H_BW=(1−x)^2(3x+2)/(x³−3x²−x+1) has reduced denominator of degree 3: evaluating it at the numerator's roots 1 and −2/3 gives respectively −2 and 1/27. Thus no degree-2 denominator exists. In particular the printed endpoint k=1 of Theorem 1.3 should not be invoked against the independently printed p=2 formula; the displayed formula also appears in Pham's Theorem 1.1.

A rational function written in reduced form R/Q can only be written over polynomial denominators divisible by Q (Euclidean coprimality), so these are genuine literal exceptions, not a distinction between reduced versus unreduced wording. The proof above makes no assumption that either individual denominator is reduced. A further review should compare the renewal representation with earlier literature for possible priority; nothing has been published or sent externally.

### 5. Local product refinement and independent exact checks

For any two seam levels a>b, write B(a,b) for the same finite polynomial of a through word and a cleanup word, now on levels strictly between a,b. If a>c>b are seam levels, then
[
B(a,b)=B(a,c)B(c,b).
]
The through word must use c. Before c it uses only levels above c; after c it uses only levels below c, since revisiting high would prevent it from reaching b without reusing c. The cleanup word does not include c and so splits uniquely into its low part followed by its high part. The two pairs of local words are independent, and the total degree adds (each subinterval includes one lower boundary selection). Conversely glue local through words at c and concatenate lower cleanup before higher cleanup, which is always legal. Thus B(e,e−p) is the product of the contributions from the intervals between successive seams in one period. It is independent of which seam is used as origin. This also gives an optional stronger exact diagnostic of the shared denominator, without any new claims about reduction.

An independent script enumerates exact ordinary finite partitions and separately computes the polynomials from the seam decomposition. It verifies all 124 primitive rotational classes of lengths 3–9 against brute first-entry levels through degree 8 (sum 2+3+6+9+18+30+56), and checks equality of the full exact seam polynomials under duality for all 744 primitive rotational classes of lengths 3–12 (sum 2+3+6+9+18+30+56+99+186+335). Selected length-10 and length-9 words are checked against direct partitions through degree 10. For the Davis pair it yields
[
B(x)=x^6+8x^7+28x^8+48x^9+36x^{10}=(x^3+4x^4+6x^5)^2
]
and initial first-entry coefficients h_0 through h_10 of (10,4,10,18,30,52,96,164,280,484,860) and (10,5,12,20,32,58,107,177,286,509,967). The counts verify implementation, not the all-length theorem (which was proved above).

Reproducer, Python 3.10+. Run `python replay/003-bulgarian-seam.py 12` from this batch directory:


```python
from collections import Counter
from functools import lru_cache
import itertools,sys

def period_polynomials(word):
    p=len(word)
    b=tuple(map(int,word))
    u=lambda j:b[j%p]-j
    for j in range(p):
        if u(j-1)>u(j)>u(j+1) and u(j-1)-u(j+1)>=3:
            break
    else:raise ValueError("no seam")
    e=u(j)
    def add_shift(P,Q):
        for k,v in enumerate(Q):
            P[k+1]+=v
    @lru_cache(None)
    def fin(M,last):
        result=[1]+[0]*len(M)
        for i,v in enumerate(M):
            if (i and v==M[i-1]) or (last is not None and v<last-2):continue
            add_shift(result,fin(M[:i]+M[i+1:],v))
        return tuple(result)
    def piece(M,last,low):
        @lru_cache(None)
        def rec(M,last):
            A=[1]+[0]*len(M)
            B=[0]*(len(M)+2)
            if low>=last-2:add_shift(B,fin(M,None))
            for i,v in enumerate(M):
                if (i and v==M[i-1]) or v<last-2:continue
                a,b=rec(M[:i]+M[i+1:],v);add_shift(A,a);add_shift(B,b)
            return tuple(A),tuple(B)
        return rec(M,last)
    A,B=piece(tuple(u(z)for z in range(j+1,j+p)),e,e-p)
    phases=[]
    for t in range(p):
        z=next(z for z in range(t,t+p)if (z-j)%p==0)
        phases.append(piece(tuple(u(i)for i in range(t,z)),u(t-1),u(z)))
    return A,B,phases

def predict(word,N):
    A,B,phases=period_polynomials(word)
    G=[]
    for j in range(N):
        G.append((A[j]if j<len(A)else 0)+sum(B[i]*G[j-i]for i in range(1,min(len(B),j+1))))
    steps=[]
    for j in range(N):
        steps.append(sum((a[j]if j<len(a)else 0)+sum(b[i]*G[j-i]for i in range(1,min(len(b),j+1)))for a,b in phases))
    return [steps[j]-(steps[j-1]if j else 0)for j in range(N)]

def reverse_finite(word,N):
    p=len(word);L=p*(2*N//p+2)
    b=tuple(map(int,word))
    roots={tuple(v for i in range(L)if(v:=L-1-i+b[(t+i)%p])>0)for t in range(p)}
    assert len(roots)==p
    cur=roots
    out=[len(cur)]
    for _ in range(1,N):
        q=set()
        for lam in cur:
            m=len(lam)
            for i,v in enumerate(lam):
                if v<m-1:break
                if i and v==lam[i-1]:continue
                nex=tuple(w+1 for w in lam[:i]+lam[i+1:])+(1,)*(v-m+1)
                if nex not in roots:q.add(nex)
        cur=q
        out.append(len(cur))
    return out

def dual(word):
    return ''.join(str(1-int(a))for a in word[::-1])

def words(p):
    for letters in itertools.product('01',repeat=p):
        w=''.join(letters)
        rot={w[i:]+w[:i]for i in range(p)}
        if w==min(rot)and len(rot)==p:yield w
if __name__=='__main__':
    for w in ['100','1110','0001001011','0010110111','1010101','000111010']:
        A,B,_=period_polynomials(w);co=predict(w,11)
        assert co==reverse_finite(w,11),w
        print(w,B,co)
    for p in range(3,int(sys.argv[1])+1):
        checked=0
        for w in words(p):
            B=period_polynomials(w)[1]
            assert B==period_polynomials(dual(w))[1],w
            if p<=9:assert predict(w,9)==reverse_finite(w,9),w
            checked+=1
        print("size",p,"primitive rotational classes verified",checked,flush=True)

```

## Related public work

[Cinna Davis's November 20 checkpoint](https://github.com/1337isnot1337/solved-conjectures/issues/75) on the exact Harris–Nguyen conjecture identified reversal of periodic differences but left directionality of inverse moves unresolved. The [checkpoint commit](https://github.com/1337isnot1337/solved-conjectures/commit/556a91760c22a44b21bf7425a98827c002f087c9) is an earlier partial attempt, not a proof. The separating-level renewal here allows the through and cleanup sequences to be reflected and reversed individually. Davis's separate disproof of Pham's reduced-denominator statement does not settle this common-denominator conjecture.
