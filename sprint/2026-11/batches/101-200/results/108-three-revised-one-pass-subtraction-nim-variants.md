# Three revised one-pass subtraction Nim variants

**Primary source:** [Original problem](https://github.com/google-deepmind/formal-conjectures/pull/8497/files).

**Verified scope:** Affirmative for the explicitly revised variants posed in PR #8497 under the source's operational empty-heap-only pass prohibition; do not count the already public three original refutations.

The scope above is the indexed result. Related comments and supplements below do not enlarge it.

**Replay and supporting files:**
- [embedded-01.py](../replay/108/embedded-01.py)
- [embedded-02.py](../replay/108/embedded-02.py)

---

# A subtraction Nim with one pass: corrected Conjecture 3, sharp cutoffs, and exact Grundy words

Primary source: Larsson–Manabe–Miyadera [arXiv:2605.14321v1 §4.2, printed Conjecture 3](https://arxiv.org/html/2605.14321v1#S4.SS2). One pass is globally shared. **Important convention:** although the abstract/intro uses terminal-position language, the source's explicit Theorem 4 proof and Table 1 at minimum move 2 give G(1,1)=1 by allowing pass at stranded heap 1; its operational rule forbids only an *empty* heap. We solve that exact source/Lean convention and, separately, the stricter convention that forbids pass whenever no subtraction is legal. At a=1 the conventions coincide. The three assertions are ordinary reverse mex (35), ignoring the unused pass in backward mex (36), and reverse mex of pass-available values (37); the printed (37) left-hand G(x) means G(x,1) by context, and final family (iii) is called (c).

**Scope and prior work.** [Public formal-conjectures PR #8497](https://github.com/google-deepmind/formal-conjectures/pull/8497/files) already proves the normalized finite counterexamples (a) n=2 at 18, (b) n=1 at 6, (c) n=2 at 10, and separately poses three variants (lines 373–394) as OPEN, keeping all a≥1 and all original thresholds and excluding only the listed n. All three verbatim open variants are proved below, with a full exact classification; the prior finite counterexamples are not new. #8499 is unrelated (Erdős–Faber–Lovász n≤10). Richard Low [arXiv:2611.30147v1](https://arxiv.org/html/2611.30147v1), Remark 20 already states the scaling for the no-legal-move convention and Lemma 19 the finite periodic recurrence check; [arXiv:2610.25829](https://arxiv.org/abs/2610.25829) treats two-element sets. Targeted exact author/title/catalog/erratum searches surfaced no proof of these three open variants or all-parameter sharp theorem.

## Normalized a=1 game, and scaling under the stricter alternative convention

Let F(k) be the ordinary Grundy value, G(k) the value with a pass, for a set S containing 1. Thus F(0)=G(0)=0 and for k>0:
  F(k) = mex{F(k-s): s∈S, s≤k};
  G(k) = mex({G(k-s): s∈S, s≤k} ∪ {F(k)}).
For original S scaled by a **under the alternative convention that forbids passing whenever no subtraction is legal**, all values and identity truth values equal the normalization at k=floor(x/a), by the residue-preserving game-tree isomorphism (Low Remark 20). Every least onset T or sharp all-success cutoff K under that convention is multiplied by a. Every least period P becomes aP: all change points are at multiples of a, with infinitely many changes in these tails, so every eventual period must be divisible by a and must induce a quotient period. The actual source/Lean convention uses the different scaling in the next main section.

At a=1:
| family | least period of G | earliest periodic index | first index from which (36) holds forever (using legal moves) | first index from which (37) holds forever |
| --- | --- | --- | --- | --- |
| (a), n=1 | 4 | 4 | 5 | 4 |
| (a), n=2 | 8 | 19 | 20 | 19 |
| (a), n≥3 | 4n | 6n+5 | 6n+5 | 6n+5 |
| (b), n=1 | 2 | M+1 | M+2 | M+1 |
| (b), n≥2 | 2 | M+1 | M | M+1 |
| (c), n=2 | 2 | M+1 | M+2 | M+1 |
| (c), n≠2 | 2 | M+1 | M−2 | M+1 |
Here M=max S=2n+3 or 2n+5 as appropriate. (35) holds at all heaps for all three families and all a. The all-heaps size bound G<4 for (b),(c) is strengthened to G≤2.

Under this alternative, **not the operational source rule**, the original post-threshold claims (the conjunction of (36),(37), and onset no later than claimed) hold precisely for (a) when n=1 or when n≥3 and a=1; for (b) only when n≥2 and a=1; for (c) only when n≠2 and a=1. In the latter two families any a>1 leaves x=aM+1 in quotient k=M, where (37) fails. For (a), n≥3 and a>1 the heap x=a(6n+4)+1 likewise remains in k=6n+4 where G=4, incompatible with either three-option mex. These are two distinct game rules, not errors in source Theorems 5–7.

## All finite odd subtraction sets containing 1: exact formula and every mex exception

Let S be any nonempty **finite set of odd positive integers containing 1** and M=max S. Then F(k)=k modulo 2 for all k (each legal move changes parity, and there is at least one move at every k>0), so (35) holds. The complete pass formula is:
- G(0)=0;
- G(k)=1 for positive even k;
- G(k)=2 for odd k in S, and G(k)=0 for all other odd k.

Induction proves it: at positive even k, all reached heaps are positive odd and values lie in {0,2}; the extra pass option is F(k)=0, so mex is 1. At odd k every reached heap is even; it has value 1 if positive and 0 if zero. The zero predecessor occurs exactly when k∈S. The pass adds 1, so mex is 2 if k∈S and 0 otherwise.

The reverse no-pass comparison follows parity. For reverse pass mex (37), at odd k all successors are positive even with G=1, giving mex 0 and failing exactly at k∈S. At positive even k one successor k+M>M is odd with G=0; all others are odd with G=0/2, so mex=1. At k=0 all additive successors have G=2, yielding mex 0. Therefore precisely S is the (37) failure set.

For backward ignore-pass mex (36), interpret illegal moves as omitted when discussing small piles. At k=1 it fails (the only subtraction reaches value 0). At odd k>1 it always holds: subtracting 1 reaches a positive even heap of value 1, and subtracting k reaches the additional 0 exactly if k∈S. At positive even k, all legal options lead to positive odd predecessors, with values 0 or 2; the comparison fails exactly if every predecessor k−s lies in S. Write S_{<k}={s∈S:s<k}; this condition is equivalent to k−S_{<k}=S_{<k} because both sides have the same size and all predecessors are in the interval (0,k). Thus every even failure corresponds to a symmetric initial segment of S by reflection about k/2. In particular for k≥M+1, failure occurs only at k=M+1 and only if S is symmetric about (M+1)/2 (take minimum and maximum of k−S=S). For S={1,u,M}, symmetry means 2u=M+1. With u=2n+1 this gives n=1 in family (b) and n=2 in family (c). Since G(M)=2 and the later tail alternates 1,0 from M+1, M+1 is the least onset and 2 is the least period. For three distinct moves, this reflection test gives exactly the backward failures k=1,2,u+1, plus k=M+1 in the symmetric case: the nonempty initial segment consists of {1}, {1,u}, or {1,u,M}, and its extreme values sum to k. Thus the exact backward cutoff in the nonsymmetric case is u+2, earlier than the joint threshold M+1. At M+1 in either exceptional case the subtraction-only mex is 0, but the true G is 1; this independently verifies the public examples.

## Family (a) normalized: all even b=2n in S={1,b,b+1}

Write k=qb+r, 0≤r<b. The ordinary sequence is F(k)=2(q mod 2)+(r mod 2), least period 2b and purely periodic. For q≥1 and r≥1 the three subtraction predecessors exhibit the three other values in {0,1,2,3}: the first flips r parity, the second flips q parity, and the third flips both. At r=0, the subtraction by 1 goes to the preceding block's final odd residue, subtraction by b goes to the preceding block's initial residue zero, and subtraction by b+1 goes to the second preceding block's final odd residue. These still give all other values except when q=1, in which case the first two options give {0,1} and mex 2 as required. In q=0 there is only subtraction by 1 (unless terminal), and values alternate 0,1. For additive successors, the same three-value property at nonlast r follows by parity flips; at r=b−1 the moves by 1 and b+1 wrap to their next blocks with residue zero and the move by b stays at residue b−1 in the next block. Again the three other values occur. This proves (35).

For b≥6, the exact pass sequence is the following list of b-symbol blocks, concatenated at k=qb. Parentheses with an exponent mean word repetition.
```
q=0:       02 (10)^(n−1)
q=1:       140 (23)^(n−2) 2
q=2:       3013 (10)^(n−2)
q=3:       12304 (23)^(n−3) 2
q even≥4: E=3012 (10)^(n−2)
q odd≥5:  O=12303 (23)^(n−3) 2
```
Proof by elementary recurrence substitution: at r≥1 the three backward slots in the pass recurrence are (q,r−1), (q−1,r), (q−1,r−1) when their blocks exist. At r=0 the slots are (q−1,b−1), (q−1,0), (q−2,b−1). Append F(k) whenever k>0, not at terminal k=0. Here is the complete early-block option set table (duplicates ignored); every printed digit is an option. After q=4 all other cases use the stable row for q parity.
```
        r=0   r=1   r=2   r=3   r=4   r=5    even r≥6    odd r≥7
q=0      ∅    01    02    1     0     1          0            1
q=1      02   0123  124   013   012   013        012          013
q=2      012  134   04    012   023   123        023          123
q=3      023  013   012   13    0123  0134       012          013
q=4      012  123   023   013   024   124        023          123
stable E 012  123   023   013   023   123        023          123
stable O 023  013   012   123   012   013        012          013
```
Taking mex of every set gives the asserted word; the table follows by the displayed quotient-slot formulas and the final odd residues 0 in blocks q=0,2/ordinary E, and 2 in blocks q=1,3/ordinary O. For the stable circular word EO, direct substitution gives exactly the three other digits in {0,1,2,3} in both backward and forward slot sets, not even requiring F. For example at every nonboundary residue use (q,r±1), (q±1,r), (q±1,r±1); at r=b−1 the forward change of residue wraps, and at r=0 the backward wraps, following the analogous formulas to F. The completely finite symbolic-class checker below verifies both directions (plus early failure sets); it covers all b because the values at r≥5 use only parity, and r=b−1 is always odd. Hence the recurrence determines the word for all normalized heaps by induction.

The q=3 block agrees with O except at r=4, where G(3b+4)=4, the last 4 anywhere. Therefore the least periodic onset is T=3b+5, and the least period is 2b: the cyclic motif 303 occurs exactly once in EO (centered at O's residue 3), so no smaller positive rotation fixes it. All additive successors of any k≥T are in the circular tail, proving (37) there. For backward comparison at k≥T the earliest relevant predecessor is ≥2b+4. The only deviation from the stable E/O values among those predecessors is y=3b+4, because the q=2 deviation r=3 lies before 2b+4. The three exceptional k where y may occur are 3b+5, 4b+4, 4b+5; their subtraction option sets are respectively {0,1,4}, {0,2,4}, {1,2,4}, still giving the target values 2,1,0. Thus (36) holds from T as well. At T−1 its value 4 invalidates both identities. More finely the backward legal failure set is {1,2,b+1,2b+4,3b+4}, and forward failure set {b+1,b+3,2b+3,3b+4}, by the same finite symbolic classes.

For b=2 and b=4, prefixes and periodic blocks are respectively
```
b=2: 0214 | (3012)^ω
b=4: 0210140230130130124 | (23010123)^ω.
```
Checking recurrence through N+P+M−1, for N the prefix length, P the period and M=b+1, certifies the words at all k: beyond the interval, subtract a whole period from every needed predecessor, which is still in the tail; F has period P from zero. This is the standard finite-window argument (Low, Lemma 19). The same window contains every possible exceptional backward/forward slot; after it the comparisons are periodic. The exact legal backward failure sets for b=2 and b=4 are {1,3,4} and {1,2,5,14,18,19}; exact forward failure sets are {1,3} and {5,7,8,11,13,14,18}, respectively. The last exceptional digit 4 forces the stated minimal onsets; cyclic digit 3 is unique in the first case, and cyclic pair 30 is unique in the second, proving least periods. This independently verifies the normalized PR example (a) at k=18 and adds its failure at 19.

## Exact source/Lean game and proof of all three verbatim open variants

The source's intentionally calculated G(1,1)=1 (Theorem 4 proof, Table 1), and PR def grundyPass (diff lines 299–304), both forbid the pass only at x=0. For original moves aS, let x=ak+r with 0≤r<a. Ordinary values are F(k) on all residues. Each move stays on its residue; passing leaves the same heap and replaces its value by the ordinary F(k). Therefore the residue r=0 follows the normalized G above. Every nonzero residue has instead H(0)=1, with H(k)=mex({H(k-s):s∈S,s≤k}∪{F(k)}) for k>0. We prove H(k)=F(k) xor 1 for both types of S (xor 1 interchanges 0 with 1 and 2 with 3).

* All-odd S containing 1: F(k)=k mod 2, hence H(k)=1−(k mod 2); all backward options at k>0 have value F(k), as does the extra pass option. There is at least one predecessor because 1∈S. The forward options have that same value for every k. This proves the recurrence and the pure backward and reverse mex identities at all k>0; reverse also holds at k=0.
* S={1,b,b+1}, b=2n: if 0<k<b, the one predecessor H(k−1) equals F(k), proving the recurrence there. At k=b the predecessor set is {0,1}; adding F(b)=2 gives H(b)=3. At k≥b+1 the three available predecessors for F have exactly the other three values of {0,1,2,3}: subtract b flips the high bit, subtract 1 flips the low bit and also the high bit precisely when crossing a block boundary, and subtract b+1 has the complementary effect to subtract 1 on the high bit. This holds for forward moves at every k by the same bit argument. Applying xor 1 permutes the four digits, and the extra F(k) is not H(k), so the mex identities hold with or without the pass at all k≥b+1, and reverse holds at every k. At k=0 and k=b only, the legal-only backward identity for H fails.

For family (a), put L=3b+4=6n+4. The source/Lean threshold is aL+1. Zero-residue heaps above it have quotient k≥L+1; nonzero-residue heaps above it have k≥L, already far beyond b. The exact normalized table proves every desired identity and the claimed onset for n=1 and n≥3, i.e. the entire open Lean variant n≠2. For (b) and (c), the threshold is aM+1. Zero-residue heaps above it have k≥M+1; all other residues are handled by H. The table proves precisely the open variants n≥2 for (b) and n≠2 for (c). Bounds from the exact formula give G(x,1)≤2 in both odd families for every x, stronger than <4. Thus the newly posed Lean variants are all **true**, not false. No conjecture about whether restricted cases merely happen to work is necessary.

### Sharp source-rule period and individual thresholds, all a≥1

If the last normalized G failure for a given comparison is at J, the last actual failure is at x=aJ. Indeed, the residue-zero failure occurs there, all later zero residues satisfy the comparison, and H has only the initial backward exceptions at k=0 (odd S) or k=0,b (family a), which occur strictly earlier than the final G failures in the table above. If T and K are the normalized onset and either strict all-success cutoff shown in the table, then the least operational onset is a(T−1)+1 and the exact corresponding comparison cutoff is a(K−1)+1. The least period is a times the normalized least period. To verify onset, after the last bad value at x=a(T−1) both residue words already repeat with the claimed period. The bad value itself is the final 4 in family (a), and final 2 in the odd families; neither value recurs afterwards, ruling out any earlier periodic onset. (The periodic word of family (a), n=2 contains no 4.) For odd families the two eventual words G and H agree at every normalized position, and their nonconstant duplicate-block tail has least period 2a. For family (a), the periodic G word in all three ranges contains an adjacent pair 12 cyclically, whereas the full H word (10)^n(32)^n never does. Thus no eventual period can send residue zero to a nonzero residue; any period must be a multiple of a and induces a period of G, proving least a·4n.

In particular, this proves the source's intended sharp start 12n+9 and exact reverse threshold for their main a=2, n≥3 case. The printed Theorems 5–7 are consistent under the source's operative convention. Interleaving G on even heaps with H on odd heaps from x=12n+9 gives their word P^(n−2) Q R Q^(n−2) P S: consecutive 4-digit blocks are 3223 repeated n−2, then 1001, then 1201, then 1001 repeated n−2, then 3223 and 3023. The interleaving proof explains the two exceptional-looking words without a larger case split. Under the stricter alternative, instead duplicate each digit of G and obtain onset 12n+10; it would be a mistake to infer from this that the published main theorem is false under its own rule.

## Reproducible exact finite-class certificate

All operations below are exact integer computations. For b≥6, the truth of every comparison depends only on q (q=0,...,5 or stable parity for q≥6), and on local residues r and r±1 (r=0,...,4 or tail parity, with separate wrap at first/last). Representatives b=6,8,10 realize every case: 6 captures wrap at residue 5, 8 generic even and odd wrap, and 10 generic odd interior. After q≥6 all predecessor indices are in stable blocks, so q=6,7 give both stable parities. Comparing shifted indices in this reduced table is logically exhaustive for all parameters, not a numerical extrapolation. For b=2,4 the finite induction bound N+P+M just proved is exact.
```python
def mex(seq):
    used=set(seq)
    return next(i for i in range(len(used)+1) if i not in used)

def ordinary(b,k):
    return 2*((k//b)%2)+(k%2)

def stable(b,k):
    n=b//2
    E="3012"+"10"*(n-2)
    O="12303"+"23"*(n-3)+"2"
    return int((E+O)[k%(2*b)])

def actual_word(b,k):
    if b in (2,4):
        w,p=("0214","3012") if b==2 else ("0210140230130130124","23010123")
        return int(w[k] if k<len(w) else p[(k-len(w))%len(p)])
    q,r=divmod(k,b)
    n=b//2
    W=["02"+"10"*(n-1), "140"+"23"*(n-2)+"2", "3013"+"10"*(n-2),
       "12304"+"23"*(n-3)+"2"]
    return int(W[q][r]) if q<4 else stable(b,k)

for b in (2,4,6,8,10):
    S=(1,b,b+1)
    F=lambda k: ordinary(b,k)
    G=lambda k: actual_word(b,k)
    stop={2:4+4+3,4:19+8+5}.get(b,8*b)
    failminus=[];failplus=[]
    for k in range(stop):
        allowed=[s for s in S if s<=k]
        assert F(k)==mex(F(k-s) for s in allowed)==mex(F(k+s) for s in S)
        prev=[G(k-s) for s in allowed]
        assert G(k)==mex(prev+([F(k)] if k>0 else []))
        if G(k)!=mex(prev):
            failminus.append(k)
        if G(k)!=mex(G(k+s) for s in S):
            failplus.append(k)
    expected={
        2:([1,3,4],[1,3]),
        4:([1,2,5,14,18,19],[5,7,8,11,13,14,18]),
    }.get(b,([1,2,b+1,2*b+4,3*b+4],[b+1,b+3,2*b+3,3*b+4]))
    assert (failminus,failplus)==expected
    if b>=6:
        for k in range(2*b):
            z=stable(b,k)
            for sgn in (-1,1):
                assert {stable(b,k+sgn*s) for s in S}==set(range(4))-{z}
print("All exact representative and finite-window checks passed.")
```

### Independent exact finite cross-check (not used in place of the unbounded proof)

To reproduce the 399 scaled direct recurrences, sharp boundary checks, and source Theorem 5 word tests, append this to the previous Python block.

```python
def run(S,U):
    F=[]; G=[]
    for x in range(U):
        allowed=[s for s in S if s<=x]
        F.append(mex(F[x-s] for s in allowed))
        G.append(mex([G[x-s] for s in allowed]+([F[x]] if x>0 else [])))
    return F,G

for a in range(1,8):
    for n in range(1,20):
        for t in range(3):
            s=(1,2*n,2*n+1) if t==0 else (1,2*n+1,2*n+(3 if t==1 else 5))
            M=s[-1]; norm=12*M; F,G=run(s,norm)
            S=tuple(a*v for v in s); U=norm*a; A,B=run(S,U)
            for x in range(len(B)):
                assert A[x]==F[x//a]
                assert B[x]==(G[x//a] if x%a==0 else F[x//a]^1)
            if t==0:
                pn=4*n
                T=4 if n==1 else 19 if n==2 else 6*n+5
                rev=4 if n==1 else 19 if n==2 else 6*n+5
                back=5 if n==1 else 20 if n==2 else 6*n+5
                if a==2 and n>=3:
                    L=12*n+9
                    word='3223'*(n-2)+'1001'+'1201'+'1001'*(n-2)+'3223'+'3023'
                    assert B[L:L+8*n]==list(map(int,word)),(a,n,t,''.join(map(str,B[L:L+8*n])),word)
            else:
                pn=2; T=M+1; rev=M+1
                back=M+2 if 2*s[1]==M+1 else s[1]+2
            pp=a*pn; start=a*(T-1)+1
            assert all(B[x]==B[x+pp] for x in range(start,U-pp))
            assert B[start-1] != B[start-1+pp],(a,n,t,start,pp)
            assert all(any(B[x]!=B[x+d] for x in range(start,start+pp)) for d in range(1,pp))
            assert max(x for x in range(U-max(S)) if B[x]!=mex(B[x+v] for v in S)) == a*(rev-1),(a,n,t,rev)
            assert max(x for x in range(U-max(S)) if B[x]!=mex(B[x-v] for v in S if v<=x)) == a*(back-1),(a,n,t,back)
print('All 399 finite source-scaling exact cross-checks passed.')
```

## Separate source Conjectures 1 and 2: independent audit, not part of the one-pass count

Conjecture 1 is the *global* ordinary reverse-mex statement (Definition 8, Theorem 3) iff the distance condition in §4.1. The root's witness S={3,6,10} was independently replayed. Its exact prefix (indices 0–11) is 000111222033 and its period starting at 12 is 1002110221032. The recurrence proves the infinite word by checking positions 0–34, after which every predecessor is in the periodic part and the maximum-run memory is covered. Reverse fails at 5 (the forward options at 8,11,15 are 2,3,2, yielding mex 0, while F(5)=1), at 8, and at 11; it holds on the eventual tail. One block of representatives for the condition consists of P positions 0,1,2,9,13,14,18,22 with dist respectively 4,3,2,3,4,3,3,3. The two qualifying positions 0 and 13 each give value 2 at the source representative of w+7 and value 0 at the representative of w+1, as required. This uses exactly Definition 12 (don't use transient values for the modular negative shifts). The genuine tail position w=13 also qualifies, so satisfaction is not vacuous under a tail-only reading of the antecedent. The minimal 13-period makes the same phase test work with every eventual period and every valid later onset. Scaling S to {3d,6d,10d}, d≥1, gives the same phase calculation by floor(x/d), demonstrating an infinite family of scaled witnesses without counting additional problems. Exact textual prior search did not locate this ordinary result. PR #8497 is solely the one-pass family; #8499 is EFL.

Ordinary Conjecture 2 was already proved in substance by Shivam Patel's [MathDB post #374729](https://mathdb.com/p/374729/the-reverse-mex-condition-for-subtraction-nim-with-s-3-s-1-s), despite the board labeling it unverified. I checked the proof: [Bhagat–Larsson–Manabe–Yamashita](https://arxiv.org/html/2601.18715v3) Equation (1), Theorem 3 and Corollary 4 give global outcome periodicity for additive S={a,b,a+b}. Any eventual Grundy period is therefore already a global outcome period (translate sufficiently far by a multiple of the global outcome period). In the cyclic recurrence, for losing w set z_j=w+b−ja and d=dist(w). Then z_0 is winning by the move b, and z_{d−1} is winning by a+b. For 1≤j≤d−2 the b and a+b followers are winning by definition of d, so the a follower z_{j+1} determines the outcome and these positions alternate. For even d≥4, z_2 is losing. This exactly proves the two claims; do not claim novelty for rediscovery.
